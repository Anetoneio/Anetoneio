#!/usr/bin/env bash
# Usage: bash setup.sh your-github-username
set -e
[ -z "$1" ] && { echo "Usage: bash setup.sh <github-username>"; exit 1; }
sed -i.bak "s/YOURNAME/$1/g" README.md && rm -f README.md.bak
echo "Done. Now edit the About, Tech stack and Connect sections in README.md."
