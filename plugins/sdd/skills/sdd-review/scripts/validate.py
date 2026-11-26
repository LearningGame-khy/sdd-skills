"""Validate SDD artifacts (docs/sdd/...) against the templates and conventions.

Called by validate.sh. Standard library only; uses `jsonschema` for tasks.json when installed.
Output: one line per result, "<LEVEL> <check> <file>: <message>", LEVEL in FAIL, WARN, PASS, NOT-RUN.
"""

import argparse
import hashlib
import json
import os
import re
import sys

RESULTS = []
ASSETS = ""
FOLDER_RE = re.compile(r"^\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")
GATE_RE = re.compile(r"^Gate: (PASS|BLOCKED \(\d+ open\))$")
TEMPLATE_FILES = {
    "constitution": "constitution-template.md",
    "spec": "spec-template.md",
    "change": "change-template.md",
    "plan": "plan-template.md",
    "review": "review-template.md",
    "verify-report": "verify-report-template.md",
    "index": "readme-template.md",
}
KNOWN_FILES = {
    "README.md", "constitution.md", "spec.md", "change.md", "plan.md", "data-model.md",
    "spec-review.md", "plan-review.md", "change-review.md", "tasks.json", "verify-report.md",
}
VERIFICATION_VALUES = {"automated test", "manual check", "metric after release"}
TECH_TERMS = re.compile(
    r"\b(python|java|javascript|typescript|golang|rust|react|vue|angular|django|flask|fastapi|"
    r"spring|express|node\.js|sqlite|postgres(?:ql)?|mysql|mongodb|redis|kafka|docker|kubernetes|"
    r"orm|sql|class\s+[A-Z]\w+|\w+\.(?:py|ts|js|java|go|rb|rs)|src/)\b",
    re.IGNORECASE,
)
EARS_RE = re.compile(
    r"^(?:(?:While|When|Where)\b[^.]*?,\s*(?:when\b[^.]*?,\s*)?|If\b[^.]*?,\s*then\s+)?"
    r"(?:the\s+)?[\w`'\"./ -]+?\s+shall\s+(?:not\s+|continue\s+to\s+)?\S.*\.$",
    re.IGNORECASE,
)


def add(level, check, path, msg):
    RESULTS.append((level, check, path, msg))


def rel(path):
    try:
        return os.path.relpath(path)
    except ValueError:
        return path


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def split_frontmatter(text):
    """Return (dict, body). Values are raw strings; simple `key: value` lines only."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    meta = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            body = "\n".join(lines[i + 1:])
            return meta, body
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", lines[i])
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return None, text


def body_hash(path):
    text = read(path)
    meta, body = split_frontmatter(text)
    data = (body if meta is not None else text)
    # hash.sh prints the body through awk, which ends every line with a newline.
    if data and not data.endswith("\n"):
        data += "\n"
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def h2_sections(body):
    """List of (heading_text, section_text) for level-2 headings."""
    parts = re.split(r"^## (.+)$", body, flags=re.MULTILINE)
    out = []
    for i in range(1, len(parts), 2):
        out.append((parts[i].strip(), parts[i + 1]))
    return out


def section(body, name):
    for head, text in h2_sections(body):
        if head == name:
            return text
    return ""


def split_cells(line):
    """Split a table row on '|', ignoring pipes inside `code spans` and escaped pipes (\\|)."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith("\\|"):
        text = text[:-1]
    cells, cur, in_code, i = [], "", False, 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text) and text[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur.strip())
    return cells


def tables(text):
    """List of (header cells, rows as dicts keyed by header) for each table in text."""
    out = []
    current = None
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            current = None
            continue
        if re.match(r"^\|[\s:|-]+\|$", stripped):
            continue  # separator row
        cells = split_cells(stripped)
        if current is None:
            current = (cells, [])
            out.append(current)
        else:
            current[1].append({h: (cells[i] if i < len(cells) else "") for i, h in enumerate(current[0])})
    return out


def table_rows(text):
    """Data rows of every table in text, as dicts keyed by column name (header row excluded)."""
    return [row for _, rows in tables(text) for row in rows]


def first(row):
    """The first cell of a row (the ID column)."""
    return next(iter(row.values()), "") if row else ""


def ids_in(text, prefix_re):
    return re.findall(prefix_re, text)


# ---------------------------------------------------------------- templates

class Template:
    def __init__(self, path):
        text = read(path)
        self.meta, body = split_frontmatter(text)
        # Table headers allowed in each section, keyed by a heading pattern.
        self.table_headers = []  # (heading regex, set of header tuples)
        for head, sec in h2_sections(body):
            heads = {tuple(h) for h, _ in tables(sec)}
            if heads:
                self.table_headers.append((self._pattern(head), heads))
        self.headings = []  # (regex, repeatable, tiers or None = required for every size)
        lines = body.split("\n")
        last_marker = False
        tiers = None
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("<!-- repeat:"):
                last_marker = True
                continue
            m = re.match(r"^<!-- tiers:\s*([A-Z, ]+?)\s*-->$", stripped)
            if m:
                tiers = {t.strip() for t in m.group(1).split(",") if t.strip()}
                continue
            if line.startswith("## "):
                self.headings.append((self._pattern(line[3:].strip()), last_marker, tiers))
            if stripped:
                last_marker = False
                tiers = None

    @staticmethod
    def _pattern(heading):
        out = ""
        for piece in re.split(r"(\{\{.*?\}\})", heading):
            if piece.startswith("{{"):
                out += ".+?"
            else:
                out += re.sub(r"\\d|\d+", r"\\d+", re.escape(piece))
        return re.compile("^" + out + "$")


