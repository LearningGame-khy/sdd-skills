#!/bin/sh
# Test the shared scripts and fixtures. Usage: tests/run.sh
# Needs: sh, awk, python3 (with the jsonschema package for full schema checks).
set -u

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
scripts="$root/shared/scripts"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
pass=0
fail=0

ok()   { pass=$((pass + 1)); echo "ok   $1"; }
bad()  { fail=$((fail + 1)); echo "FAIL $1"; }
expect_eq() { if [ "$2" = "$3" ]; then ok "$1"; else bad "$1 (expected '$3', got '$2')"; fi; }

# --- shared copies -----------------------------------------------------------
if "$root/tools/sync-shared.sh" --check >/dev/null 2>&1; then ok "shared files in sync"; else bad "shared files out of sync (run tools/sync-shared.sh)"; fi

# --- next-number.sh -------------------------------------------------------------
d="$tmp/docs/sdd"
expect_eq "next-number: missing folder" "$(sh "$scripts/next-number.sh" "$d")" "0001"
mkdir -p "$d"
expect_eq "next-number: empty folder" "$(sh "$scripts/next-number.sh" "$d")" "0001"
mkdir -p "$d/0001-a-b" "$d/0009-c" "$d/0010-d" "$d/notes"
touch "$d/0042-not-a-folder.md"
expect_eq "next-number: highest+1, ignores files and other folders" "$(sh "$scripts/next-number.sh" "$d")" "0011"
mkdir -p "$d/0008-gap"
expect_eq "next-number: gaps are not reused" "$(sh "$scripts/next-number.sh" "$d")" "0011"

# --- hash.sh --------------------------------------------------------------------
f="$tmp/doc.md"
printf -- '---\nstatus: draft\nupdated: 2026-01-01\n---\n\n# Title\n\nBody text.\n' > "$f"
h1=$(sh "$scripts/hash.sh" "$f")
printf -- '---\nstatus: verified\nupdated: 2026-02-02\n---\n\n# Title\n\nBody text.\n' > "$f"
h2=$(sh "$scripts/hash.sh" "$f")
expect_eq "hash: frontmatter changes do not change the hash" "$h1" "$h2"
printf -- '---\nstatus: verified\n---\n\n# Title\n\nBody text changed.\n' > "$f"
h3=$(sh "$scripts/hash.sh" "$f")
if [ "$h1" != "$h3" ]; then ok "hash: body changes change the hash"; else bad "hash: body change not detected"; fi
hp=$(cd "$scripts" && python3 -IB -c "import sys; sys.path.insert(0, '.'); import validate; print(validate.body_hash(sys.argv[1]))" "$f")
expect_eq "hash: hash.sh and validate.py agree" "$h3" "$hp"

# --- validate.sh on examples (must pass) and fixtures (invalid-* must fail) -----
for fx in "$root"/docs/examples/*/ "$root"/tests/fixtures/*/; do
  name=$(basename "$fx")
  docs="$fx/docs/sdd"
  [ -d "$docs" ] || continue
  out=$(sh "$scripts/validate.sh" "$docs" --quiet 2>&1)
  code=$?
  case "$name" in
    invalid-*)
      if [ "$code" -eq 1 ]; then ok "validate: $name is rejected"; else bad "validate: $name should fail (exit $code)"; fi ;;
    *)
      if [ "$code" -eq 0 ]; then ok "validate: $name passes"; else bad "validate: $name should pass (exit $code)"; echo "$out" | grep -E '^(FAIL|SUMMARY)' | sed 's/^/     /'; fi ;;
  esac
done

# --- documentation links ------------------------------------------------------------
broken=$(cd "$root" && python3 -IB - <<'PY'
import glob, os, re
files = ["README.md"] + [f for f in glob.glob("docs/**/*.md", recursive=True) if "/docs/sdd/" not in f]
for f in files:
    for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", open(f, encoding="utf-8").read()):
        t = m.group(1)
        if not t.startswith(("http://", "https://", "mailto:")) and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), t))):
            print(f"{f} -> {t}")
PY
)
if [ -z "$broken" ]; then ok "docs: relative links resolve"; else bad "docs: broken links"; echo "$broken" | sed 's/^/     /'; fi

