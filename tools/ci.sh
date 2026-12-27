#!/bin/sh
# What a pull request has to pass, here or on GitHub (as your user, not root):
#   tools/ci.sh <work folder> [<Solwind checkout>]      without a checkout: the newest released Solwind, downloaded
# The released one is what everybody who gets the plugins has; Solwind's main may already differ from it.
# Builds solwind-plugin in the work folder, then lets it check and build every plugin of HEAD, and tries
# tools/catalog.py itself.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
work=${1:?work folder}
mkdir -p "$work"
solwind=${2:-}
if [ -z "$solwind" ]; then
    solwind=$work/Solwind
    url=https://github.com/Solwind-app/Solwind.git
    tag=$(git ls-remote --tags --refs --sort=-version:refname "$url" | sed 's|.*refs/tags/||' | grep -E '^v[0-9]+(\.[0-9]+)*$' | head -n 1)
    [ -n "$tag" ] || { echo "ci.sh: no released Solwind found ($url)" >&2; exit 1; }
    # (also over the one of an earlier run)
    git init -q "$solwind"
    git -C "$solwind" fetch -q --depth 1 "$url" "refs/tags/$tag"
    git -C "$solwind" checkout -q --force --detach FETCH_HEAD
    echo "Solwind $tag"
fi
{ cmake -S "$solwind/backend" -B "$work/build" -G Ninja -DCMAKE_BUILD_TYPE=Release -DSOLWIND_BUILD_TESTS=OFF \
    && cmake --build "$work/build"; } > "$work/log" 2>&1 || { cat "$work/log"; exit 1; }
python3 "$here/tools/catalog.py" check --tool "$work/build/solwind-plugin"
SOLWIND_PLUGIN="$work/build/solwind-plugin" python3 "$here/tools/test_catalog.py"
