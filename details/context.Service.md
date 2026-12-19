# `context.Service`

[← all fields](../data/fields.md#inside-contextservice) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 14.2 |
| units with it | 887 of 1000 |
| fields in the object | 44 |
| syscalls per unit | 0 |

## What it shows

The `[Service]` settings of a service:

- type, exit type, restart policy and timing
- start/stop timeouts and their failure modes
- notify access, OOM policy, reload signal
- file descriptor store settings, bus name
- the command lines (`ExecStart`, `ExecStop`, ...), each with its path,
  arguments and flags

Only service units have it.

## Why it costs what it costs

It's pure in-memory JSON building with no syscalls.

| field | µs/unit | why |
|---|---:|---|
| `ExecStart` | 3.6 | an array of command objects: `path`, `arguments`, flags |
| 16 enums, booleans and timeouts (`Type`, `ExitType`, `Restart`, `RestartMode`, `TimeoutStartUSec`, `TimeoutStopUSec`, `*FailureMode`, `NotifyAccess`, `OOMPolicy`, `ReloadSignal`, `RemainAfterExit`, `GuessMainPID`, `RootDirectoryStartOnly`, `FileDescriptorStorePreserve`, `RestartUSec`) | 0.4–0.7 each | always emitted, even at their default |

The other `Exec*` command lists, exit status sets, `BusName`, `OpenFile`,
etc. are omitted when unset, so they cost nothing here. The remaining
1–2 µs/unit is the object itself.

## Notes

- **Real services cost more.** These test services only have `ExecStart=`.
  Services with `ExecStartPre=`, `ExecStop=`, `ExecReload=` and long command
  lines would add about as much as `ExecStart` per list.