def load_templates(assets):
    templates = {}
    for kind, name in TEMPLATE_FILES.items():
        path = os.path.join(assets, name)
        if os.path.isfile(path):
            templates[kind] = Template(path)
    return templates


# ---------------------------------------------------------------- generic checks

def doc_size(path, meta):
    """Size tier of a document: its own `size`, or that of the spec/change in the same folder."""
    if meta and meta.get("size") in ("XS", "S", "M", "L"):
        return meta["size"]
    folder = os.path.dirname(os.path.abspath(path))
    for name in ("spec.md", "change.md"):
        p = os.path.join(folder, name)
        if os.path.isfile(p) and p != os.path.abspath(path):
            other, _ = split_frontmatter(read(p))
            if other and other.get("size") in ("XS", "S", "M", "L"):
                return other["size"]
    return None


def check_markdown(path, kind, templates):
    text = read(path)
    meta, body = split_frontmatter(text)
    if meta is None:
        add("FAIL", "frontmatter", path, "missing YAML frontmatter")
        return None, text
    if "{{" in text:
        hits = [f"line {i}: {m}" for i, line in enumerate(text.split("\n"), 1) for m in re.findall(r"\{\{[^}]*\}\}", line)]
        add("FAIL", "placeholders", path, f"{len(hits)} unreplaced placeholder(s): " + "; ".join(hits[:5]) + (" ..." if len(hits) > 5 else ""))
    if "<!-- guide:" in text:
        add("FAIL", "guide-comments", path, "guide comments left in a finished document")
    bare = len(re.findall(r"\[VERIFIED(?::\s*)?\]", text))
    if bare:
        add("WARN", "evidence-tags", path, f"{bare} [VERIFIED] tag(s) without a path, URL, or command")
    for key in ("created", "updated"):
        if key in meta and not DATE_RE.match(meta[key]):
            add("FAIL", "frontmatter", path, f"{key} is not a YYYY-MM-DD date: {meta[key]!r}")

    tpl = templates.get(kind)
    if tpl is None:
        add("NOT-RUN", "headings", path, f"template for '{kind}' is not shipped with this skill")
        return meta, body
    for key in tpl.meta or {}:
        if key not in meta:
            add("FAIL", "frontmatter", path, f"missing frontmatter key '{key}'")

    doc_heads = [h for h, _ in h2_sections(body)]
    size = doc_size(path, meta)
    i = 0
    ok = True
    for pattern, repeatable, tiers in tpl.headings:
        if i < len(doc_heads) and pattern.match(doc_heads[i]):
            i += 1
            while repeatable and i < len(doc_heads) and pattern.match(doc_heads[i]):
                i += 1
        elif tiers and size and size not in tiers:
            continue  # section only required for larger sizes; leaving it out is allowed
        else:
            ok = False
            found = doc_heads[i] if i < len(doc_heads) else "end of file"
            add("FAIL", "headings", path, f"expected heading matching /{pattern.pattern}/, found '{found}'")
            # try to resync
            for j in range(i, len(doc_heads)):
                if pattern.match(doc_heads[j]):
                    i = j + 1
                    break
    if i < len(doc_heads):
        ok = False
        add("FAIL", "headings", path, f"unexpected heading(s): {doc_heads[i:]}")
    for head, sec in h2_sections(body):
        allowed = next((hs for pat, hs in tpl.table_headers if pat.match(head)), None)
        if allowed is None:
            continue
        for header, _ in tables(sec):
            if tuple(header) not in allowed:
                ok = False
                expected = " | ".join(sorted(allowed, key=len)[0]) if len(allowed) == 1 else " or ".join(" | ".join(h) for h in sorted(allowed))
                add("FAIL", "table-header", path,
                    f"section '{head}': table columns '{' | '.join(header)}' differ from the template ('{expected}')")
    for head, sec in h2_sections(body):
        if not strip_comments(sec).strip():
            ok = False
            add("FAIL", "empty-section", path, f"section '{head}' is empty (write None or N/A — <reason>)")
    if ok:
        add("PASS", "structure", path, "headings and sections match the template")
    return meta, body


# ---------------------------------------------------------------- requirement blocks

def req_blocks(body):
    """Yield (id, block_text, section_name) for '### REQ-NNN:' blocks."""
    for head, sec in h2_sections(body):
        for m in re.finditer(r"^### (REQ-\d{3,}):[^\n]*\n(.*?)(?=^### |\Z)", sec, re.MULTILINE | re.DOTALL):
            yield m.group(1), m.group(2), head


def field(block, name):
    m = re.search(r"^- \*\*" + re.escape(name) + r":\*\*\s*(.+)$", block, re.MULTILINE)
    return m.group(1).strip() if m else None


