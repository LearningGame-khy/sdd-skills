#!/bin/sh
# Validate SDD artifacts against the templates and conventions.
# Usage: validate.sh <docs/sdd | docs/sdd/NNNN-summary | file> [--strict]
# Exit codes: 0 = no FAIL, 1 = at least one FAIL, 2 = could not run.
# --strict also exits 1 when there are WARN results.
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "NOT-RUN validate: python3 is not available; check the artifacts by hand (conventions §13)."
  exit 2
fi

exec python3 -I "$here/validate.py" --assets "$here/../assets" "$@"
