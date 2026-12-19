#!/bin/bash
# Measure runtime.NeedDaemonReload on the current build of work/systemd, count its
# syscalls, and check that it still detects drop-in changes. Used to evaluate the
# patches in patches/proposals/ (see the README).
#
#   scripts/ndr-check.sh LABEL OUTDIR      # writes OUTDIR/LABEL/
#   CHECK_ONLY=1 scripts/ndr-check.sh ...  # only the correctness checks
#
# Run from the repo root after ./run.sh (or fetch.sh + build.sh). Starts and stops
# its own test manager. Needs sudo for strace.
set -euo pipefail
. ./config.sh
LABEL=$1; OUT=$2/$LABEL; mkdir -p "$OUT"
trap './scripts/stop-manager.sh' EXIT
./scripts/start-manager.sh >/dev/null
PID=$(systemctl --user show -P MainPID "$MGR_UNIT")
VL() { "$BUILD/varlinkctl" call --collect "$SOCKET" io.systemd.Unit.List "$1"; }

if [[ -z ${CHECK_ONLY:-} ]]; then
# 1. Timing, same method as bench.py: median of 31 paired differences / units.
python3 -I - "$SOCKET" "$INNER_FILTER_FILE" "$ROOT/scripts" > "$OUT/timing.json" <<'PY'
import json, statistics, sys
sys.path.insert(0, sys.argv[3])
from bench import Client
c = Client(sys.argv[1], sys.argv[2])
_, n, _ = c.list(["context.ID"])
def paired(base, test, rounds=31):
    d = []
    for r in range(rounds):
        if r % 2: t = test()[0]; b = base()[0]
        else: b = base()[0]; t = test()[0]
        d.append(t - b)
    return statistics.median(d) / n
ndr = paired(lambda: c.list(["context.ID"]), lambda: c.list(["context.ID", "runtime.NeedDaemonReload"]))
full = statistics.median(c.list()[0] for _ in range(11)) / 1e3
print(json.dumps({"units": n, "ndr_us_per_unit": round(ndr, 2), "full_list_ms": round(full, 1)}))
PY
cat "$OUT/timing.json"

# 2. Syscalls for one List() with the field, minus one without it.
for t in base ndr; do
        f='{"fields":["context.ID"]}'; [[ $t == ndr ]] && f='{"fields":["context.ID","runtime.NeedDaemonReload"]}'
        sudo strace -f -c -o "$OUT/strace-$t.txt" -p "$PID" & sp=$!
        sleep 0.7; VL "$f" >/dev/null; sleep 0.5
        sudo kill -INT "$sp"; wait "$sp" 2>/dev/null || true
done
python3 -I - "$OUT" <<'PY' | tee "$OUT/syscalls.txt"
import sys,os
def parse(fn):
    d={}
    for l in open(fn):
        p=l.split()
        if len(p)>=5 and p[0][0].isdigit() and p[-1]!="total":
            d[p[-1]]=int(p[3])
    return d
a=parse(os.path.join(sys.argv[1],"strace-base.txt")); b=parse(os.path.join(sys.argv[1],"strace-ndr.txt"))
diff={k:(b.get(k,0)-a.get(k,0))/1000 for k in set(a)|set(b)}
diff={k:round(v,1) for k,v in diff.items() if abs(v)>=0.1}
print("syscalls per unit:", round(sum(diff.values()),1), dict(sorted(diff.items(), key=lambda x:-x[1])))
PY
fi

# 3. Correctness: the answer must match the baseline build in every case.
q() { VL "{\"name\":\"$1\",\"fields\":[\"runtime.NeedDaemonReload\"]}" | jq -r '.[0].runtime.NeedDaemonReload'; }
ctl() { XDG_RUNTIME_DIR=$RT DBUS_SESSION_BUS_ADDRESS='' "$HOST_SYSTEMCTL" --user "$@"; }
U=ulbench-7.service; S=$RT/systemd
{
echo "T1 nothing changed: $(q $U)"
mkdir -p "$S/user/$U.d"; printf '[Service]\nEnvironment=X=1\n' > "$S/user/$U.d/x.conf"
echo "T2 drop-in in a new runtime search dir: $(q $U)"
rm -rf "$S/user"; echo "T2 removed again: $(q $U)"
mkdir -p "$S/transient/$U.d"; printf '[Service]\nEnvironment=X=1\n' > "$S/transient/$U.d/x.conf"
echo "T3 drop-in in the transient dir: $(q $U)"
rm -rf "$S/transient/$U.d"; echo "T3 removed again: $(q $U)"
mkdir -p "$S/user/$U.d"; printf '[Service]\nEnvironment=X=1\n' > "$S/user/$U.d/x.conf"
ctl show -p LoadState ulbench-not-there.service >/dev/null   # loading a new unit rebuilds the cache
echo "T4 drop-in, then cache rebuilt: $(q $U)"
rm -rf "$S/user"; echo "T4 removed again: $(q $U)"
ctl set-property --runtime ulbench-8.service CPUWeight=50
echo "T5 after set-property: $(q ulbench-8.service)"
f=$(find "$S" -path '*/ulbench-8.service.d/*.conf' 2>/dev/null | head -1 || true); echo "T5 drop-in written by set-property: ${f#$S/}"; touch -d '+1 min' "$f"
echo "T5 drop-in modified: $(q ulbench-8.service)"
} | tee "$OUT/correctness.txt"
