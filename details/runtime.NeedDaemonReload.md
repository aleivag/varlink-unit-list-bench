# `runtime.NeedDaemonReload`

[← all fields](../data/fields.md) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 260.2 at the baseline, 33.5 on upstream main |
| units with it | 1000 of 1000 |
| unit search path directories | 17 |
| syscalls per unit | ~770 at the baseline |

ndr-1 below was merged as [systemd#45554](https://github.com/systemd/systemd/pull/45554)
and ships in systemd v264. The rest of this page describes the baseline.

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

About 18% of the `openat` calls fail with `ENOENT`, one for each directory
that doesn't exist. The others are `O_PATH` opens of path components made by
`chase()`.

## Making it cheaper

I believe it is not hard to make it cheaper. There are three things that we
can do. They are patches in [`patches/proposals/`](../patches/proposals) that
keep the answers the same and remove most of the cost. I applied each one on
top of the previous one. Measured in the same VM session (1000 units, 31
rounds):

| build | µs/unit | syscalls per unit | full `List()` |
|---|---:|---:|---:|
| baseline | 259.9 | 766 (`openat` 291, `statx` 237, `close` 237) | 554 ms |
| + ndr-1 | 33.8 | 55 (`faccessat` 54) | 313 ms |
| + ndr-1, ndr-2 | 29.1 | 31 (`faccessat` 19, `newfstatat` 12) | 309 ms |
| + ndr-1, ndr-2, ndr-3 | 23.1 | 20 (`faccessat` 19, `newfstatat` 1) | 295 ms |

### ndr-1: one `access()` before `chase()`

[`ndr-1-access-before-chase.patch`](../patches/proposals/ndr-1-access-before-chase.patch),
7 lines in `unit_file_add_dir()` (`src/shared/dropin.c`).

Merged as [systemd#45554](https://github.com/systemd/systemd/pull/45554), in a
form reworked during review: the check moved to `unit_file_add_dir_if_exists()`
and runs only when there is no path cache to consult, and it uses
`chase_and_access()`, which is the same single `faccessat()` without a root and
also makes `systemctl --root` faster. The run on upstream main
([`data/main/`](../data/main)) measures this field at 33.5 µs/unit.

The candidate paths are plain absolute paths (`original_root` is `NULL`), so
`chase()` gains nothing over the kernel's own path walk when the directory
doesn't exist. One `access(path, F_OK)` answers that in one syscall. If it
fails with `ENOENT`, the candidate is skipped. Anything else, including other
errors and directories that do exist, goes through `chase()` as before, so
the result is the same.

That replaces about 54 walks of 4–5 components each with 54 syscalls. It is
about 87 % of the possible gain on its own. Every other user of the drop-in
search gets faster too.

### ndr-2: use the path cache while the search path is unchanged

[`ndr-2-path-cache-when-unchanged.patch`](../patches/proposals/ndr-2-path-cache-when-unchanged.patch).

The manager already keeps a cache of the paths in its lookup directories
(`unit_path_cache`). This field bypasses it on purpose, because the cache can
be stale. But the manager can tell when it might be stale:

- Every drop-in directory is a direct child of a lookup directory, so
  creating or removing one changes that lookup directory's modification time.
- `lookup_paths_timestamp_hash_same()` already hashes those modification
  times. The manager uses it to decide when to rebuild the cache, and computes
  the hash before it reads the directories, so a change during a rebuild
  makes the cache count as stale.

So while the hash is unchanged, looking the candidates up in the cache gives
the same answer as asking the file system. When it has changed, the patch
falls back to the old path.

One subtlety: the hash skips the directories systemd manages itself (the
three generator directories, `transient` and both `.control` directories, see
`lookup_paths_mtime_exclude()`). The cache can be stale for those, so the
patch still probes candidates there on disk (with ndr-1's `access()`). Of the
17 directories, 11 come from the cache and 6 are probed.

### ndr-3: check once per call

[`ndr-3-check-once-per-call.patch`](../patches/proposals/ndr-3-check-once-per-call.patch).

ndr-2 computes the hash for every unit: 11 `stat()` calls. `List()` checks it
once before walking the units instead, and every unit in that call reuses the
answer. A change that happens during the call may be noticed only by the next
call, as with any snapshot.

### Checks

`scripts/ndr-check.sh` asks for `NeedDaemonReload` of one unit in five
situations. All four builds gave the same answers:

| situation | answer |
|---|---|
| nothing changed | `false` |
| a drop-in appears in a search directory that didn't exist at load time | `true` (and `false` again after removing it) |
| a drop-in appears in `transient`, which the hash doesn't cover | `true` (and `false` again) |
| a drop-in appears, then loading another unit rebuilds the cache | `true` (and `false` again) |
| a drop-in written by `set-property` is modified | `true` |

### What's left, and further options

After ndr-3, a unit costs 19 `access()` calls for the six systemd-owned
directories, one `stat()` of its unit file and some in-memory work: 23
µs/unit.

- **Trust the cache for the generator directories.** Generators only run on
  `daemon-reload`, so those directories don't change in between unless
  someone edits them by hand. That would save about 9 more probes per unit,
  but it would change behavior for hand edits. Not measured.
- **Answer once per manager.** `daemon-reload` is global, and many clients
  only need to know whether anything needs it.
- **Leave it out.** With the `fields` parameter of #45017, clients that don't
  ask for this field don't pay for it at all.

## Notes

- Neither kind opens a file for reading, and the kernel doesn't run
  the file-open security hooks for either. So programs that hook file opens
  (see [`runtime.CGroup`](runtime.CGroup.md#programs-that-hook-file-opens))
  barely affect this field, although it makes the most syscalls.
- This is the most expensive field on a real manager: about 43 % of a full
  `List()`, for a value that is almost always `false`.
- `systemctl status` pays this for one unit. A `List()` pays it for every
  unit.
