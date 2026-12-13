#!/bin/bash
# Fetch the pinned systemd commit into $SRC and apply the measurement patch.
# Does nothing if $SRC is already at that commit with the patch applied.
set -euo pipefail
# shellcheck source=../config.sh
. "$(dirname "$0")/../config.sh"

mkdir -p "$WORK"
if [[ ! -d $SRC/.git ]]; then
        git init -q "$SRC"
        git -C "$SRC" remote add origin "$SYSTEMD_GIT"
fi

if [[ $(git -C "$SRC" rev-parse -q --verify HEAD 2>/dev/null) == "$SYSTEMD_REF" ]] &&
   git -C "$SRC" apply --reverse --check "$ROOT"/patches/*.patch 2>/dev/null; then
        echo "systemd $SYSTEMD_REF already checked out and patched"
        exit 0
fi

git -C "$SRC" remote set-url origin "$SYSTEMD_GIT"
git -C "$SRC" fetch -q --depth=1 origin "$SYSTEMD_REF"
git -C "$SRC" checkout -q --force --detach FETCH_HEAD
git -C "$SRC" clean -q -fdx
git -C "$SRC" apply "$ROOT"/patches/*.patch

echo "systemd $(git -C "$SRC" rev-parse HEAD) + $(cd "$ROOT/patches" && echo *.patch)"
