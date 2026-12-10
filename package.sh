#!/usr/bin/env bash
# Builds two ZIPs in dist/:
#   job-hunter.zip         the bare skill, for uploading under Skills.
#                          One folder named after the skill, with SKILL.md at its top.
#   job-hunter-plugin.zip  the skill as a plugin, with its manifest and icon,
#                          for uploading under Plugins.
set -euo pipefail
cd "$(dirname "$0")"
name=$(sed -n 's/^name: *//p' skill/SKILL.md | head -1)
rm -rf dist && mkdir -p "dist/$name" dist/plugin/.claude-plugin

# Skill ZIP
cp -R skill/. "dist/$name/"
cp LICENSE "dist/$name/LICENSE"

# Plugin ZIP: plugin.json and icon at .claude-plugin/, the skill in skill/
cp .claude-plugin/plugin.json .claude-plugin/icon.png dist/plugin/.claude-plugin/
cp -R skill dist/plugin/skill
cp LICENSE README.md dist/plugin/

find dist -name '__pycache__' -prune -exec rm -rf {} +
(cd dist && zip -qr "$name.zip" "$name")
(cd dist/plugin && zip -qr "../$name-plugin.zip" .)
rm -rf "dist/$name" dist/plugin
echo "Built dist/$name.zip and dist/$name-plugin.zip"
