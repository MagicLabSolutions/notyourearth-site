#!/bin/sh
# Publishes notyourearth.com: what is committed on main, and only the files a visitor needs. Run: ./deploy.sh
set -eu
cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:$PATH"
[ "$(git branch --show-current)" = main ] || { echo "Deploy from main."; exit 1; }
python3 build.py
git diff --quiet HEAD -- || { echo "Commit the changes first."; exit 1; }
mkdir -p dist
git archive HEAD index.html 404.html robots.txt sitemap.xml pt-BR assets | tar -x -C dist
firebase deploy --only hosting --project magiclabsolutions
