# `context.Kill`

[← all fields](../data/fields.md#inside-contextkill) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 3.3 |
| units with it | 917 of 1000 |
| fields in the object | 7 |
| syscalls per unit | 0 |

## What it shows

The `KillContext`: how the unit's processes are stopped. That covers
`KillMode`, the kill, restart-kill, final-kill and watchdog signals, and
whether `SIGHUP` and `SIGKILL` are sent.

Units that run processes have one: services, mounts, swaps, sockets and
scopes.

## Why it costs what it costs

All 7 fields are always emitted, and each is an enum, a signal name or a
boolean built in memory, at 0.3–0.4 µs each. With the object itself, that's
under 4 µs/unit.

It's listed here because it's one of the seven nested objects, not because
it's expensive.
