#!/bin/bash
# fetch -> build -> start test manager -> benchmark -> report -> stop.
# Results land in results/<timestamp>/: bench.json, meta.json, report.md.
set -euo pipefail
# shellcheck source=config.sh
. "$(dirname "$0")/config.sh"

"$ROOT/scripts/fetch.sh"
"$ROOT/scripts/build.sh"

trap '"$ROOT/scripts/stop-manager.sh"' EXIT
"$ROOT/scripts/start-manager.sh"

mkdir -p "$RESULTS"
jq -n \
        --arg date "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
        --arg systemd "$SYSTEMD_GIT @ $(git -C "$SRC" rev-parse HEAD)" \
        --arg patches "$(cd "$ROOT/patches" && echo *.patch)" \
        --arg buildtype "$BUILDTYPE${MESON_EXTRA_ARGS:+ $MESON_EXTRA_ARGS}" \
        --arg kernel "$(uname -r)" \
        --arg cpu "$(lscpu | sed -n 's/^Model name: *//p' | head -1)" \
        --arg cpus "$(nproc)" \
        '{date: $date, systemd: $systemd, patches: $patches, buildtype: $buildtype, kernel: $kernel, cpu: $cpu, cpus: $cpus}' \
        > "$RESULTS/meta.json"

python3 -I "$ROOT/scripts/bench.py" \
        --socket "$SOCKET" \
        --idl-source "$SRC/src/shared/varlink-io.systemd.Unit.c" \
        --inner-filter-file "$INNER_FILTER_FILE" \
        --rounds "$ROUNDS" \
        --out "$RESULTS/bench.json"
python3 -I "$ROOT/scripts/report.py" "$RESULTS/bench.json" > "$RESULTS/report.md"
echo "report: $RESULTS/report.md"
