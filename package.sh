#!/usr/bin/env bash
# Builds dist/job-hunter.zip for upload as a skill.
# The ZIP holds one folder named after the skill, with SKILL.md at its top.
set -euo pipefail
cd "$(dirname "$0")"
name=$(sed -n 's/^name: *//p' skill/SKILL.md | head -1)
rm -rf dist && mkdir -p "dist/$name"
cp -R skill/. "dist/$name/"
cp LICENSE "dist/$name/LICENSE"
find dist -name '__pycache__' -prune -exec rm -rf {} +
(cd dist && zip -qr "$name.zip" "$name")
rm -rf "dist/$name"
echo "Built dist/$name.zip"