def check_req_block(path, rid, block, scenarios, need_previous=False):
    stmt = field(block, "Statement")
    if not stmt:
        add("FAIL", "requirements", path, f"{rid}: missing Statement")
    elif not EARS_RE.match(re.sub(r"\s*\[(?:NEEDS CLARIFICATION|ASSUMED)[^\]]*\]", "", re.sub(r"`[^`]*`", "X", stmt)).strip()):
        add("WARN", "ears", path, f"{rid}: Statement does not look like an EARS sentence: {stmt[:80]!r}")
    serves = field(block, "Serves")
    if serves is None:
        add("FAIL", "requirements", path, f"{rid}: missing Serves")
    elif scenarios is not None:
        for us in re.findall(r"US-\d+", serves):
            if us not in scenarios:
                add("WARN", "requirements", path, f"{rid}: Serves {us}, which is not a scenario in the spec")
    ver = field(block, "Verification")
    if ver is None:
        add("FAIL", "requirements", path, f"{rid}: missing Verification")
    elif ver not in VERIFICATION_VALUES:
        add("FAIL", "requirements", path, f"{rid}: Verification must be one of {sorted(VERIFICATION_VALUES)}, got {ver!r}")
    if not re.search(r"^\s*- Given\b", block, re.MULTILINE):
        add("FAIL", "requirements", path, f"{rid}: no Given/When/Then scenario")
    if need_previous:
        for name in ("Previous", "Reason"):
            if field(block, name) is None:
                add("FAIL", "requirements", path, f"{rid}: modified requirement is missing {name}")


def table_ids(body, section_name, prefix):
    ids = []
    for row in table_rows(section(body, section_name)):
        if re.match(prefix + r"\d+$", first(row)):
            ids.append(first(row))
    return ids


def report_dupes(path, ids, label):
    seen, dupes = set(), set()
    for i in ids:
        if i in seen:
            dupes.add(i)
        seen.add(i)
    if dupes:
        add("FAIL", "ids", path, f"duplicate {label} IDs: {sorted(dupes)}")


def spec_ids(path):
    """Defined IDs in a spec: dict prefix -> list, plus covered EC IDs."""
    meta, body = split_frontmatter(read(path))
    body = body if meta is not None else ""
    reqs = [rid for rid, _, _ in req_blocks(body)]
    mns = table_ids(body, "Must Not", "MN-")
    ecs_rows = [r for r in table_rows(section(body, "Edge Cases")) if re.match(r"EC-\d+$", first(r))]
    scs = table_ids(body, "Success Metrics", "SC-")
    covered = [first(r) for r in ecs_rows if r.get("Status", "").lower().startswith("covered")]
    return {"REQ": reqs, "MN": mns, "EC": [first(r) for r in ecs_rows], "SC": scs, "EC_covered": covered}


def check_spec(path, meta, body):
    scenarios = set(re.findall(r"^### (US-\d+):", body, re.MULTILINE))
    if not scenarios:
        add("FAIL", "scenarios", path, "no '### US-n:' user scenario")
    blocks = list(req_blocks(body))
    if not blocks:
        add("FAIL", "requirements", path, "no '### REQ-NNN:' requirement block")
    for rid, block, _ in blocks:
        check_req_block(path, rid, block, scenarios)
    ids = spec_ids(path)
    report_dupes(path, ids["REQ"], "REQ")
    report_dupes(path, ids["MN"], "MN")
    report_dupes(path, ids["EC"], "EC")
    report_dupes(path, ids["SC"], "SC")
    markers = len(re.findall(r"\[NEEDS CLARIFICATION", strip_comments(body)))
    if markers > 3:
        add("FAIL", "clarification", path, f"{markers} [NEEDS CLARIFICATION] markers (max 3)")
    elif markers:
        add("WARN", "clarification", path, f"{markers} open [NEEDS CLARIFICATION] marker(s)")
    known = set(ids["REQ"])
    for name in ("Must Not", "Edge Cases"):
        for row in table_rows(section(body, name)):
            if re.match(r"(MN|EC)-\d+$", first(row)):
                for ref in re.findall(r"REQ-\d{3,}", row.get("Related REQ", "")):
                    if ref not in known:
                        add("WARN", "references", path, f"{first(row)} refers to {ref}, which is not a requirement in this spec")
    unresolved = [first(r) for r in table_rows(section(body, "Edge Cases")) if r.get("Status", "").lower().startswith("unresolved")]
    if unresolved:
        add("WARN", "edge-cases", path, f"unresolved edge cases: {unresolved}")
    # technology test: ignore code spans (user-facing commands may appear there)
    prose = re.sub(r"`[^`]*`", "", strip_comments(body))
    terms = sorted({m.group(0).lower() for m in TECH_TERMS.finditer(prose)})
    if terms:
        add("WARN", "technology-test", path, f"possible implementation details in spec: {terms}")
    if meta.get("size") not in ("XS", "S", "M", "L"):
        add("FAIL", "frontmatter", path, f"size must be XS, S, M, or L, got {meta.get('size')!r}")


