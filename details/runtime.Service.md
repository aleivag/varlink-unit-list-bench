# `runtime.Service`

[← all fields](../data/fields.md#inside-runtimeservice) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 18.4 |
| units with it | 793 of 1000 |
| fields in the object | 25 |
| syscalls per unit | 1 |

## What it shows

The live state of a service:

- **Processes:** the main and control process (`MainPID`, `ControlPID`).
- **Status:** the `sd_notify()` status text and errno.
- **Results:** the results of the last start, reload, clean and live-mount.
- **Restart timing:** when the next restart happens.
- **Command status:** the status of the main process (`ExecMain`) and of each
  command it ran (`ExecStartStatus`, `ExecStopStatus`, ...). Each holds the
  PID, start/exit/handoff timestamps, exit code and status.

Only service units have it.

## Why it costs what it costs

It's mostly in-memory JSON building.

| field | µs/unit | why |
|---|---:|---|
| `ExecStartStatus` | 3.4 | an array with one status object per `ExecStart=` command: PID, up to three timestamps (each realtime + monotonic), code, status |
| `ExecMain` | 3.4 | the same object for the main process |
| `MainPID` | 2.0 | a PID object: `pid`, `pidfdId`, `bootId`; the pidfd ID costs a `name_to_handle_at()` per unit on every call |
| `Result`, `ReloadResult`, `CleanResult`, `LiveMountResult`, `StatusErrno`, `TimeoutAbortUSec`, `RestartUSecNext` | 0.4–0.5 each | always-emitted scalars |

Everything else is omitted when unset.

## Notes

- **`ExecMain` and `ExecStartStatus` largely duplicate each other.** For a
  service with a single `ExecStart=`, both carry the status of the same
  process.
- **The other `Exec*Status` fields cost nothing here only because the test
  services have no `ExecStartPre=`, `ExecStop=`, etc.** A field is omitted
  when the unit has no such command. On units that do have them, each costs
  about as much as `ExecStartStatus`.
