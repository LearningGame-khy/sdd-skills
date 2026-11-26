---
template: plan@1.0.0
feature: 0001-bookmark-tags
spec_sha256: ae3e31938b66a89f2540333ce3e4c9434212a6372b434e454724d92e05db593b
status: draft
created: 2026-11-06
updated: 2026-11-06
---

# Plan: Bookmark Tags

## Summary

Add two SQLite tables (`tags`, `bookmark_tags`) through schema migration v2, a small `tags` module for validation, store methods for attach/detach/filter, and two new argparse subcommands plus a `--tag` option on `list`. Tag links are removed by `ON DELETE CASCADE`, which needs `PRAGMA foreign_keys=ON` on every connection. This reuses the existing store and CLI patterns and adds no dependency.

## Technical Context

| Item | Value |
|---|---|
| Languages and versions | Python 3.12 [ASSUMED] |
| Key dependencies | Standard library only: `argparse`, `sqlite3`, `shutil.get_terminal_size` [ASSUMED] |
| Storage | One SQLite file, default `~/.local/share/bm/bm.db`; schema version kept in `PRAGMA user_version`, currently 1 [ASSUMED] |
| Testing tools | pytest with a `tmp_db` fixture in `tests/conftest.py` [ASSUMED]; ruff; mypy --strict |
| Target platform | Linux and macOS terminals; CI on GitHub Actions `ubuntu-latest` [ASSUMED] |
| Performance and scale limits | 10,000 bookmarks × 5 tags; `bm list --tag` at most 1 s on the CI runner (SC-01) |

## Constitution Check

| Principle | Result | Notes |
|---|---|---|
| P-01 | PASS | Every task that changes behavior has a test file in File Plan. |
| P-02 | PASS | New module `tags.py` is fully typed; `mypy --strict src` in tasks. |
| P-03 | PASS | ruff runs in CI unchanged. |
| P-04 | PASS | No new runtime dependency; `shutil` and `sqlite3` are stdlib. |
| P-05 | PASS | Migration v2 with `tests/test_migration.py::test_upgrade_v1_to_v2`; tag/untag run inside the existing `Store.transaction()` context. |
| P-06 | PASS | Unknown id → 1, invalid tag → 2, errors on stderr (REQ-005, REQ-006). |

## Reuse / Existing Code

| Existing code | Reuse? | Reason |
|---|---|---|
| `src/bm/store.py` `Store` class and `transaction()` context manager [ASSUMED] | yes | Already wraps one command in one transaction (P-05). |
| `src/bm/migrations.py` numbered migration list [ASSUMED] | yes | Add `migrate_v2` next to `migrate_v1`. |
| `src/bm/cli.py` argparse subparser setup and `BmError` → exit code mapping [ASSUMED] | yes | New subcommands follow the same pattern; exit codes come from P-06 mapping. |
| `src/bm/render.py` `format_row()` [ASSUMED] | yes | Extend with tags and width fitting instead of writing a new formatter. |
| `src/bm/util.py` `slugify()` [ASSUMED] | no | Changes text (lowercases, replaces spaces); REQ-009 requires tags to be kept exactly as typed. |

## Architecture

```
argv ──► cli.py ──parse──► tags.parse_tags()   (validation, REQ-006)
            │                    │
            ▼                    ▼
        Store.add_tags / remove_tags / list_bookmarks(tag=)   (one transaction per command)
            │
            ▼
        SQLite: bookmarks ──< bookmark_tags >── tags
            │
            ▼
        render.format_row(bookmark, tags, width)   (REQ-004, REQ-010)
```

- `tags.py` owns tag validation and parsing. It holds no state.
- `Store` owns all stored state: bookmarks, tags, and links. Unused tag rows are deleted by `Store` in the same transaction that removes the last link.
- `render.py` owns output formatting; it reads terminal width once per command.

## Boundaries

| Item | Value |
|---|---|
| Owns | `src/bm/tags.py`; tag methods in `Store`; `tag`/`untag` subcommands; `--tag` option of `list`; migration v2 |
| Does not own | Behavior of `bm add`; bookmark URL/title columns; the database path logic |
| Allowed dependencies | Python standard library only |
| Re-plan when | A multi-tag filter is requested; collections exceed 10,000 bookmarks; tag identity changes (REQ-009) |