def check_change(path, meta, body, docs_root):
    target = meta.get("target", "")
    target_spec = os.path.join(docs_root, target, "spec.md") if docs_root else ""
    if not target or not os.path.isfile(target_spec):
        add("FAIL", "change-target", path, f"target spec not found: {target!r}")
        target_ids = None
    else:
        target_ids = spec_ids(target_spec)
    added = []
    modified = []
    for rid, block, sec in req_blocks(body):
        if sec == "Added Requirements":
            added.append(rid)
            check_req_block(path, rid, block, None)
        elif sec == "Modified Requirements":
            modified.append(rid)
            check_req_block(path, rid, block, None, need_previous=True)
    removed = table_ids(body, "Removed Requirements", "REQ-")
    allops = added + modified + removed
    report_dupes(path, allops, "REQ (across added/modified/removed)")
    if target_ids is not None:
        existing = set(target_ids["REQ"])
        for rid in modified + removed:
            if rid not in existing:
                add("FAIL", "change-ids", path, f"{rid} is modified/removed but does not exist in the target spec")
        top = max([int(r[4:]) for r in existing] or [0])
        for rid in added:
            if int(rid[4:]) <= top:
                add("FAIL", "change-ids", path, f"added {rid} must be numbered after the target's highest REQ (REQ-{top:03d})")
        recorded = section(body, "Baseline")
        m = re.search(r"Target body SHA-256\s*\|\s*([a-f0-9]{64}|unknown)", recorded)
        if m and m.group(1) != "unknown" and meta.get("status") != "merged":
            if m.group(1) != body_hash(target_spec):
                add("WARN", "baseline", path, "target spec changed since this change was written (Baseline hash differs)")
    heads = [h for h, _ in h2_sections(body)]
    content = [h for h in ("Added Requirements", "Modified Requirements", "Removed Requirements", "Other Spec Changes")
               if h in heads and not re.match(r"^\s*(None|N/A)\b", strip_comments(section(body, h)).strip())]
    if not content and meta.get("change_type") != "refactor":
        add("FAIL", "change-content", path, "a change must add, modify, or remove at least one requirement or other spec item (or be a refactor)")
    if meta.get("change_type") not in ("feature", "bugfix", "removal", "refactor"):
        add("FAIL", "frontmatter", path, f"invalid change_type {meta.get('change_type')!r}")
    if meta.get("size") not in ("XS", "S", "M", "L"):
        add("FAIL", "frontmatter", path, f"size must be XS, S, M, or L, got {meta.get('size')!r}")


def check_plan(path, meta, body, folder, docs_root):
    spec = os.path.join(folder, "spec.md")
    if not os.path.isfile(spec):
        add("FAIL", "plan", path, "plan.md without spec.md in the same folder")
        return
    ids = spec_ids(spec)
    trace = {first(r) for r in table_rows(section(body, "Requirements Traceability"))}
    needed = ids["REQ"] + ids["MN"] + ids["SC"] + ids["EC_covered"]
    missing = [i for i in needed if i not in trace]
    if missing:
        add("FAIL", "traceability", path, f"spec IDs missing from Requirements Traceability: {missing}")
    else:
        add("PASS", "traceability", path, f"all {len(needed)} spec IDs are traced")
    recorded = meta.get("spec_body_sha256", "unknown")
    if recorded != "unknown" and recorded != body_hash(spec):
        add("WARN", "source-hash", path, "spec.md changed after this plan was written")
    constitution = os.path.join(docs_root, "constitution.md") if docs_root else ""
    if constitution and os.path.isfile(constitution):
        _, cbody = split_frontmatter(read(constitution))
        principles = table_ids(cbody or "", "Principles", "P-")
        checked = {first(r) for r in table_rows(section(body, "Constitution Check"))}
        miss = [p for p in principles if p not in checked]
        if miss:
            add("WARN", "constitution-check", path, f"principles not in Constitution Check: {miss}")


def check_review(path, meta, body):
    target = os.path.join(os.path.dirname(path), meta.get("target", ""))
    m = re.search(r"Final target body SHA-256:\*{0,2}\s*([a-f0-9]{64}|unknown)", body)
    if m and m.group(1) != "unknown" and os.path.isfile(target) and m.group(1) != body_hash(target):
        # A review is a point-in-time record. Changes merged later were reviewed in their own
        # change folder, so a spec with Change History rows is expected to differ.
        spec = os.path.join(os.path.dirname(path), "spec.md")
        merged = False
        if os.path.isfile(spec):
            _, sbody = split_frontmatter(read(spec))
            merged = any(re.search(r"\b\d{4}-[a-z0-9]", first(r)) for r in table_rows(section(sbody or "", "Change History")))
        if not merged:
            add("WARN", "source-hash", path, f"{meta.get('target')} changed after this review finished")
    lines = [l for l in body.rstrip().split("\n") if l.strip()]
    if not lines or not GATE_RE.match(lines[-1].strip()):
        add("FAIL", "gate-line", path, "last line must be 'Gate: PASS' or 'Gate: BLOCKED (<n> open)'")
    rounds = len(re.findall(r"^## Round \d+", body, re.MULTILINE))
    if rounds > 3:
        add("FAIL", "rounds", path, f"{rounds} rounds (max 3)")
    for row in table_rows(section(body, "Decision Ledger")):
        if re.match(r"D-\d+$", first(row)) and row.get("Status", "") not in ("open", "approved", "rejected", "deferred"):
            add("FAIL", "ledger", path, f"{first(row)}: invalid status {row.get('Status')!r}")


