#!/bin/sh
# Print the SHA-256 of a document body (conventions §10).
# The body is everything after the closing "---" of a leading YAML frontmatter block.
# Files without frontmatter are hashed whole. Prints "unknown" if no hashing tool exists.
# Usage: hash.sh <file>
set -eu

if [ "$#" -ne 1 ] || [ ! -f "$1" ]; then
  echo "usage: hash.sh <file>" >&2
  exit 2
fi

body() {
  awk '
    NR == 1 && $0 == "---" { in_fm = 1; next }
    in_fm && $0 == "---"   { in_fm = 0; next }
    !in_fm                 { print }
  ' "$1"
}

if command -v sha256sum >/dev/null 2>&1; then
  body "$1" | sha256sum | cut -d' ' -f1
elif command -v shasum >/dev/null 2>&1; then
  body "$1" | shasum -a 256 | cut -d' ' -f1
elif command -v python3 >/dev/null 2>&1; then
  body "$1" | python3 -I -c 'import hashlib,sys;print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())'
else
  echo unknown
fi
