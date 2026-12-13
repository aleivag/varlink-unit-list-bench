#!/bin/bash
# Stop the test manager (which takes its units down with it) and remove its runtime directory.
set -uo pipefail
# shellcheck source=../config.sh
. "$(dirname "$0")/../config.sh"

"$HOST_SYSTEMCTL" --user stop "$MGR_UNIT" 2>/dev/null
"$HOST_SYSTEMCTL" --user reset-failed "$MGR_UNIT" 2>/dev/null
if [[ -e $RT ]]; then
        chmod -R u+rwx "$RT"
        rm -rf "$RT"
fi
true
