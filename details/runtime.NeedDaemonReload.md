# `runtime.NeedDaemonReload`

[← all fields](../data/fields.md) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 260.2 |
| units with it | 1000 of 1000 |
| unit search path directories | 17 |
| syscalls per unit | ~770 |

## What it shows

A boolean that is `true` when the unit's files on disk changed since they were
loaded, so a `systemctl daemon-reload` is needed. It covers a newer unit file, a
changed drop-in, or a new or removed drop-in. It is the same flag `systemctl
status` uses to print "Warning: The unit file, source configuration file or
drop-ins of … changed on disk".

It is emitted for every unit. Here it was `false` for all 1000 units.

## Why it costs what it costs

`unit_need_daemon_reload()` (`src/core/unit.c`) does this for every unit:

1. Stats the fragment and source path and compares their mtimes with the ones
   recorded at load time.
2. Calls `unit_find_dropin_paths(u, use_unit_path_cache=false, …)` to list the
   drop-ins that exist *now*, and compares the list with the one from load
   time.
3. Stats every drop-in it already knew about.

Step 2 is the expensive one. `unit_file_find_dropin_paths()`
(`src/shared/dropin.c`):

- builds the possible drop-in directory names for the unit. For
  `ulbench-7.service` those are `ulbench-7.service.d`, `ulbench-.service.d`
  and `service.d`. Device units with long names get many more, one per `-`
  in the name.
- tries every one of them in every directory of the unit search path.
- resolves each attempt with `chase()`, which walks the path one component at
  a time with `openat` + `statx` + `close`, until it gets `ENOENT`. Nearly
  all of the directories don't exist.

It skips the manager's cache of existing paths on purpose: the point is to
notice drop-ins created since the last load, so it has to ask the filesystem
every time.

So the cost is roughly *search path directories × candidate names × path
depth*, for every unit, on every call. The number of units that need a reload
doesn't matter, and neither does the number of drop-ins.

## The search path

The test manager has the normal user unit search path, the same 17
directories every user manager gets: `~/.config`, `/etc`, `/run`,
`/usr/local`, `/usr`, plus control, transient, attached and generator
directories (`systemd-analyze --user unit-paths`). They are on the list
whether or not they exist. The system manager has 12.

Syscalls during one `List()` that asks only for this field, from `strace -c`
on the test manager:

| | per `List()` | per unit |
|---|---:|---:|
| `openat` | 291,990 | 292 |
| `statx` | 237,225 | 237 |
| `close` | 238,220 | 238 |
| total | 770,368 | 770 |

About 54,000 of the `openat` calls fail with `ENOENT`, one for each directory
that doesn't exist. The others are `O_PATH` opens of path components made by
`chase()`. Neither kind opens a file for reading, and the kernel doesn't run
the file-open security hooks for either. So programs that hook file opens
(see [`runtime.CGroup`](runtime.CGroup.md#programs-that-hook-file-opens))
barely affect this field, although it makes the most syscalls.

## Notes

- This is the most expensive field on a real manager: about 43 % of a full
  `List()`, for a value that is almost always `false`.
- `systemctl status` pays this for one unit. A `List()` pays it for every
  unit.
