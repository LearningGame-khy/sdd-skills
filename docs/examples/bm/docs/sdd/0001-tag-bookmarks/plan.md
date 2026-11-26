---
template: plan@1.0.0
feature: 0001-tag-bookmarks
spec_body_sha256: 1e0d997f44271a482cfd80f9954394386ff493e3c4ebc06a1590bf95e2fb04da
created: 2026-11-26
updated: 2026-11-26
---

# Plan: Tag bookmarks

## Summary

Add a `tags` table next to `bookmarks`, created with `CREATE TABLE IF NOT EXISTS` when the store opens, so old databases upgrade in place. `Store` gains `add_tags`, `remove_tags`, `exists`, and an optional `tag` filter on `list`; every tag goes through one `normalize_tag` helper (`str.casefold()`) before it touches SQL. `cli.py` adds `tag`/`untag` subcommands and `list --tag`, validates all tags before any write, and keeps the existing output format.

## Technical Context

| Item | Value |
|---|---|
| Languages and versions | Python 3.13.5 on the dev machine (`python3 --version`); no minimum version declared [ASSUMED: 3.9+ since `typing.List` is used] |
| Key dependencies | Standard library only: argparse, sqlite3 [VERIFIED: src/bm/cli.py:3] [VERIFIED: src/bm/store.py:4] |
| Storage | One SQLite file, `bookmarks(id INTEGER PRIMARY KEY AUTOINCREMENT, url, title)` [VERIFIED: src/bm/store.py:24] |
| Testing tools | unittest, CLI tests call `bm.cli.main` via `run()` helper [VERIFIED: tests/test_cli.py:13]; mypy 1.15.0 |
| Target platform | Any OS with Python 3 and its bundled sqlite3 [ASSUMED] |
| Performance and scale limits | SC-01: `bm list --tag` under 1 s with 10,000 bookmarks and 1,000 tags; needs an index on the tag column |

## Spec Gaps

None

## Constitution Check

| Principle | Result | Notes |
|---|---|---|
| P-01 | PASS | New tests join the existing suite; `python3 -m unittest discover -s tests` stays green |
| P-02 | PASS | New `Store` methods and CLI code are fully annotated; `mypy src` must report no issues |
| P-03 | PASS | Every REQ and MN has a test in `tests/test_cli.py` driving `bm.cli.main` (see Requirements Traceability) |
| P-04 | PASS | No new imports outside the standard library |
| P-05 | PASS | Schema change is additive (`CREATE TABLE/INDEX IF NOT EXISTS`) and runs on every open; REQ-008 test opens an old-schema file |
| P-06 | FAIL | REQ-010 usage errors keep argparse's `usage: ...` / `bm tag: error: ...` format instead of `bm: <message>`; see Complexity Justification |

## Reuse / Existing Code

| Existing code | Reuse? | Reason |
|---|---|---|
| `Store.__init__` schema creation [VERIFIED: src/bm/store.py:21] | yes | Same `CREATE ... IF NOT EXISTS` pattern for the new table and index |
| `Store.list` [VERIFIED: src/bm/store.py:37] | yes | Gains an optional `tag` argument so ordering and row mapping stay in one place |
| `Store.remove` [VERIFIED: src/bm/store.py:43] | yes | Extended to delete the bookmark's tags in the same transaction (REQ-009) |
| `main` list printing loop [VERIFIED: src/bm/cli.py:34] | yes | Same line format for `list --tag` (REQ-003, REQ-007) |
| Unknown-id error message in `rm` [VERIFIED: src/bm/cli.py:38] | yes | Same `bm: no bookmark with id <id>` text for REQ-005 |
| `run()` test helper [VERIFIED: tests/test_cli.py:13] | yes | All new CLI tests use it |

## Architecture

```
argv ─▶ cli.main ──validate_tag()──▶ Store (store.py) ──▶ SQLite file
          │  tag/untag/list --tag        │ normalize_tag() on every tag
          └─ prints / exit codes         └ bookmarks, tags tables
```

- `cli.py` owns argument parsing, tag validation (REQ-006), messages, and exit codes.
- `store.py` owns the schema, upgrade on open, tag normalization (REQ-011), and transactions.
- State: tags live only in the `tags` table, owned by `Store`.

## Boundaries

| Item | Value |
|---|---|
| Owns | store, cli, tests |
| Does not own | `bm add` behavior, `--db`/`BM_DB` resolution (`default_path`), `__main__.py` |
| Allowed dependencies | Python standard library only |
| Re-plan when | Tags must be displayed (case of stored form starts to matter), multi-tag filters are added, or a second storage backend appears |

## Decisions