## Decisions

| Decision | Reason | Alternatives rejected |
|---|---|---|
| Normalized tables `tags` + `bookmark_tags` | Filter by tag is an indexed join; tags are not duplicated per bookmark. | Comma-separated `tags` column on `bookmarks` (filter needs `LIKE`, breaks on partial matches); JSON column (needs JSON1, harder to index). |
| `ON DELETE CASCADE` for REQ-008 | Removal stays correct even if a later command deletes bookmarks. | Explicit delete in `Store.remove()` (easy to forget in future delete paths). |
| Validate tags before opening a transaction | REQ-006 requires no data change; failing early avoids a rollback path. | Validate inside the store (mixes concerns). |
| Exact-text `UNIQUE` on `tags.name` (no `COLLATE NOCASE`) | REQ-009 (D-07) requires case-sensitive identity. | `COLLATE NOCASE` (contradicts REQ-009). |

## Data Model

- `tags(id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE CHECK(length(name) BETWEEN 1 AND 32))`
- `bookmark_tags(bookmark_id INTEGER NOT NULL REFERENCES bookmarks(id) ON DELETE CASCADE, tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE, PRIMARY KEY (bookmark_id, tag_id))`
- Index `bookmark_tags_tag_idx ON bookmark_tags(tag_id)` for the filter.
- A tag row with no links is deleted in the same transaction (spec Key Entities: a tag exists only while a bookmark carries it).
- `PRAGMA user_version`: 1 → 2.

## Interfaces & Contracts

| Command | Arguments | stdout | stderr | Exit |
|---|---|---|---|---|
| `bm tag <id> <tag>...` | id: int; tags: 1+ strings matching `^[A-Za-z0-9_-]{1,32}$` | nothing | usage or error text | 0 ok; 1 unknown id; 2 usage/invalid tag |
| `bm untag <id> <tag>...` | same | nothing | `bm: bookmark <id> has no tag '<tag>'` per missing tag | 0 ok (also with missing tags); 1 unknown id; 2 usage/invalid tag |
| `bm list [--tag <tag>]` | optional tag, same pattern | one line per bookmark: `<id>  <title or url>  [t1, t2]`; empty filter result: `No bookmarks tagged '<tag>'.` | usage text | 0 ok; 2 invalid tag |

`bm --help` and `bm <cmd> --help` list the new commands and option. No machine-readable output is added in this feature.

## File Plan

| Path | Action | Component |
|---|---|---|
| `src/bm/migrations.py` | modify | store |
| `src/bm/store.py` | modify | store |
| `src/bm/tags.py` | create | tags |
| `src/bm/cli.py` | modify | cli |
| `src/bm/render.py` | modify | render |
| `tests/test_migration.py` | modify | store |
| `tests/test_tags.py` | create | tags |
| `tests/test_store_tags.py` | create | store |
| `tests/test_tags_cli.py` | create | cli |
| `tests/test_list_cli.py` | modify | cli |
| `tests/test_render.py` | modify | render |
| `tests/test_perf.py` | create | store |
| `README.md` | modify | docs |

## Requirements Traceability

