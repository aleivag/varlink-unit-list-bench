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

## Notes

- **The ID and the usage are very different costs.** The cgroup `ID`/`Path`
  cost about 1.5 µs/unit; the counters cost about 90. A client that only
  wants to know *where* a unit is would pay about 60× too much if it could
  only ask for the whole object, and more on machines where programs hook
  file opens.
- **Some of the work is the same for every unit.**
  - `physical_memory()` and `system_tasks_max()` describe the machine, not
    the unit. They are recomputed for every unit, by `MemoryAvailable`,
    `EffectiveMemoryMax/High` and `EffectiveTasksMax`.
  - `EffectiveTasksMax` calls `system_tasks_max()` twice per unit: once to
    resolve the unit's own `TasksMax=` (a percentage by default,
    `DefaultTasksMax=15%`) and once for the root slice.
  - The slices' `memory.current` is re-read for every unit below them.
- **`io.stat` is read four times per unit**, once per IO field, although one
  read has all four values.
- **The rows add up to more than the object** (121 vs 90 µs/unit). A counter
  measured alone also pays the fixed cost of a non-empty object, and probably
  some cache warm-up that the counters share when they are read together.
  Treat each row as an upper bound.
- **The costs depend on the kernel and the machine.** These are file reads,
  so they depend on the kernel, the cgroup tree and whatever runs on file
  open, more than on systemd's build. Single counters also moved by up to
  about 30 % between runs in the same VM.