| Decision | Reason | Alternatives rejected |
|---|---|---|
| Separate `tags(bookmark_id, tag)` table with primary key `(bookmark_id, tag)` and index on `tag` | Duplicates impossible (REQ-002), fast lookup by tag (SC-01), additive schema (P-05) | Comma-separated column on `bookmarks` (needs `ALTER TABLE`, slow `LIKE` filter, duplicate handling in code) |
| Store tags case-folded with `str.casefold()` in one `normalize_tag` helper used by every Store method that takes a tag | Folds non-ASCII letters too (REQ-011, EC-07); tags are never displayed (spec Out of Scope), so the original case need not be kept | SQLite `COLLATE NOCASE` (folds ASCII only); keeping original case plus a folded column (no reader for it) |
| Delete tags explicitly in `Store.remove` inside the same transaction | Works on existing files without enabling foreign keys per connection | `FOREIGN KEY ... ON DELETE CASCADE` (needs `PRAGMA foreign_keys=ON` on every connection; easy to forget) |
| Validate every tag in the CLI before calling the store, then write all tags in one transaction | All-or-nothing behavior (MN-02) with no partial writes | Validate inside the store loop (partial writes on the n-th bad tag) |
| Run every multi-row write inside `with self.conn:` | Commits on success and rolls back on any error, so MN-02 holds even if SQLite fails mid-write | Relying on the connection closing without commit (implicit, easy to break) |
| Use argparse `nargs="+"` for tags | Missing tags become the standard usage error (REQ-010) with no extra code | Custom check with a `bm:` message (diverges from the other commands' usage errors) |

## Data Model

New table, created on open if missing:

| Table | Column | Constraint |
|---|---|---|
| tags | bookmark_id | INTEGER NOT NULL, refers to `bookmarks.id` (not enforced) |
| tags | tag | TEXT NOT NULL, stored case-folded, 1–32 characters, no whitespace |
| tags | (bookmark_id, tag) | PRIMARY KEY |
| index `tags_tag` | tag | for `list --tag` (SC-01) |

A tag exists only as rows in `tags`; when its last row is removed it no longer exists (spec Key Entities).

## Interfaces & Contracts

| Command | Help | Success | Errors |
|---|---|---|---|
| `bm tag <id> <tag>...` | attach tags to a bookmark | no output, exit 0 | unknown id: stderr `bm: no bookmark with id <id>`, exit 1; invalid tag: stderr `bm: invalid tag '<tag>': use 1 to 32 characters without spaces`, exit 1; no tag: argparse usage on stderr, exit 2 |
| `bm untag <id> <tag>...` | remove tags from a bookmark | no output, exit 0 (also when a tag is not attached) | same as `bm tag` |
| `bm list --tag <tag>` | show only bookmarks with this tag | `<id>\t<url>\t<title>` lines for matching bookmarks, id order; empty output when none (including a tag that could never be valid); exit 0 | none beyond existing `bm list` errors |
| `bm list` | unchanged | unchanged | unchanged |

Store API (internal): `exists(id) -> bool`, `add_tags(id, tags) -> None`, `remove_tags(id, tags) -> None`, `list(tag: Optional[str] = None) -> List[Bookmark]`, `normalize_tag(tag) -> str` (module function).

## File Plan

| Path | Action | Component |
|---|---|---|
| src/bm/store.py | modify | store |
| src/bm/cli.py | modify | cli |
| tests/test_cli.py | modify | tests |
| README.md | modify | cli |

## Requirements Traceability

| ID | Component | Verification method | Check location |
|---|---|---|---|
| REQ-001 | cli | test | tests/test_cli.py::TagTest.test_tag_attaches_tags |
| REQ-002 | store | test | tests/test_cli.py::TagTest.test_retag_keeps_one_copy |
| REQ-003 | cli | test | tests/test_cli.py::TagTest.test_list_tag_filters, test_list_tag_no_match_empty |
| REQ-004 | store | test | tests/test_cli.py::TagTest.test_untag_removes_only_given, test_untag_missing_tag_ok |
| REQ-005 | cli | test | tests/test_cli.py::TagTest.test_unknown_id_fails |
| REQ-006 | cli | test | tests/test_cli.py::TagTest.test_invalid_tags_rejected |
| REQ-007 | cli | test | tests/test_cli.py::TagTest.test_plain_list_unchanged |
| REQ-008 | store | test | tests/test_cli.py::TagTest.test_old_database_upgrades |
| REQ-009 | store | test | tests/test_cli.py::TagTest.test_rm_removes_tags |
| REQ-010 | cli | test | tests/test_cli.py::TagTest.test_missing_tag_usage_error |
| REQ-011 | store | test | tests/test_cli.py::TagTest.test_case_insensitive, test_untag_ignores_case (updated by 0002) |
| MN-01 | store | test | tests/test_cli.py::TagTest.test_other_bookmarks_untouched |
| MN-02 | cli | test | tests/test_cli.py::TagTest.test_invalid_tags_rejected, test_unknown_id_fails |
| MN-03 | store | test | tests/test_cli.py::TagTest.test_old_database_upgrades |
| EC-01 | store | test | tests/test_cli.py::TagTest.test_retag_keeps_one_copy |
| EC-02 | cli | test | tests/test_cli.py::TagTest.test_missing_tag_usage_error |
| EC-03 | cli | test | tests/test_cli.py::TagTest.test_invalid_tags_rejected |
| EC-04 | cli | test | tests/test_cli.py::TagTest.test_list_tag_no_match_empty |
| EC-05 | store | test | tests/test_cli.py::TagTest.test_untag_missing_tag_ok |
| EC-06 | cli | test | tests/test_cli.py::TagTest.test_unknown_id_fails |
| EC-07 | store | test | tests/test_cli.py::TagTest.test_case_insensitive |
| EC-08 | store | test | tests/test_cli.py::TagTest.test_rm_removes_tags |
| EC-09 | cli | test | tests/test_cli.py::TagTest.test_invalid_tags_rejected |
| SC-01 | store | manual | Timing run: seed with `PYTHONPATH=src python3 -c "from bm.store import Store; s=Store('/tmp/bm-perf.sqlite3'); [s.add_tags(s.add(f'https://e{i}.example'), [f't{i % 1000}']) for i in range(10000)]"`, then `time PYTHONPATH=src python3 -m bm --db /tmp/bm-perf.sqlite3 list --tag t1`; result recorded in verify-report.md |

## Error Handling & Failure Modes

| Failure | Detection | User-visible result | Recovery |
|---|---|---|---|
| Unknown bookmark id | `Store.exists` returns False before any write | `bm: no bookmark with id <id>`, exit 1 | Re-run with an id from `bm list` |
| Invalid tag | `validate_tag` in cli before any write | `bm: invalid tag '<tag>': use 1 to 32 characters without spaces`, exit 1 | Re-run with a valid tag |
| Missing tag argument | argparse `nargs="+"` | argparse usage message, exit 2 | Re-run with a tag |
| SQLite error mid-write | `sqlite3.Error` raised inside the transaction | Python traceback (as for existing commands); `with self.conn:` rolls the transaction back, so nothing is written | Re-run; data unchanged |

## Test Strategy

- **CLI tests** (`tests/test_cli.py`, new `TagTest` class): one test per REQ/MN/EC row above, all through `run()` with a temp database per test.
- **Upgrade test:** creates a database with only the old `bookmarks` table via `sqlite3` directly, inserts two rows, then runs `bm tag` and `bm list` (REQ-008, MN-03).
- **Regression:** existing `CliTest` tests (`test_add_prints_id`, `test_list_shows_added`, `test_rm_removes`, `test_rm_unknown_id_fails`) stay unchanged and green.
- **Type check:** `mypy src`.
- **Performance (SC-01):** manual timing command in Requirements Traceability; not part of the unit suite to keep it fast.
- Test data: temp directories only; no fixtures checked in.

## Rollout & Migration

- The `tags` table and index are created on the first open by the new version; old files gain them automatically (P-05). No data is rewritten.
- Rollback: the previous version ignores the extra table, so downgrading keeps all bookmarks (tags are simply not used).

## Risks & Trade-offs

| Risk | Impact | Mitigation |
|---|---|---|
| A Store method forgets `normalize_tag` | Case mismatch between commands (REQ-011) | Single helper; every tag-taking method calls it; REQ-011 test |
| `casefold()` differs from users' expectations for some scripts (e.g., `ß` → `ss`) | Two visually different tags merge | Accepted; spec assumption says non-ASCII case is folded like ASCII |
| Orphan tag rows if a bookmark is deleted by an older version | `list --tag` joins on `bookmarks`, so orphans are never shown | Join in `list`; orphans are harmless |

## Complexity Justification

| Violation or complexity | Why it is needed | Simpler alternative rejected | Approved by |
|---|---|---|---|
| P-06 FAIL: REQ-010 usage errors use argparse's format, not `bm: <message>` | Spec REQ-010 asks for the same usage error as other commands; existing commands already use argparse's format | Custom `bm:` message for missing tags only (inconsistent with every other usage error) | User, 2026-11-26: "1 — approve the exception" |
