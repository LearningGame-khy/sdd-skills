#!/bin/sh
# Copy shared/ files into each skill folder as listed in shared/MANIFEST.
# Usage: tools/sync-shared.sh          copy (overwrite) every listed file
#        tools/sync-shared.sh --check  exit 1 if any copy is missing or differs (CI)
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
manifest="$root/shared/MANIFEST"
skills_dir="$root/plugins/sdd/skills"
mode="${1:-copy}"
status=0
skills=$(awk '$1 == "SKILLS" { $1 = ""; print }' "$manifest")

handle() {
  skill=$1
  path=$2
  src="$root/shared/$path"
  dst="$skills_dir/$skill/$path"
  if [ ! -f "$src" ]; then
    echo "missing source: shared/$path" >&2
    status=1
    return
  fi
  if [ "$mode" = "--check" ]; then
    if [ -L "$dst" ]; then
      echo "symlink not allowed: $skill/$path" >&2
      status=1
    elif ! cmp -s "$src" "$dst"; then
      echo "out of sync: $skill/$path" >&2
      status=1
    fi
  else
    mkdir -p "$(dirname "$dst")"
    cp "$src" "$dst"
    case "$path" in *.sh) chmod +x "$dst" ;; esac
  fi
}

grep -v '^[[:space:]]*#' "$manifest" | grep -v '^SKILLS ' | while read -r target path; do
  [ -n "${target:-}" ] || continue
  if [ "$target" = "*" ]; then
    for s in $skills; do handle "$s" "$path"; done
  else
    handle "$target" "$path"
  fi
  # propagate failures out of the pipeline subshell
  [ "$status" -eq 0 ] || echo FAIL
done | grep -q FAIL && status=1

if [ "$mode" = "--check" ]; then
  [ "$status" -eq 0 ] && echo "shared files in sync"
fi
exit "$status"
