#!/bin/bash
# Measure one nested object and each of its inner fields on the current build of
# work/systemd, count its syscalls and dump its values. Used to evaluate the
# proposals for context objects (patches/proposals/ex-*.patch).
#
#   scripts/object-check.sh SECTION STRUCT LABEL OUTDIR    # e.g. context.Exec ExecContext
#   scripts/object-compare.py SECTION OUTDIR/A/dump.json OUTDIR/B/dump.json
#
# Run from the repo root after ./run.sh (or fetch.sh + build.sh). Starts and stops
# its own test manager. Needs sudo for strace.
set -euo pipefail
. ./config.sh
SECTION=$1; STRUCT=$2; LABEL=$3; OUT=$4/$LABEL; mkdir -p "$OUT"
trap './scripts/stop-manager.sh' EXIT
./scripts/start-manager.sh >/dev/null
PID=$(systemctl --user show -P MainPID "$MGR_UNIT")
VL() { "$BUILD/varlinkctl" call --collect "$SOCKET" io.systemd.Unit.List "$1"; }

# 1. Timing, same method as bench.py.
python3 -I - "$SOCKET" "$INNER_FILTER_FILE" "$ROOT/scripts" "$SRC/src/shared/varlink-io.systemd.Unit.c" \
        "$SECTION" "$STRUCT" > "$OUT/timing.json" <<'PY'
import json, statistics, sys
sys.path.insert(0, sys.argv[3])
from bench import Client, idl_fields
c = Client(sys.argv[1], sys.argv[2])
src, sec, struct = open(sys.argv[4]).read(), sys.argv[5], sys.argv[6]
_, n, _ = c.list(["context.ID"])
def paired(base, test, rounds=31):
    d = []
    for r in range(rounds):
        if r % 2: t = test()[0]; b = base()[0]
        else: b = base()[0]; t = test()[0]
        d.append(t - b)
    return statistics.median(d) / n
out = {"units": n, "section": sec}
out["top"] = paired(lambda: c.list(["context.ID"]), lambda: c.list(["context.ID", sec]))
out["inner"] = {}
for f in idl_fields(src, struct):
    out["inner"][f] = paired(lambda: c.list(["context.ID", sec], ["__none__"]),
                             lambda: c.list(["context.ID", sec], [f]))
c.set_inner(None)
print(json.dumps(out, indent=1))
PY
python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print("%s %.1f µs/unit, inner sum %.1f" % (d["section"], d["top"], sum(d["inner"].values())))' "$OUT/timing.json"

# 2. Syscalls for one List() with the object, minus one without it, per unit that has it.
for t in base obj; do
        f='{"fields":["context.ID"]}'; [[ $t == obj ]] && f="{\"fields\":[\"context.ID\",\"$SECTION\"]}"
        sudo strace -f -c -o "$OUT/strace-$t.txt" -p "$PID" & sp=$!
        sleep 0.7; VL "$f" >/dev/null; sleep 0.5
        sudo kill -INT "$sp"; wait "$sp" 2>/dev/null || true
done
VL "{\"fields\":[\"context.ID\",\"$SECTION\"]}" > "$OUT/dump.json"
python3 -I - "$OUT" "$SECTION" <<'PY' | tee "$OUT/syscalls.txt"
import json, os, sys
def parse(fn):
    d = {}
    for l in open(fn):
        p = l.split()
        if len(p) >= 5 and p[0][0].isdigit() and p[-1] != "total":
            d[p[-1]] = int(p[3])
    return d
o, sec = sys.argv[1], sys.argv[2]
top, sub = sec.split(".")
a = parse(os.path.join(o, "strace-base.txt")); b = parse(os.path.join(o, "strace-obj.txt"))
n = sum(1 for u in json.load(open(os.path.join(o, "dump.json"))) if (u.get(top) or {}).get(sub))
diff = {k: round((b.get(k, 0) - a.get(k, 0)) / n, 1) for k in set(a) | set(b)}
diff = {k: v for k, v in diff.items() if abs(v) >= 0.1}
print(f"units with {sec}: {n}; syscalls per unit: {round(sum(diff.values()), 1)}; {dict(sorted(diff.items(), key=lambda x: -x[1]))}")
PY