| ID | Component | Verification method | Check location |
|---|---|---|---|
| REQ-001 | store, cli | test | `tests/test_tags_cli.py::test_tag_adds_tags`, `::test_tag_existing_is_noop` |
| REQ-002 | store, cli | test | `tests/test_tags_cli.py::test_untag_removes_tag` |
| REQ-003 | store, cli | test | `tests/test_list_cli.py::test_list_filter_by_tag`, `::test_list_filter_empty_message` |
| REQ-004 | render | test | `tests/test_render.py::test_row_shows_sorted_tags` |
| REQ-005 | cli | test | `tests/test_tags_cli.py::test_unknown_id_exit_1` |
| REQ-006 | tags, cli | test | `tests/test_tags.py::test_invalid_tags_rejected`, `tests/test_tags_cli.py::test_invalid_tag_changes_nothing` |
| REQ-007 | cli | test | `tests/test_tags_cli.py::test_untag_missing_tag_notice` |
| REQ-008 | store | test | `tests/test_store_tags.py::test_rm_cascades_tags` |
| REQ-009 | store | test | `tests/test_store_tags.py::test_tag_identity_is_case_sensitive` |
| REQ-010 | render | manual | T008 checkpoint: real 80-column terminal (plus unit test `tests/test_render.py::test_row_fits_width` for the pure function) |
| MN-01 | store | test | `tests/test_store_tags.py::test_tagging_keeps_url_and_title` |
| MN-02 | store | test | `tests/test_migration.py::test_upgrade_v1_to_v2` |
| EC-01 | tags | test | `tests/test_tags.py::test_length_boundary` |
| EC-02 | cli | test | `tests/test_tags_cli.py::test_tag_without_tags_is_usage_error` |
| EC-03 | render | test | `tests/test_render.py::test_row_shows_sorted_tags` |
| EC-05 | store | test | `tests/test_tags_cli.py::test_tag_existing_is_noop` |
| EC-08 | store, tags | test | `tests/test_store_tags.py::test_tag_identity_is_case_sensitive`, `tests/test_tags.py::test_invalid_tags_rejected` |
| EC-09 | store | test | `tests/test_store_tags.py::test_rm_cascades_tags` |
| EC-10 | cli | test | `tests/test_tags_cli.py::test_untag_missing_tag_notice` |
| SC-01 | store | test | `tests/test_perf.py::test_filter_10k_under_1s` |
| SC-02 | – | manual | Ask requesters of #12 and #19 on 2026-12-31 |

## Error Handling & Failure Modes

| Failure | Detection | User-visible result | Recovery |
|---|---|---|---|
| Unknown bookmark id | `Store.get(id)` returns None before any write | `bm: no bookmark with id 99`, exit 1 | None needed; no data changed |
| Invalid or missing tag | `tags.parse_tags()` raises `UsageError` before the transaction | argparse-style usage line, exit 2 | None needed |
| Database locked by another `bm` process | `sqlite3.OperationalError: database is locked` after 5 s busy timeout | Existing message `bm: database is busy, try again`, exit 1 [ASSUMED] | Transaction rolled back; user retries |
| Migration v2 fails half-way | Exception inside the migration transaction | `bm: upgrade failed: <reason>`, exit 1 | Migration runs in one transaction; file stays at v1 |
| `foreign_keys` pragma off on a connection | `test_rm_cascades_tags` fails | Orphan links would make removed bookmarks reappear in filters | `Store.__init__` sets the pragma on every connection |

## Test Strategy

- Unit: `tests/test_tags.py` (validation, boundaries), `tests/test_render.py` (format and width fitting as a pure function of rows and width).
- Store: `tests/test_store_tags.py` against a temporary database from the existing `tmp_db` fixture [ASSUMED]; `tests/test_migration.py` builds a v1 file with three bookmarks and upgrades it.
- CLI: `tests/test_tags_cli.py`, `tests/test_list_cli.py` call `cli.main(argv)` and capture stdout, stderr, and exit code.
- Performance: `tests/test_perf.py` seeds 10,000 bookmarks × 5 tags and times one filter; marked `@pytest.mark.slow`, run in CI.
- Manual: REQ-010 in a real terminal (T008), because terminal width detection depends on the terminal.
- Regression: existing `tests/test_add.py`, `tests/test_list_cli.py`, `tests/test_rm.py`, `tests/test_cli_contract.py` stay green [ASSUMED].

## Rollout & Migration

1. On first run after upgrade, `Store` sees `user_version = 1` and runs `migrate_v2` in one transaction (create tables, index, set version 2). No user action (MN-02).
2. Rollback: an older `bm` opening a v2 file ignores the extra tables; bookmarks still work. Tags are lost only if the user deletes the tables by hand.
3. Release note in README: new commands and the schema upgrade.

## Risks & Trade-offs

| Risk | Impact | Mitigation |
|---|---|---|
| Case-sensitive identity (REQ-009) produces near-duplicate tags such as `Work` and `work`. | Users may see split groups. | Accepted by user in D-07; revisit after feedback. |
| Terminal width detection differs across terminals. | Lines may wrap in some terminals (REQ-010). | Manual check T008 in three terminals; fallback width 80. |
| Perf test flaky on slow CI runners. | False failures. | Threshold 1 s with seed data built outside the timed section. |

## Complexity Justification

N/A — no principle violations