def check_verify(path, meta, body):
    verdict = meta.get("verdict")
    if verdict not in ("passed", "gaps-found", "needs-human"):
        add("FAIL", "verdict", path, f"invalid frontmatter verdict {verdict!r}")
    m = re.search(r"^- \*\*Verdict:\*\*\s*(\S+)", section(body, "Verdict"), re.MULTILINE)
    if not m or m.group(1) != verdict:
        add("FAIL", "verdict", path, "Verdict line and frontmatter verdict differ")
    allowed = {"PASS", "FAIL", "NEEDS-HUMAN", "NOT-RUN", "N/A"}
    results = []
    for name in ("Requirement Coverage", "Must Not Checks", "Edge Case Coverage", "Success Metrics",
                 "Constitution Compliance", "Deterministic Checks"):
        for row in table_rows(section(body, name)):
            res = row.get("Result", "")
            if res not in allowed:
                add("FAIL", "results", path, f"{name}: invalid result {res!r} for {first(row)}")
            results.append((name, first(row), res))
    if any(r == "NEEDS-HUMAN" for _, _, r in results) and "Human Verification Needed" not in [h for h, _ in h2_sections(body)]:
        add("FAIL", "human-check", path, "NEEDS-HUMAN results require the Human Verification Needed section (add it with the template heading)")
    has_fail = any(r == "FAIL" for _, _, r in results)
    blocking_notrun = any(r == "NOT-RUN" and n in ("Requirement Coverage", "Must Not Checks", "Deterministic Checks")
                          for n, _, r in results)
    # Recording a human result updates the matching row to PASS or FAIL, so any NEEDS-HUMAN row left is still open.
    unresolved_human = any(r == "NEEDS-HUMAN" for _, _, r in results)
    expected = "gaps-found" if (has_fail or blocking_notrun) else ("needs-human" if unresolved_human else "passed")
    if verdict in ("passed", "gaps-found", "needs-human") and verdict != expected:
        add("FAIL", "verdict", path, f"verdict is {verdict!r} but the result rows imply {expected!r}")


def check_constitution(path, meta, body):
    rows = [r for r in table_rows(section(body, "Principles")) if re.match(r"P-\d+$", first(r))]
    if not rows:
        add("FAIL", "principles", path, "no P-NN principle rows")
    report_dupes(path, [first(r) for r in rows], "P")
    listed = {first(r) for r in table_rows(section(body, "Non-Automated Principles"))}
    for r in rows:
        enforcement = r.get("Enforcement", "")
        if enforcement not in ("lint", "typecheck", "test", "CI", "review", "prose-only"):
            add("WARN", "principles", path, f"{first(r)}: unknown enforcement {enforcement!r}")
        if enforcement in ("review", "prose-only") and first(r) not in listed:
            add("WARN", "principles", path, f"{first(r)} is enforced by {enforcement} but missing from Non-Automated Principles")


def folder_dates(folder):
    dates = []
    for f in os.listdir(folder):
        p = os.path.join(folder, f)
        if f.endswith(".md") and os.path.isfile(p):
            meta, _ = split_frontmatter(read(p))
            if meta and DATE_RE.match(meta.get("updated", "")):
                dates.append(meta["updated"])
        elif f == "tasks.json":
            try:
                u = json.loads(read(p)).get("updated", "")
                if DATE_RE.match(u):
                    dates.append(u)
            except (json.JSONDecodeError, AttributeError):
                pass
    return max(dates) if dates else ""


def index_rows(docs_root):
    """Rows of the feature index, generated from each folder's spec.md or change.md."""
    folders = sorted(n for n in os.listdir(docs_root) if os.path.isdir(os.path.join(docs_root, n)) and FOLDER_RE.match(n))
    info = {}
    for name in folders:
        folder = os.path.join(docs_root, name)
        for doc in ("spec.md", "change.md"):
            p = os.path.join(folder, doc)
            if os.path.isfile(p):
                meta, _ = split_frontmatter(read(p))
                info[name] = (doc, meta or {})
                break
    rows = []
    for name in folders:
        if name not in info:
            continue
        doc, meta = info[name]
        if doc == "spec.md":
            kind = "feature"
            changers = [n[:4] for n, (d, m) in info.items()
                        if d == "change.md" and m.get("target") == name and m.get("status") == "merged"]
            notes = "changed by " + ", ".join(changers) if changers else ""
        else:
            kind = "change → " + meta.get("target", "")[:4]
            notes = ""
        rows.append(f"| {name[:4]} | [{name}]({name}/) | {kind} | {meta.get('size', '')} | "
                    f"{meta.get('status', '')} | {folder_dates(os.path.join(docs_root, name))} | {notes} |")
    return rows


def render_index(docs_root, assets):
    tpl = read(os.path.join(assets, TEMPLATE_FILES["index"]))
    rows = index_rows(docs_root)
    dates = [r.split("|")[6].strip() for r in rows if r.split("|")[6].strip()]
    updated = max(dates) if dates else ""
    if not updated:
        cmeta, _ = split_frontmatter(read(os.path.join(docs_root, "constitution.md"))) if os.path.isfile(os.path.join(docs_root, "constitution.md")) else (None, "")
        updated = (cmeta or {}).get("updated", "")
    text = tpl.replace("{{YYYY-MM-DD}}", updated)
    text = text.replace("{{ROWS}}\n", "".join(r + "\n" for r in rows))
    return text


def check_index(path, body, docs_root, assets):
    actual = [l.strip() for l in body.split("\n") if l.strip().startswith("|")][2:]
    expected = index_rows(docs_root)
    if actual != expected:
        add("WARN", "index", path, "the feature index is out of date; run scripts/index.sh")


def check_numbers(docs_root):
    seen = {}
    for name in sorted(os.listdir(docs_root)):
        if os.path.isdir(os.path.join(docs_root, name)) and FOLDER_RE.match(name):
            seen.setdefault(name[:4], []).append(name)
    for num, names in seen.items():
        if len(names) > 1:
            add("WARN", "duplicate-number", docs_root,
                f"folders share number {num}: {names}; decide which one to renumber (for example during pull request review)")


# ---------------------------------------------------------------- tasks.json

