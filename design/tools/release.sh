#!/usr/bin/env bash
# Build the V2 showcase into the repository root, which GitHub Pages serves.
# usage: design/tools/release.sh            (run from anywhere; needs python3 with Pillow, node with playwright)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export NODE_PATH="${NODE_PATH:-$(npm root -g)}"
rm -rf thumbs
python3 design/tools/build_v2.py . .
node design/tools/shoot.js "$ROOT"
python3 design/tools/thumbs.py "$ROOT"
python3 design/tools/gen_docs.py "$ROOT" design/docs
node design/tools/check_v2.js "$ROOT" /tmp/pk-check-shots
