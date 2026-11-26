#!/bin/sh
# Regenerate the feature index docs/sdd/README.md from each folder's spec.md or change.md.
# Usage: index.sh [docs/sdd] [--print]
# Run it after any status change, and to resolve a merge conflict in README.md.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
dir="${1:-docs/sdd}"
if ! command -v python3 >/dev/null 2>&1; then
  echo "NOT-RUN index: python3 is not available; update docs/sdd/README.md by hand (conventions §8)."
  exit 2
fi
if [ "${2:-}" = "--print" ]; then
  exec python3 -I "$here/validate.py" --assets "$here/../assets" --index "$dir"
fi
exec python3 -I "$here/validate.py" --assets "$here/../assets" --index --write "$dir"
