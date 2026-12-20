# `runtime.CGroup`

[← all fields](../data/fields.md#inside-runtimecgroup) · [README](../README.md)

| | |
|---|---:|
| µs/unit | 89.6 |
| units with it | 890 of 1000 |
| syscalls per unit | ~130 (23 files opened) |

## What it shows

The live state of the unit's cgroup:

- **Identity:** the cgroup `ID` and `Path`.
- **Current resource usage:** memory, swap and zswap (current and peak), CPU
  time, number of tasks, IO bytes and operations, IP traffic.
- **Effective limits:** `MemoryAvailable`, `EffectiveMemoryMax/High`,
  `EffectiveTasksMax`, `EffectiveCPUs`, `EffectiveMemoryNodes`.
- **OOM kill counters.**

It is present on units with a realized cgroup. Here those are the 887 running
services plus a few slices.

## Why it costs what it costs

Almost all of it is the counters, and every counter has the same price:
**opening and reading a file**. Each one is read from cgroupfs or `/proc` on
every call, for every unit, with no caching (`src/core/cgroup.c`). `ID`,
`Path` and the OOM counters come from memory and are nearly free.

| field | µs/unit | what it opens per unit | files | syscalls |
|---|---:|---|---:|---:|
| `MemoryAvailable` | 18.8 | `memory.current` of the unit and of every slice above it (3 here), `/proc/1/cgroup`, and the root `memory.max`, which doesn't exist (via `physical_memory()`) | 4 (+1 failed) | 26 |
| `EffectiveTasksMax` | 16.3 | `/proc/sys/kernel/threads-max`, `/proc/sys/kernel/pid_max`, `/proc/1/cgroup` and the root `pids.max`, which doesn't exist (via `system_tasks_max()`), twice | 6 (+2 failed) | 30 |
| `MemorySwapPeak`, `MemoryZSwapCurrent`, `MemorySwapCurrent`, `MemoryPeak`, `MemoryCurrent` | 6.9–7.6 each | `memory.swap.peak`, `memory.zswap.current`, `memory.swap.current`, `memory.peak`, `memory.current` | 1 each | 6 each |
| `CPUUsageNSec` | 6.9 | `cpu.stat` (`usage_usec`) | 1 | 6 |
| `IOReadOperations`, `IOReadBytes`, `IOWriteBytes`, `IOWriteOperations` | 5.3–6.3 each | `io.stat`, parsed in full, once per field | 1 each | 4 each |
| `TasksCurrent` | 6.1 | `pids.current` | 1 | 6 |
| `EffectiveMemoryHigh`, `EffectiveMemoryMax` | 5.5 each | `/proc/1/cgroup` and the missing root `memory.max` (via `physical_memory()`); the unit and slice limits come from memory | 1 (+1 failed) each | 8 each |
| `Path` | 1.0 | nothing, memory | 0 | 0 |
| `ManagedOOMKills`, `OOMKills`, `ID` | 0.4–0.6 each | nothing, memory | 0 | 0 |
| `IP*` | 0 | BPF maps, only with `IPAccounting=yes` (not set here) | 0 | 0 |
| `EffectiveCPUs`, `EffectiveMemoryNodes` | 0 | `cpuset.*.effective`, only when the cpuset controller is enabled (not here) | 0 | 0 |

The file and syscall counts come from `strace` on the test manager, for a
`List()` with `runtime.CGroup` reduced to that one field, against the same
`List()` with it reduced to `{}`.

### The price of a file read

A counter costs 5–8 µs/unit for each file it opens. Building and emitting
the value is under 1 µs (compare the in-memory fields above, or any field of
[`context.CGroup`](context.CGroup.md)). The rest is the file:

- **The syscalls.** Most counters go through `read_one_line_file()`, which
  uses stdio: `openat`, `fstat`, an `ioctl` (the stdio tty check, which fails),
  two `read`s and `close`. That's 6 syscalls for one number. `io.stat` is read
  with 4.
- **The path walk.** Each `openat` resolves the full path from the root, for
  example
  `/sys/fs/cgroup/user.slice/user-$UID.slice/user@$UID.service/app.slice/ulbench-manager.service/app.slice/ulbench-7.service/memory.current`.
  That's 11 components, each looked up and permission-checked again on every
  open.
- **The profile agrees.** In a `perf` profile of the manager while it
  serves `List()` with only `runtime.CGroup`, 57 % of its time is inside
  syscalls and 29 % is in `openat` alone, mostly path lookup and permission
  checks. JSON building is a small part.

### Programs that hook file opens

Since the price is the file open, anything that runs on every open adds to
every counter. Security software often attaches programs to file opens, for
example BPF programs that check or restrict which files a process may open.
Those programs run once for every file in the table above: 23 times per unit,
on every `List()`. They usually match the file's full path, so the long
cgroupfs paths make them more expensive.

The same benchmark on another machine with such programs gave:

| | this run | machine with file-open programs | ratio |
|---|---:|---:|---:|
| open + read + close of one cgroupfs file | ~2 µs | ~12 µs | ~6× |
| `runtime.CGroup` | 90 µs/unit | 260 µs/unit | 2.9× |
| `runtime.NeedDaemonReload` | 260 µs/unit | 363 µs/unit | 1.4× |
| median over all fields | | | 1.55× |
| manager's time in those programs, `List()` with only `runtime.CGroup` | 0 | ~48 % | |

The median shows the difference in CPU speed between the two machines.
`runtime.CGroup` is almost twice as far off as that.

`runtime.NeedDaemonReload` makes even more syscalls, but most of its probes
fail with `ENOENT` before anything is opened, so those programs barely affect
it.

## Making it cheaper

Of the 23 files opened per unit, 14 are repeated reads or describe the whole
machine. Four prototype patches in [`patches/proposals/`](../patches/proposals)
remove them without changing the values. Each applies on top of the previous
one. Measured in the same VM session (1000 units, 31 rounds):

| build | µs/unit | files opened per unit | syscalls per unit |
|---|---:|---:|---:|
| baseline | 90.1 | 23 (+5 failed) | 130 |
| + cg-1 | 60.0 | 14 | 76 |
| + cg-1, cg-2 | 51.4 | 11 | 64 |
| + cg-1 … cg-3 | 46.0 | 9 | 52 |
| + cg-1 … cg-4 | 41.9 | 9 | 38 |

The fields that change the most:

| field | baseline | + cg-1 | + cg-1 … cg-3 | + cg-1 … cg-4 |
|---|---:|---:|---:|---:|
| `MemoryAvailable` | 18.3 | 13.4 | 6.6 | 4.6 |
| `EffectiveTasksMax` | 15.4 | 0.7 | 0.8 | 0.7 |
| `EffectiveMemoryMax` | 5.5 | 0.8 | 0.7 | 0.5 |
| `EffectiveMemoryHigh` | 5.5 | 0.7 | 0.7 | 0.6 |

The per-field numbers of every build are in
[`data/proposals.json`](../data/proposals.json), and
[`data/fields.md`](../data/fields.md#inside-runtimecgroup) has them as a
**potential decrease** column.

### cg-1: machine-wide values once per call

[`cg-1-machine-values-once-per-call.patch`](../patches/proposals/cg-1-machine-values-once-per-call.patch).

`physical_memory()` and `system_tasks_max()` read `/proc/sys/kernel/threads-max`,
`pid_max`, `/proc/1/cgroup` and the root `memory.max`/`pids.max`. They describe
the machine, so their value is the same for every unit, but `MemoryAvailable`,
`EffectiveMemoryMax/High` and `EffectiveTasksMax` recomputed them per unit
(`system_tasks_max()` twice).

The patch gives the manager a *batch*: `List()` starts one before walking the
units and ends it afterwards. During a batch, the first unit computes the two
values and the others reuse them. Outside a batch, for example over D-Bus,
nothing changes. A new call starts a new batch, so a `sysctl` change shows up
in the next call.

That removes 9 opens and 5 failed opens per unit.

### cg-2: `io.stat` once per unit

[`cg-2-io-stat-once-per-unit.patch`](../patches/proposals/cg-2-io-stat-once-per-unit.patch).

`unit_get_io_accounting()` already refreshes all four counters
(`io_accounting_last`) from one read of `io.stat`, but returns only the one
asked for, and the JSON builder called it four times. With the patch, the
first IO field reads `io.stat` and the other three take their values from
that read. A single IO field asked for alone costs the same as before, so
the gain only shows when all four are emitted: 3 opens less per unit.

### cg-3: `MemoryAvailable` reads only what it uses

[`cg-3-memory-available-reads.patch`](../patches/proposals/cg-3-memory-available-reads.patch).

`unit_get_memory_available()` walks from the unit up to `-.slice` and read
`memory.current` at every level, but only uses it at levels with a memory
limit. Here `app.slice` has none, so its read was wasted. With the patch, it
reads `memory.current` only where there is a limit. For slices, which every
unit below them shares, it reads it once per call. 2 opens less per unit
here, more in deeper slice trees.

### cg-4: no stdio for attribute reads

[`cg-4-cg-get-attribute-without-stdio.patch`](../patches/proposals/cg-4-cg-get-attribute-without-stdio.patch).

`cg_get_attribute()` used `read_one_line_file()`, which goes through stdio:
`openat`, `fstat`, a tty `ioctl` that fails, two `read`s and `close`. The patch
uses `read_virtual_file()` instead: `openat`, `fstat`, one `read`, `close`. It
saves about 0.5 µs per file, which is within the noise of a single field but
shows on the whole object (46.0 → 41.9 µs/unit). Every caller of
`cg_get_attribute()` benefits.

### Checks

`scripts/cg-check.sh` dumps `runtime.CGroup` for all 1000 units, and
`scripts/cg-compare.py` compares two dumps unit by unit. Every build matched
the baseline:

- **exactly** for `Path`, the effective limits, the `IO*` counters,
  `TasksCurrent`, the OOM counters, and which fields are present;
- **by median** for the memory and CPU values, which move a little between
  two test managers. All medians were within a few percent, most of them
  identical.

It also checks that per-call values don't go stale. With
`kernel.threads-max=20000`, `EffectiveTasksMax` changed from 19126 to 3000 in
the very next call, and back after restoring it, on every build.

### What's left

Nine files per unit, one per live value: five memory counters, `cpu.stat`,
`io.stat`, `pids.current`, and the unit's own `memory.current` for
`MemoryAvailable`. cgroupfs has no way to read several of them at once.

- **`MemoryAvailable` could share `memory.current` with `MemoryCurrent`**
  when both are emitted. That's one file less. Not measured.
- **`cpu.stat` is read with `read_full_file()`** (`cg_get_keyed_attribute()`):
  `openat`, two `fstat`s, two `read`s and `close`. cg-4 doesn't change it;
  a single `read()` would save two syscalls there too.
- **Ask for less.** Clients that only want the cgroup `ID` and `Path` would
  pay about 1.4 µs/unit instead of 42–90, if the API let them ask for those
  alone.

## Notes

- **The ID and the usage are very different costs.** The cgroup `ID`/`Path`
  cost about 1.5 µs/unit; the counters cost about 90. A client that only
  wants to know *where* a unit is would pay about 60× too much if it could
  only ask for the whole object, and more on machines where programs hook
  file opens.
- **Some of the work is the same for every unit.**
  - `physical_memory()` and `system_tasks_max()` describe the machine, not
    the unit. They are recomputed for every unit, by `MemoryAvailable`,
    `EffectiveMemoryMax/High` and `EffectiveTasksMax`
    ([cg-1](#cg-1-machine-wide-values-once-per-call) fixes this).
  - `EffectiveTasksMax` calls `system_tasks_max()` twice per unit: once to
    resolve the unit's own `TasksMax=` (a percentage by default,
    `DefaultTasksMax=15%`) and once for the root slice.
  - The slices' `memory.current` is re-read for every unit below them
    ([cg-3](#cg-3-memoryavailable-reads-only-what-it-uses) fixes this).
- **`io.stat` is read four times per unit**, once per IO field, although one
  read has all four values ([cg-2](#cg-2-iostat-once-per-unit) fixes this).
- **The rows add up to more than the object** (121 vs 90 µs/unit). A counter
  measured alone also pays the fixed cost of a non-empty object, and probably
  some cache warm-up that the counters share when they are read together.
  Treat each row as an upper bound.
- **The costs depend on the kernel and the machine.** These are file reads,
  so they depend on the kernel, the cgroup tree and whatever runs on file
  open, more than on systemd's build. Single counters also moved by up to
  about 30 % between runs in the same VM.