# --- validate.sh mutation tests (each must be detected) -------------------------
# Copy the passing example, break one thing, and expect a specific message.
mutate() {
  label=$1; pattern=$2; shift 2
  m="$tmp/mut"
  rm -rf "$m"; mkdir -p "$m/docs"
  cp -R "$root/docs/examples/bm/docs/sdd" "$m/docs/sdd"
  (cd "$m/docs/sdd" && sh -c "$*")
  if sh "$scripts/validate.sh" "$m/docs/sdd" 2>&1 | grep -q -- "$pattern"; then ok "detects: $label"; else bad "misses: $label"; fi
}
f1=0001-tag-bookmarks
mutate "NEEDS-HUMAN row under a passed verdict" "FAIL verdict" \
  "sed -i '0,/| PASS |\$/s//| NEEDS-HUMAN |/' $f1/verify-report.md"
mutate "blocked review with an advanced status" "WARN status" \
  "sed -i '\$s/.*/Gate: BLOCKED (1 open)/' $f1/spec-review.md"
mutate "index status differs from document status" "WARN index" \
  "sed -i 's/| verified |/| draft |/' README.md"
mutate "edge case pointing at a missing requirement" "WARN references" \
  "sed -i '0,/^| EC-01 |/s/REQ-[0-9]*/REQ-099/' $f1/spec.md"
mutate "[VERIFIED] tag without a location" "WARN evidence-tags" \
  "printf '\n- [VERIFIED] something\n' >> $f1/plan.md"
mutate "leftover placeholder (reports line and name)" "FAIL placeholders.*line [0-9]*: {{X}}" \
  "printf '\n{{X}}\n' >> $f1/plan.md"
mutate "requirement without a task" "FAIL coverage" \
  "python3 -I -c \"import json;p='$f1/tasks.json';d=json.load(open(p));[t.__setitem__('requirements',[r for r in t['requirements'] if r!='REQ-001']) for t in d['tasks']];json.dump(d,open(p,'w'),indent=2)\""
mutate "dependency cycle" "FAIL dependencies" \
  "python3 -I -c \"import json;p='$f1/tasks.json';d=json.load(open(p));a,b=d['tasks'][0],d['tasks'][1];a['dependsOn']=[b['id']];b['dependsOn']=[a['id']];json.dump(d,open(p,'w'),indent=2)\""
mutate "spec edited after the plan" "WARN source-hash" \
  "printf '\nExtra line.\n' >> $f1/spec.md"

# --- size tiers: sections for larger sizes are optional below that size -------------
mutate "size M spec without a tier M/L section (Readiness)" "FAIL headings" \
  "python3 -IB -c \"import re;p='$f1/spec.md';t=open(p).read();open(p,'w').write(re.sub(r'\\n## Readiness\\n.*?(?=\\n## )','',t,flags=re.S))\""
xs="$root/tests/fixtures/valid-xs-slim/docs/sdd"
mut_xs() {
  label=$1; pattern=$2; shift 2
  m="$tmp/mutxs"; rm -rf "$m"; mkdir -p "$m/docs"; cp -R "$xs" "$m/docs/sdd"
  (cd "$m/docs/sdd" && sh -c "$*")
  if sh "$scripts/validate.sh" "$m/docs/sdd" 2>&1 | grep -q -- "$pattern"; then ok "detects: $label"; else bad "misses: $label"; fi
}
c2=0002-untag-ignore-case
mut_xs "XS change with no requirement changes" "FAIL change-content" \
  "python3 -IB -c \"import re;p='$c2/change.md';t=open(p).read();open(p,'w').write(re.sub(r'\\n## Modified Requirements\\n.*?(?=\\n## )','',t,flags=re.S))\""
mut_xs "NEEDS-HUMAN without a Human Verification section" "FAIL human-check" \
  "sed -i '0,/| PASS |\$/s//| NEEDS-HUMAN |/' $c2/verify-report.md"
mut_xs "XS section placed out of template order" "FAIL headings" \
  "python3 -IB -c \"p='$c2/change.md';t=open(p).read();i=t.index('\\n## Intent');j=t.index('\\n## Baseline');k=t.index('\\n## ',j+3);open(p,'w').write(t[:i]+t[j:k]+t[i:j]+t[k:])\""

# --- validate.sh outside docs/sdd must not crash ---------------------------------
o="$tmp/outside"
rm -rf "$o"; mkdir -p "$o"
cp -R "$root/docs/examples/bm/docs/sdd/." "$o/"
out=$(sh "$scripts/validate.sh" "$o" 2>&1); code=$?
if [ "$code" -le 1 ] && ! echo "$out" | grep -q Traceback; then ok "validate: runs outside docs/sdd without crashing"; else bad "validate: crashed outside docs/sdd"; fi

echo "passed=$pass failed=$fail"
[ "$fail" -eq 0 ]
