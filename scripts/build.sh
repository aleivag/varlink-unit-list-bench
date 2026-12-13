#!/bin/bash
# Build only what the benchmark needs: the manager and varlinkctl.
set -euo pipefail
# shellcheck source=../config.sh
. "$(dirname "$0")/../config.sh"

if [[ ! -f $BUILD/build.ninja ]]; then
        # shellcheck disable=SC2086
        meson setup "$BUILD" "$SRC" \
                --buildtype="$BUILDTYPE" \
                -Dman=disabled -Dhtml=disabled -Dtests=false \
                $MESON_EXTRA_ARGS
fi
ninja -C "$BUILD" systemd varlinkctl
