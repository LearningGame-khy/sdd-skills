#!/bin/sh
# Build dist/sdd-skills-<version>.zip with flat sdd-*/ skill folders, plus SHA256SUMS.
# Usage: tools/build-release.sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
version=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$root/plugins/sdd/.claude-plugin/plugin.json")
dist="$root/dist"
name="sdd-skills-$version"
stage="$dist/$name"

"$root/tools/sync-shared.sh" --check

rm -rf "$stage" "$dist/$name.zip" "$dist/SHA256SUMS"
mkdir -p "$stage"
for skill in "$root"/plugins/sdd/skills/sdd-*; do
  cp -R "$skill" "$stage/"
done
cp "$root/LICENSE" "$root/README.md" "$root/CHANGELOG.md" "$stage/"
cp -R "$root/docs" "$stage/docs"
find "$stage" -name '__pycache__' -type d -prune -exec rm -rf {} +

(cd "$dist" && python3 -I -c '
import os, sys, zipfile
name = sys.argv[1]
with zipfile.ZipFile(name + ".zip", "w", zipfile.ZIP_DEFLATED) as z:
    for base, dirs, files in os.walk(name):
        dirs.sort()
        for f in sorted(files):
            path = os.path.join(base, f)
            info = zipfile.ZipInfo.from_file(path, arcname=os.path.relpath(path, name))
            info.date_time = (2026, 1, 1, 0, 0, 0)  # reproducible archive
            mode = 0o755 if f.endswith(".sh") else 0o644  # ignore local umask
            info.external_attr = (0o100000 | mode) << 16
            with open(path, "rb") as fh:
                z.writestr(info, fh.read(), zipfile.ZIP_DEFLATED)
' "$name")
rm -rf "$stage"

(cd "$dist" && if command -v sha256sum >/dev/null 2>&1; then sha256sum "$name.zip"; else shasum -a 256 "$name.zip"; fi) > "$dist/SHA256SUMS"
echo "built dist/$name.zip"
cat "$dist/SHA256SUMS"
