#!/bin/sh
# What a pull request has to pass, here or on GitHub (as your user, not root):
#   tools/ci.sh <work folder> [<Solwind checkout>]      without a checkout: Solwind's main, downloaded
# Builds solwind-plugin in the work folder, then lets it check and build every plugin of HEAD, and tries
# tools/catalog.py itself.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
work=${1:?work folder}
mkdir -p "$work"
solwind=${2:-$work/Solwind}
[ -d "$solwind" ] || git clone -q --depth 1 https://github.com/Solwind-app/Solwind.git "$solwind"
{ cmake -S "$solwind/backend" -B "$work/build" -G Ninja -DCMAKE_BUILD_TYPE=Release -DSOLWIND_BUILD_TESTS=OFF \
    && cmake --build "$work/build"; } > "$work/log" 2>&1 || { cat "$work/log"; exit 1; }
python3 "$here/tools/catalog.py" check --tool "$work/build/solwind-plugin"
SOLWIND_PLUGIN="$work/build/solwind-plugin" python3 "$here/tools/test_catalog.py"
