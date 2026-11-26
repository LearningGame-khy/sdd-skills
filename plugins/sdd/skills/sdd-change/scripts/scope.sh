#!/bin/sh
# List files changed on this feature branch compared with the plan (conventions §14).
# Usage: scope.sh docs/sdd/NNNN-summary
# Compares the merge-base with the base branch to the working tree (uncommitted and untracked
# files included). Files under docs/sdd/ are ignored. Output lines:
#   BASE <branch> <commit>   PLANNED <path>   UNPLANNED <path>   UNCHANGED <path>
# Exit codes: 0 = listed, 2 = could not run (not git, no base branch, no plan).
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ "$#" -ne 1 ]; then
  echo "usage: scope.sh docs/sdd/NNNN-summary" >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "NOT-RUN scope: python3 is not available"
  exit 2
fi
exec python3 -I "$here/validate.py" --assets "$here/../assets" --scope "$1"
