# shellcheck shell=bash disable=SC2034
# Settings for the benchmark. Every value can be overridden from the environment,
# e.g. `UNITS=2000 ROUNDS=11 ./run.sh`.

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)

# systemd tree to benchmark: the io.systemd.Unit.List() 'fields' series (PR #45017).
SYSTEMD_GIT=${SYSTEMD_GIT:-https://github.com/aleivag/systemd}
SYSTEMD_REF=${SYSTEMD_REF:-b39ce1049df2761a99e72623bd9fe7b9311109d3}

# meson build type: debugoptimized (-O2 -g) is close to what distributions ship.
# The first published numbers used BUILDTYPE=debug MESON_EXTRA_ARGS=-Dmode=developer.
BUILDTYPE=${BUILDTYPE:-debugoptimized}
MESON_EXTRA_ARGS=${MESON_EXTRA_ARGS:-}

# Total number of units the test manager lists (the manager's own units included).
UNITS=${UNITS:-1000}
# Paired measurements per field; the median of the differences is reported.
ROUNDS=${ROUNDS:-31}

# Patches applied on top of SYSTEMD_REF. patches/main/ holds the set for upstream main.
PATCHES=${PATCHES:-$ROOT/patches}

WORK=${WORK:-$ROOT/work}
SRC=$WORK/systemd
BUILD=$WORK/build
RESULTS=${RESULTS:-$ROOT/results/$(date +%Y%m%d-%H%M%S)}

# XDG_RUNTIME_DIR of the test manager. Kept short: AF_UNIX paths are limited to 108 bytes.
RT=${RT:-/tmp/ulbench-$(id -u)}
SOCKET=$RT/systemd/io.systemd.Manager
INNER_FILTER_FILE=$RT/inner-filter
# Unit name of the test manager, inside the invoking user's own manager.
MGR_UNIT=${MGR_UNIT:-ulbench-manager}

# Host tools that talk to the test manager over D-Bus.
HOST_SYSTEMD_RUN=${HOST_SYSTEMD_RUN:-/usr/bin/systemd-run}
HOST_SYSTEMCTL=${HOST_SYSTEMCTL:-/usr/bin/systemctl}
