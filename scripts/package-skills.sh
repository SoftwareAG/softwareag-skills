#!/usr/bin/env bash
# package-skills.sh - zip every skill under skills/<skill>/ into dist/.
#
# Each archive is named <skill>.zip and unpacks to <skill>/SKILL.md: a folder
# any agent that supports Agent Skills can load, and the shape Claude Desktop
# and claude.ai expect on upload. A SHA256SUMS file covers all archives.
#
# Usage: scripts/package-skills.sh [<dist-dir>]   (default: dist/ at the repo root)
#
# Copyright 2026 Software GmbH. Licensed under the Apache License, Version 2.0; see LICENSE.

set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dist="${1:-${repo}/dist}"

command -v zip >/dev/null || { echo "package-skills: zip is not installed" >&2; exit 1; }
mkdir -p "$dist"
dist="$(cd "$dist" && pwd)"

count=0
for skill_dir in "$repo"/skills/*/; do
  name="$(basename "$skill_dir")"
  [ -f "${skill_dir}SKILL.md" ] || continue
  rm -f "${dist}/${name}.zip"
  (cd "${repo}/skills" && zip -qr -X "${dist}/${name}.zip" "$name" -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
  echo "package-skills: ${name}.zip"
  count=$((count + 1))
done

[ "$count" -gt 0 ] || { echo "package-skills: no skills found" >&2; exit 1; }
(cd "$dist" && sha256sum ./*.zip > SHA256SUMS)
echo "package-skills: ${count} skill(s) packaged, checksums in SHA256SUMS"