def check_tasks(path, folder, docs_root, assets):
    try:
        data = json.loads(read(path))
    except json.JSONDecodeError as exc:
        add("FAIL", "json", path, f"invalid JSON: {exc}")
        return
    schema_path = os.path.join(assets, "tasks.schema.json")
    try:
        import jsonschema  # type: ignore
        schema = json.loads(read(schema_path))
        validator = jsonschema.Draft202012Validator(schema)
        errors = sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
        for e in errors:
            loc = "/".join(str(p) for p in e.absolute_path) or "(root)"
            add("FAIL", "schema", path, f"{loc}: {e.message}")
        if not errors:
            add("PASS", "schema", path, "matches tasks.schema.json")
    except ImportError:
        add("NOT-RUN", "schema", path, "python package 'jsonschema' not installed; basic checks only")
    except OSError:
        add("NOT-RUN", "schema", path, "tasks.schema.json is not shipped with this skill")
    tasks = data.get("tasks") if isinstance(data, dict) else None
    if not isinstance(tasks, list):
        add("FAIL", "tasks", path, "'tasks' must be a list")
        return
    ids = [t.get("id") for t in tasks if isinstance(t, dict)]
    report_dupes(path, ids, "task")
    idset = set(ids)
    deps = {t.get("id"): [d for d in t.get("dependsOn", [])] for t in tasks if isinstance(t, dict)}
    for tid, ds in deps.items():
        for d in ds:
            if d not in idset:
                add("FAIL", "dependencies", path, f"{tid} depends on unknown task {d}")
    # cycles and waves
    wave = {}
    visiting = set()

    def compute(tid):
        if tid in wave:
            return wave[tid]
        if tid in visiting:
            raise ValueError(tid)
        visiting.add(tid)
        w = 1 + max([compute(d) for d in deps.get(tid, []) if d in idset] or [0])
        visiting.discard(tid)
        wave[tid] = w
        return w

    try:
        for tid in deps:
            compute(tid)
    except ValueError as exc:
        add("FAIL", "dependencies", path, f"dependency cycle involving {exc}")
        return
    active = [t for t in tasks if t.get("status") != "skipped"]  # skipped tasks are history, not work
    for t in active:
        tid = t.get("id")
        same = [o for o in active if o is not t and wave.get(o.get("id")) == wave.get(tid)]
        my_files = set(t.get("files", []))
        clash = any(my_files & set(o.get("files", [])) for o in same)
        expected = bool(same) and not clash
        if "parallel" in t and t.get("parallel") is not expected:
            add("WARN", "parallel", path, f"{tid}: parallel should be {str(expected).lower()} (wave {wave.get(tid)})")
    waves = {}
    for t in active:
        waves.setdefault(wave.get(t.get("id")), []).append(t.get("id"))
    if waves:
        summary = " | ".join("+".join(waves[w]) for w in sorted(waves))
        add("PASS", "waves", path, f"waves (tasks in the same wave may run in parallel): {summary}")

    # requirement references and coverage
    source = (data.get("source") or {}).get("document", "")
    defined = set()
    if source == "spec.md" and os.path.isfile(os.path.join(folder, "spec.md")):
        ids_ = spec_ids(os.path.join(folder, "spec.md"))
        defined = set(ids_["REQ"] + ids_["MN"] + ids_["EC"] + ids_["SC"])
        must_cover = ids_["REQ"]
        planned_files, components = plan_files(os.path.join(folder, "plan.md"))
    elif source == "change.md" and os.path.isfile(os.path.join(folder, "change.md")):
        cmeta, cbody = split_frontmatter(read(os.path.join(folder, "change.md")))
        target_spec = os.path.join(docs_root or "", (cmeta or {}).get("target", ""), "spec.md")
        if os.path.isfile(target_spec):
            tids = spec_ids(target_spec)
            defined |= set(tids["REQ"] + tids["MN"] + tids["EC"] + tids["SC"])
        new = [rid for rid, _, sec in req_blocks(cbody) if sec in ("Added Requirements", "Modified Requirements")]
        defined |= set(new) | set(re.findall(r"\b(?:MN|EC)-\d+\b", section(cbody, "Other Spec Changes")))
        must_cover = new
        planned_files, components = change_files(cbody)
    else:
        add("FAIL", "source", path, f"source document {source!r} not found in {rel(folder)}")
        return
    covered = set()
    for t in tasks:
        for r in t.get("requirements", []):
            covered.add(r)
            if r not in defined:
                add("FAIL", "requirements", path, f"{t.get('id')}: unknown ID {r}")
        if t.get("status") == "skipped":
            continue
        for f in t.get("files", []):
            if planned_files and f not in planned_files:
                add("WARN", "scope", path, f"{t.get('id')}: file {f} is not in the planned file list")
        b = t.get("boundary")
        if b and components and b not in components:
            add("WARN", "boundary", path, f"{t.get('id')}: boundary {b!r} is not a planned component")
    uncovered = [r for r in must_cover if r not in covered]
    if uncovered:
        add("FAIL", "coverage", path, f"requirements without any task: {uncovered}")
    else:
        add("PASS", "coverage", path, f"all {len(must_cover)} requirements have tasks")
    recorded = (data.get("source") or {}).get("bodySha256", "unknown")
    src_path = os.path.join(folder, source)
    merged = False
    if source == "change.md" and os.path.isfile(src_path):
        merged = (split_frontmatter(read(src_path))[0] or {}).get("status") == "merged"
    if not merged and recorded != "unknown" and os.path.isfile(src_path) and recorded != body_hash(src_path):
        add("WARN", "source-hash", path, f"{source} changed after tasks.json was written")


