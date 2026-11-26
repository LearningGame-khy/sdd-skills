#!/bin/sh
# Check that the plugin version, the CHANGELOG, and (optionally) a git tag agree.
# Usage: tools/check-version.sh [vX.Y.Z]
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
version=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$root/plugins/sdd/.claude-plugin/plugin.json")
status=0

if ! grep -q "^## \[$version\] - [0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}$" "$root/CHANGELOG.md"; then
  echo "CHANGELOG.md has no '## [$version] - YYYY-MM-DD' entry" >&2
  status=1
fi

if python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); sys.exit(any("version" in p for p in d["plugins"]))' "$root/.claude-plugin/marketplace.json"; then :; else
  echo "marketplace.json must not set a plugin version (plugin.json is the only source)" >&2
  status=1
fi

if [ "$#" -ge 1 ]; then
  if [ "$1" != "v$version" ]; then
    echo "tag $1 does not match plugin.json version $version" >&2
    status=1
  fi
fi

[ "$status" -eq 0 ] && echo "version $version is consistent"
exit "$status"
