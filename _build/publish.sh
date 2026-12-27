#!/bin/bash
# Rebuilds the site and puts it online. To show a contact address: SUPPORT_EMAIL=... bash _build/publish.sh
set -e
cd "$(dirname "$0")/.."
python3 -I _build/build.py
git add -A
git diff --cached --quiet || git commit -qm "Update site"
git push -q
echo "Published. The website updates within a few minutes."