def plan_files(plan_path):
    if not os.path.isfile(plan_path):
        return set(), set()
    _, body = split_frontmatter(read(plan_path))
    rows = table_rows(section(body or "", "File Plan"))
    return {r.get("Path", "").strip("`") for r in rows} - {""}, {r.get("Component", "") for r in rows} - {""}


def change_files(body):
    rows = table_rows(section(body, "Impact"))
    return {r.get("Path", "").strip("`") for r in rows} - {""}, {r.get("Component", "") for r in rows} - {""}


# ---------------------------------------------------------------- driver

def kind_of(meta):
    tpl = (meta or {}).get("template", "")
    return tpl.split("@")[0] if "@" in tpl else None


def check_folder(folder, docs_root, templates, assets):
    name = os.path.basename(folder.rstrip("/"))
    if not FOLDER_RE.match(name):
        add("FAIL", "folder-name", folder, "folder name must be NNNN-<kebab-case-summary>")
    files = set(os.listdir(folder))
    if "spec.md" in files and "change.md" in files:
        add("FAIL", "folder", folder, "a folder holds spec.md or change.md, not both")
    if "spec.md" not in files and "change.md" not in files:
        add("FAIL", "folder", folder, "folder has neither spec.md nor change.md")
    if "change.md" in files and "plan.md" in files:
        add("FAIL", "folder", folder, "a change folder has no plan.md (design notes go in change.md Impact)")
    cross_check_status(folder, files, docs_root)
    check_identity(folder, name, files)
    for f in sorted(files):
        p = os.path.join(folder, f)
        if os.path.isdir(p):
            if f != "contracts":
                add("WARN", "files", p, "unexpected folder")
            continue
        if f not in KNOWN_FILES:
            add("WARN", "files", p, "unexpected file name (file names are the document type only)")
            continue
        if f == "tasks.json":
            check_tasks(p, folder, docs_root, assets)
        elif f.endswith(".md") and f != "data-model.md":
            check_file(p, docs_root, templates)


def check_identity(folder, name, files):
    """Every document names its own folder in `feature`; renumbering must update all of them (conventions §1)."""
    for f in sorted(files):
        p = os.path.join(folder, f)
        value = None
        if f.endswith(".md") and os.path.isfile(p):
            meta, _ = split_frontmatter(read(p))
            value = (meta or {}).get("feature")
        elif f == "tasks.json":
            try:
                value = json.loads(read(p)).get("feature")
            except (json.JSONDecodeError, AttributeError):
                continue
        if value is not None and value != name:
            add("FAIL", "identity", p, f"feature is {value!r} but the folder is {name!r}; update it after renaming the folder")


STATUS_ORDER = ["draft", "clarified", "spec-reviewed", "planned", "plan-reviewed", "tasked",
                "implementing", "needs-human", "verified", "merged"]


def cross_check_status(folder, files, docs_root):
    doc = "spec.md" if "spec.md" in files else ("change.md" if "change.md" in files else None)
    if not doc:
        return
    meta, _ = split_frontmatter(read(os.path.join(folder, doc)))
    status = (meta or {}).get("status", "")
    if status not in STATUS_ORDER:
        add("FAIL", "status", os.path.join(folder, doc), f"unknown status {status!r}")
        return
    rank = STATUS_ORDER.index(status)
    for review, after in (("spec-review.md", "spec-reviewed"), ("change-review.md", "spec-reviewed"),
                          ("plan-review.md", "plan-reviewed")):
        if review in files and rank >= STATUS_ORDER.index(after):
            lines = [l.strip() for l in read(os.path.join(folder, review)).rstrip().split("\n") if l.strip()]
            if lines and lines[-1].startswith("Gate: BLOCKED"):
                add("WARN", "status", os.path.join(folder, review),
                    f"{doc} status is {status!r} but this review ends with '{lines[-1]}'")
    index = os.path.join(docs_root or "", "README.md")
    if docs_root and os.path.isfile(index):
        name = os.path.basename(folder.rstrip("/"))
        for row in table_rows(read(index)):
            if name in row.get("Folder", "") and row.get("Status") != status:
                add("WARN", "index", index, f"{name}: index status {row.get('Status')!r} differs from {doc} status {status!r}")


def check_file(path, docs_root, templates):
    text = read(path)
    meta, _ = split_frontmatter(text)
    kind = kind_of(meta)
    if kind is None:
        add("FAIL", "frontmatter", path, "frontmatter has no 'template: <name>@<version>' key")
        return
    meta, body = check_markdown(path, kind, templates)
    if meta is None:
        return
    folder = os.path.dirname(os.path.abspath(path))
    if kind == "spec":
        check_spec(path, meta, body)
    elif kind == "change":
        check_change(path, meta, body, docs_root)
    elif kind == "plan":
        check_plan(path, meta, body, folder, docs_root)
    elif kind == "review":
        check_review(path, meta, body)
    elif kind == "verify-report":
        check_verify(path, meta, body)
    elif kind == "constitution":
        check_constitution(path, meta, body)
    elif kind == "index":
        check_index(path, body, docs_root, ASSETS)


def find_docs_root(path):
    path = os.path.abspath(path)
    cur = path if os.path.isdir(path) else os.path.dirname(path)
    while True:
        if os.path.basename(cur) == "sdd" and os.path.basename(os.path.dirname(cur)) == "docs":
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent


