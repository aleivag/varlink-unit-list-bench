#!/bin/bash
# Start the freshly built systemd as a throwaway user manager, running as a
# transient unit of the invoking user's own manager, then add sleeping
# transient services until it lists $UNITS units.
set -euo pipefail
# shellcheck source=../config.sh
. "$(dirname "$0")/../config.sh"

if [[ -e $RT ]]; then
        echo "$RT already exists; run scripts/stop-manager.sh first" >&2
        exit 1
fi
mkdir -m 0700 "$RT"

mkdir "$RT/units"
for u in default.target basic.target sockets.target timers.target paths.target \
         shutdown.target exit.target systemd-exit.service app.slice background.slice; do
        cp "$SRC/units/user/$u" "$RT/units/"
done

props=(
        # The user manager's environment points DBUS_SESSION_BUS_ADDRESS at the
        # real session bus. A user manager connecting there takes over the
        # org.freedesktop.systemd1 name from the real one, so point it at a
        # socket that does not exist.
        --setenv=DBUS_SESSION_BUS_ADDRESS="unix:path=$RT/bus"
        --setenv=XDG_RUNTIME_DIR="$RT"
        --setenv=SYSTEMD_BENCH_INNER_FILTER_FILE="$INNER_FILTER_FILE"
        -p Delegate=yes
        # In a user manager, file system sandboxing implies a user namespace,
        # with the invoking user mapped to itself.
        -p PrivateUsers=yes
        -p BindReadOnlyPaths="$RT/units:/usr/lib/systemd/user"
)
# The test manager keeps the normal user unit search path, but the host's unit
# and generator directories are empty in its mount namespace, so none of the
# host's user units are loaded.
for d in /etc/systemd/user "$HOME/.config/systemd/user" "$HOME/.local/share/systemd/user" \
         /usr/local/lib/systemd/user /usr/local/share/systemd/user /usr/share/systemd/user \
         /usr/{lib,local/lib}/systemd/user{,-environment}-generators /etc/systemd/user-environment-generators; do
        [[ -d $d ]] && props+=(-p TemporaryFileSystem="$d:ro")
done

# Started from the invoking environment, so that systemd-run reaches the real user manager.
"$HOST_SYSTEMD_RUN" --user --quiet --unit="$MGR_UNIT" "${props[@]}" \
        "$BUILD/systemd" --user --log-target=console

for _ in $(seq 100); do
        [[ -S $SOCKET && -S $RT/systemd/private ]] && break
        sleep 0.2
done
if [[ ! -S $SOCKET ]]; then
        echo "test manager did not come up, see: journalctl --user -u $MGR_UNIT" >&2
        exit 1
fi
sleep 2  # let the initial transaction settle

count() { "$BUILD/varlinkctl" call --collect "$SOCKET" io.systemd.Unit.List '{"fields":["context.ID"]}' | jq length; }

added=0
add() {
        local n
        for n in $(seq 1 "$1"); do
                added=$((added + 1))
                XDG_RUNTIME_DIR=$RT DBUS_SESSION_BUS_ADDRESS='' "$HOST_SYSTEMD_RUN" --user --quiet --unit="ulbench-$added" \
                        -p MemoryMax=1G -p Environment=FOO="$added" -p WorkingDirectory=/tmp \
                        sleep infinity &
                (( n % 40 == 0 )) && wait
        done
        wait
}

have=$(count)
if (( have >= UNITS )); then
        echo "test manager already has $have units, UNITS=$UNITS must be larger" >&2
        exit 1
fi
echo "test manager has $have units, adding services up to $UNITS"
# The first service also loads its slice, and other units may come and go
# meanwhile, so keep counting until there are exactly $UNITS.
add 1
for _ in $(seq 5); do
        have=$(count)
        (( have >= UNITS )) && break
        add $((UNITS - have))
        sleep 1
done

have=$(count)
echo "test manager lists $have units"
if (( have != UNITS )); then
        echo "expected $UNITS units" >&2
        exit 1
fi
