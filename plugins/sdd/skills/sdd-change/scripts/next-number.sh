#!/bin/sh
# Print the next feature number (NNNN) for an SDD docs folder.
# Usage: next-number.sh [docs/sdd]
# The next number is the highest existing NNNN-* folder number plus one, starting at 0001.
set -eu

dir="${1:-docs/sdd}"
max=0
if [ -d "$dir" ]; then
  for path in "$dir"/[0-9][0-9][0-9][0-9]-*; do
    [ -d "$path" ] || continue
    num=$(basename "$path" | cut -c1-4)
    # Strip leading zeros so the shell does not read the number as octal.
    num=$(printf '%s' "$num" | sed 's/^0*//')
    [ -n "$num" ] || num=0
    if [ "$num" -gt "$max" ]; then
      max=$num
    fi
  done
fi

next=$((max + 1))
if [ "$next" -gt 9999 ]; then
  echo "next-number: feature number would exceed 9999" >&2
  exit 1
fi
printf '%04d\n' "$next"