def git(*args, cwd="."):
    import subprocess
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def base_branch(cwd):
    """Default branch to compare against: $SDD_BASE_BRANCH, origin/HEAD, main, or master."""
    env = os.environ.get("SDD_BASE_BRANCH")
    if env:
        return env
    code, out = git("symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD", cwd=cwd)
    if code == 0 and out:
        return out
    for name in ("main", "master"):
        if git("rev-parse", "--verify", "--quiet", name, cwd=cwd)[0] == 0:
            return name
    return ""


def scope(folder):
    """Print files changed on this branch that are neither SDD documents nor planned (conventions §14)."""
    folder = os.path.abspath(folder)
    code, top = git("rev-parse", "--show-toplevel", cwd=folder)
    if code != 0:
        print("NOT-RUN scope: not a git repository")
        return 2
    base = base_branch(top)
    if not base:
        print("NOT-RUN scope: no base branch found (set SDD_BASE_BRANCH)")
        return 2
    _, branch = git("rev-parse", "--abbrev-ref", "HEAD", cwd=top)
    if branch == base.split("/")[-1]:
        print(f"WARN scope: on the base branch {branch}; SDD work happens on a feature branch in a worktree")
    code, mb = git("merge-base", "HEAD", base, cwd=top)
    if code != 0:
        print(f"NOT-RUN scope: no merge-base between HEAD and {base}")
        return 2
    _, diff = git("diff", "--name-only", mb, cwd=top)
    _, untracked = git("ls-files", "--others", "--exclude-standard", cwd=top)
    changed = sorted({p for p in (diff + "\n" + untracked).split("\n") if p})
    docs_rel = os.path.relpath(os.path.dirname(folder), top).replace(os.sep, "/") + "/"
    if os.path.isfile(os.path.join(folder, "plan.md")):
        planned, _ = plan_files(os.path.join(folder, "plan.md"))
        source = "plan.md File Plan"
    elif os.path.isfile(os.path.join(folder, "change.md")):
        _, cbody = split_frontmatter(read(os.path.join(folder, "change.md")))
        planned, _ = change_files(cbody or "")
        source = "change.md Impact"
    else:
        print("NOT-RUN scope: no plan.md or change.md in the folder")
        return 2
    print(f"BASE {base} {mb}")
    print(f"BRANCH {branch}")
    print(f"PLANNED-FROM {source}")
    for p in changed:
        if p.startswith(docs_rel):
            continue
        print(("PLANNED " if p in planned else "UNPLANNED ") + p)
    for p in sorted(planned - set(changed)):
        print("UNCHANGED " + p)
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target")
    ap.add_argument("--assets", required=True)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--quiet", action="store_true", help="hide PASS lines")
    ap.add_argument("--scope", action="store_true", help="list changed files against the plan (scope.sh)")
    ap.add_argument("--index", action="store_true", help="print the generated feature index (index.sh)")
    ap.add_argument("--write", action="store_true", help="with --index: write docs/sdd/README.md")
    args = ap.parse_args(argv)
    if args.scope:
        return scope(args.target)
    if args.index:
        text = render_index(os.path.abspath(args.target), args.assets)
        if args.write:
            with open(os.path.join(args.target, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {os.path.join(args.target, 'README.md')}")
        else:
            sys.stdout.write(text)
        return 0

    target = args.target
    if not os.path.exists(target):
        print(f"FAIL target {target}: does not exist")
        return 2
    global ASSETS
    ASSETS = args.assets
    templates = load_templates(args.assets)
    docs_root = find_docs_root(target)
    if docs_root is None:
        abs_t = os.path.abspath(target)
        base = abs_t if os.path.isdir(abs_t) else os.path.dirname(abs_t)
        # A feature folder's parent, or a folder that holds feature folders, acts as docs/sdd.
        if FOLDER_RE.match(os.path.basename(base)):
            docs_root = os.path.dirname(base)
        else:
            docs_root = base
        add("WARN", "location", target, f"not under a docs/sdd folder; treating {rel(docs_root)} as the SDD root")
    if os.path.isdir(target):
        abs_t = os.path.abspath(target)
        if abs_t == docs_root:
            for f in ("README.md", "constitution.md"):
                if os.path.isfile(os.path.join(abs_t, f)):
                    check_file(os.path.join(abs_t, f), docs_root, templates)
            check_numbers(abs_t)
            for name in sorted(os.listdir(abs_t)):
                p = os.path.join(abs_t, name)
                if os.path.isdir(p):
                    check_folder(p, docs_root, templates, args.assets)
        else:
            check_folder(abs_t, docs_root, templates, args.assets)
    elif target.endswith(".json"):
        check_tasks(os.path.abspath(target), os.path.dirname(os.path.abspath(target)), docs_root, args.assets)
    else:
        check_file(os.path.abspath(target), docs_root, templates)

    counts = {"FAIL": 0, "WARN": 0, "PASS": 0, "NOT-RUN": 0}
    for level, check, path, msg in RESULTS:
        counts[level] += 1
        if args.quiet and level == "PASS":
            continue
        print(f"{level} {check} {rel(path)}: {msg}")
    print(f"SUMMARY fail={counts['FAIL']} warn={counts['WARN']} pass={counts['PASS']} not-run={counts['NOT-RUN']}")
    if counts["FAIL"] or (args.strict and counts["WARN"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
