# io.systemd.Unit.List(): every field, µs per unit

Median over 31 back-to-back pairs of (request with the field − the same request without it), divided by the number of units: 1 µs/unit = 1 ms on a List() of 1000 units. Values within a few tenths of a µs of zero are noise. See the [README](../README.md#methodology) for the method.

| units | full List() | `context.ID` only |
|---:|---:|---:|
| 1000 | 606.7 ms | 5.6 ms |

- [Top-level fields](#top-level-fields)
- [Inside runtime.Service](#inside-runtimeservice)
- [Inside context.Service](#inside-contextservice)
- [Inside runtime.CGroup](#inside-runtimecgroup)
- [Inside context.CGroup](#inside-contextcgroup)
- [Inside context.Kill](#inside-contextkill)
- [Inside context.Exec](#inside-contextexec)

The **with proposals** column shows what a field would cost in this run with the prototype patches in [patches/proposals/](../patches/proposals): its µs/unit here, scaled by the after/baseline ratio measured for those patches in one session (see [proposals.json](proposals.json) and the [README](../README.md#proposed-improvements)). The decrease in parentheses is relative to the field itself.

## Top-level fields

`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`. Linked fields have a page in [details/](../details) that explains what they show and where the time goes.

| field | µs/unit | with proposals: µs/unit (decrease) |
|---|---:|---|
| [`runtime.NeedDaemonReload`](../details/runtime.NeedDaemonReload.md) | 260.2 | 23.1 (−91 %, ndr-1–3) |
| [`context.Exec`](../details/context.Exec.md) | 99.8 | 79.0 (−21 %, ex-1–3) |
| [`runtime.CGroup`](../details/runtime.CGroup.md) | 89.6 | 41.7 (−53 %, cg-1–4) |
| [`context.CGroup`](../details/context.CGroup.md) | 19.8 |  |
| [`context.Service`](../details/context.Service.md) | 14.2 |  |
| [`runtime.Service`](../details/runtime.Service.md) | 13.0 |  |
| [`context.Kill`](../details/context.Kill.md) | 3.3 |  |
| `context.After` | 2.6 |  |
| `context.Before` | 2.4 |  |
| `runtime.StateChangeTimestamp` | 2.4 |  |
| `runtime.ConditionTimestamp` | 2.3 |  |
| `runtime.ActiveEnterTimestamp` | 2.3 |  |
| `runtime.InactiveExitTimestamp` | 2.3 |  |
| `runtime.AssertTimestamp` | 2.1 |  |
| `runtime.CanLiveMount` | 2.0 |  |
| `runtime.InvocationID` | 1.8 |  |
| `context.StartLimit` | 1.7 |  |
| `runtime.ConditionResult` | 1.6 |  |
| `runtime.AssertResult` | 1.6 |  |
| `runtime.FreezerState` | 1.6 |  |
| `runtime.UnitFileState` | 1.5 |  |
| `runtime.SubState` | 1.5 |  |
| `runtime.LoadState` | 1.5 |  |
| `runtime.ActiveState` | 1.5 |  |
| `runtime.CanIsolate` | 1.4 |  |
| `context.Conflicts` | 1.4 |  |
| `runtime.CanFreeze` | 1.4 |  |
| `context.FragmentPath` | 1.4 |  |
| `runtime.CanReload` | 1.4 |  |
| `runtime.CanStart` | 1.4 |  |
| `runtime.CanStop` | 1.4 |  |
| `context.Requires` | 1.4 |  |
| `context.Description` | 1.3 |  |
| `context.DefaultDependencies` | 1.3 |  |
| `context.DebugInvocation` | 1.2 |  |
| `context.CollectMode` | 1.2 |  |
| `context.AllowIsolate` | 1.1 |  |
| `context.Type` | 1.1 |  |
| `context.RequiresMountsFor` | 1.0 |  |
| `context.SurviveFinalKillSignal` | 1.0 |  |
| `context.Transient` | 1.0 |  |
| `context.StopWhenUnneeded` | 1.0 |  |
| `context.RefuseManualStop` | 0.9 |  |
| `context.OnSuccessJobMode` | 0.9 |  |
| `context.OnFailureJobMode` | 0.9 |  |
| `context.RefuseManualStart` | 0.9 |  |
| `context.Perpetual` | 0.9 |  |
| `context.RequiredBy` | 0.8 |  |
| `context.IgnoreOnIsolate` | 0.8 |  |
| `runtime.Following` | 0.7 |  |
| `runtime.Mount` | 0.6 |  |
| `runtime.Swap` | 0.6 |  |
| `runtime.ActivationDetails` | 0.6 |  |
| `runtime.Scope` | 0.6 |  |
| `runtime.Path` | 0.5 |  |
| `runtime.ActiveExitTimestamp` | 0.5 |  |
| `runtime.JobId` | 0.5 |  |
| `runtime.CanClean` | 0.5 |  |
| `runtime.Automount` | 0.5 |  |
| `runtime.Markers` | 0.5 |  |
| `runtime.InactiveEnterTimestamp` | 0.5 |  |
| `runtime.Timer` | 0.5 |  |
| `runtime.Socket` | 0.5 |  |
| `context.ConflictedBy` | 0.5 |  |
| `context.OnFailureOf` | 0.4 |  |
| `context.WantedBy` | 0.3 |  |
| `context.JoinsNamespaceOf` | 0.3 |  |
| `context.OnFailure` | 0.3 |  |
| `context.Mount` | 0.3 |  |
| `context.PropagatesStopTo` | 0.3 |  |
| `context.StopPropagatedFrom` | 0.3 |  |
| `context.ReloadPropagatedFrom` | 0.3 |  |
| `context.OnSuccess` | 0.3 |  |
| `context.UpheldBy` | 0.2 |  |
| `context.ConsistsOf` | 0.2 |  |
| `context.BindsTo` | 0.2 |  |
| `context.PropagatesReloadTo` | 0.2 |  |
| `context.OnSuccessOf` | 0.2 |  |
| `context.Requisite` | 0.2 |  |
| `context.Upholds` | 0.2 |  |
| `context.TriggeredBy` | 0.2 |  |
| `context.RequisiteOf` | 0.2 |  |
| `context.BoundBy` | 0.2 |  |
| `context.PartOf` | 0.2 |  |
| `context.WantsMountsFor` | 0.2 |  |
| `context.Wants` | 0.2 |  |
| `context.JobRunningTimeoutUSec` | 0.2 |  |
| `context.Triggers` | 0.2 |  |
| `context.AccessSELinuxContext` | 0.2 |  |
| `context.JobTimeoutUSec` | 0.2 |  |
| `context.SuccessActionExitStatus` | 0.2 |  |
| `context.Swap` | 0.2 |  |
| `context.Path` | 0.2 |  |
| `context.RebootArgument` | 0.2 |  |
| `context.Documentation` | 0.2 |  |
| `context.SourcePath` | 0.1 |  |
| `context.Conditions` | 0.1 |  |
| `context.StartLimitAction` | 0.1 |  |
| `context.Names` | 0.1 |  |
| `context.Automount` | 0.1 |  |
| `context.Timer` | 0.1 |  |
| `context.FailureActionExitStatus` | 0.1 |  |
| `context.Socket` | 0.1 |  |
| `context.JobTimeoutAction` | 0.1 |  |
| `context.DropInPaths` | 0.1 |  |
| `context.Tags` | 0.1 |  |
| `context.UnitFilePreset` | 0.1 |  |
| `context.SuccessAction` | 0.1 |  |
| `context.Asserts` | 0.1 |  |
| `context.JobTimeoutRebootArgument` | 0.1 |  |
| `context.Scope` | 0.1 |  |
| `context.FailureAction` | 0.1 |  |
| `context.ID` | 0.0 |  |
| **sum** | **578.2** | **272.4 (−53 %)** |

### How much does the total decrease after all the proposals?

| | now | with all proposals | decrease |
|---|---:|---:|---:|
| `runtime.NeedDaemonReload` | 260.2 µs/unit | 23.1 µs/unit | 237.1 µs/unit, 41 % of the sum |
| `context.Exec` | 99.8 µs/unit | 79.0 µs/unit | 20.8 µs/unit, 4 % of the sum |
| `runtime.CGroup` | 89.6 µs/unit | 41.7 µs/unit | 48.0 µs/unit, 8 % of the sum |
| **sum of the top-level fields** | **578.2 µs/unit** | **272.4 µs/unit** | **−53 %** |
| **full List() of 1000 units** | **607 ms** | **≈ 301 ms** | **−50 %** |

The full List() estimate subtracts the per-unit savings times the number of units from the measured full List(). The proposals for different fields apply independently of each other.

## Inside runtime.Service

What it shows and why it costs what it costs: [details/runtime.Service.md](../details/runtime.Service.md).

`runtime.Service` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit |
|---|---:|
| `ExecStartStatus` | 2.5 |
| `ExecMain` | 2.5 |
| `MainPID` | 1.5 |
| `Result` | 0.3 |
| `StatusErrno` | 0.3 |
| `ReloadResult` | 0.3 |
| `TimeoutAbortUSec` | 0.3 |
| `CleanResult` | 0.2 |
| `LiveMountResult` | 0.2 |
| `RestartUSecNext` | 0.2 |
| `ControlPID` | 0.0 |
| `ExecConditionStatus` | 0.0 |
| `ExecStartPostStatus` | 0.0 |
| `StatusVarlinkError` | 0.0 |
| `ExecStartPreStatus` | 0.0 |
| `NRestarts` | 0.0 |
| `ExecReloadPostStatus` | 0.0 |
| `ExecStopStatus` | 0.0 |
| `NFileDescriptorStore` | 0.0 |
| `ExecStopPostStatus` | 0.0 |
| `UID` | 0.0 |
| `ExecReloadStatus` | 0.0 |
| `GID` | -0.0 |
| `StatusBusError` | -0.0 |
| `StatusText` | -0.0 |
| **sum** | **8.5** |

## Inside context.Service

What it shows and why it costs what it costs: [details/context.Service.md](../details/context.Service.md).

`context.Service` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit |
|---|---:|
| `ExecStart` | 3.6 |
| `TimeoutStartFailureMode` | 0.7 |
| `FileDescriptorStorePreserve` | 0.7 |
| `NotifyAccess` | 0.6 |
| `ReloadSignal` | 0.6 |
| `OOMPolicy` | 0.6 |
| `TimeoutStartUSec` | 0.6 |
| `TimeoutStopFailureMode` | 0.6 |
| `RestartMode` | 0.6 |
| `TimeoutStopUSec` | 0.6 |
| `RootDirectoryStartOnly` | 0.6 |
| `RestartUSec` | 0.6 |
| `RemainAfterExit` | 0.5 |
| `ExitType` | 0.5 |
| `Type` | 0.5 |
| `GuessMainPID` | 0.5 |
| `Restart` | 0.5 |
| `ExecStartPost` | 0.1 |
| `ExecStartPre` | 0.1 |
| `WatchdogUSec` | 0.1 |
| `RestartPreventExitStatus` | 0.0 |
| `ExecStop` | 0.0 |
| `RestartSteps` | 0.0 |
| `ExtraFileDescriptorNames` | 0.0 |
| `ExecCondition` | 0.0 |
| `SuccessExitStatus` | 0.0 |
| `StandardOutputFileDescriptor` | 0.0 |
| `StandardInputFileDescriptor` | 0.0 |
| `RestartMaxDelayUSec` | 0.0 |
| `OpenFile` | 0.0 |
| `FileDescriptorStoreMax` | 0.0 |
| `StandardErrorFileDescriptor` | -0.0 |
| `RuntimeMaxUSec` | -0.0 |
| `RestartRandomizedDelayUSec` | -0.0 |
| `ExecStopPost` | -0.0 |
| `RestartForceExitStatus` | -0.0 |
| `USBFunctionDescriptors` | -0.0 |
| `ExecReloadPost` | -0.0 |
| `PIDFile` | -0.0 |
| `BusName` | -0.0 |
| `ExecReload` | -0.0 |
| `RefreshOnReload` | -0.0 |
| `USBFunctionStrings` | -0.0 |
| `RuntimeRandomizedExtraUSec` | -0.0 |
| **sum** | **12.8** |

## Inside runtime.CGroup

What it shows and why it costs what it costs: [details/runtime.CGroup.md](../details/runtime.CGroup.md).

`runtime.CGroup` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit | with proposals: µs/unit (decrease) |
|---|---:|---|
| `MemoryAvailable` | 18.8 | 4.7 (−75 %, cg-1, cg-3, cg-4) |
| `EffectiveTasksMax` | 16.3 | 0.7 (−95 %, cg-1) |
| `MemorySwapPeak` | 7.6 | ≈ −0.5 µs, within noise (cg-4) |
| `MemoryZSwapCurrent` | 7.2 | ≈ −0.5 µs, within noise (cg-4) |
| `MemorySwapCurrent` | 7.1 | ≈ −0.5 µs, within noise (cg-4) |
| `MemoryPeak` | 7.0 | ≈ −0.5 µs, within noise (cg-4) |
| `MemoryCurrent` | 6.9 | ≈ −0.5 µs, within noise (cg-4) |
| `CPUUsageNSec` | 6.9 |  |
| `IOReadOperations` | 6.3 | one io.stat read shared by all 4 (cg-2) |
| `IOReadBytes` | 6.3 | one io.stat read shared by all 4 (cg-2) |
| `TasksCurrent` | 6.1 | ≈ −0.5 µs, within noise (cg-4) |
| `EffectiveMemoryHigh` | 5.5 | 0.6 (−89 %, cg-1) |
| `EffectiveMemoryMax` | 5.5 | 0.5 (−91 %, cg-1) |
| `IOWriteBytes` | 5.4 | one io.stat read shared by all 4 (cg-2) |
| `IOWriteOperations` | 5.3 | one io.stat read shared by all 4 (cg-2) |
| `Path` | 1.0 |  |
| `ManagedOOMKills` | 0.6 |  |
| `OOMKills` | 0.5 |  |
| `ID` | 0.4 |  |
| `IPEgressPackets` | 0.1 |  |
| `EffectiveMemoryNodes` | 0.1 |  |
| `IPIngressPackets` | 0.1 |  |
| `IPIngressBytes` | 0.0 |  |
| `EffectiveCPUs` | 0.0 |  |
| `IPEgressBytes` | 0.0 |  |
| **sum** | **120.9** | whole `runtime.CGroup`: 41.7 (−53 %, cg-1–4) |

## Inside context.CGroup

What it shows and why it costs what it costs: [details/context.CGroup.md](../details/context.CGroup.md).

`context.CGroup` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit |
|---|---:|
| `MemoryZSwapWriteback` | 1.6 |
| `TasksMax` | 1.3 |
| `IOPressureThresholdUSec` | 0.9 |
| `ManagedOOMMemoryPressure` | 0.9 |
| `MemoryPressureThresholdUSec` | 0.9 |
| `MemoryPressureWatch` | 0.9 |
| `ManagedOOMPreference` | 0.9 |
| `CPUPressureThresholdUSec` | 0.9 |
| `CPUPressureWatch` | 0.8 |
| `IOPressureWatch` | 0.8 |
| `ManagedOOMSwap` | 0.8 |
| `MemoryMax` | 0.8 |
| `DevicePolicy` | 0.8 |
| `CoredumpReceive` | 0.7 |
| `IPAccounting` | 0.7 |
| `MemoryAccounting` | 0.7 |
| `IOAccounting` | 0.7 |
| `TasksAccounting` | 0.7 |
| `Delegate` | 0.6 |
| `CPUSetPartition` | 0.6 |
| `Slice` | 0.4 |
| `StartupCPUWeight` | 0.1 |
| `CPUQuotaPeriodUSec` | 0.1 |
| `AllowedCPUs` | 0.1 |
| `StartupMemoryLow` | 0.1 |
| `MemoryMinScale` | 0.1 |
| `BPFProgram` | 0.1 |
| `MemoryLow` | 0.0 |
| `IPEgressFilterPath` | 0.0 |
| `IPIngressFilterPath` | 0.0 |
| `MemoryZSwapMax` | 0.0 |
| `IOReadBandwidthMax` | 0.0 |
| `DelegateControllers` | 0.0 |
| `IODeviceWeight` | 0.0 |
| `StartupIOWeight` | 0.0 |
| `IOReadIOPSMax` | 0.0 |
| `DisableControllers` | 0.0 |
| `IOWriteIOPSMax` | 0.0 |
| `StartupMemoryZSwapMax` | 0.0 |
| `MemoryHighScale` | 0.0 |
| `ManagedOOMMemoryPressureLimit` | 0.0 |
| `ManagedOOMMemoryPressureDurationUSec` | 0.0 |
| `StartupMemoryMax` | 0.0 |
| `DelegateSubgroup` | 0.0 |
| `RestrictNetworkInterfaces` | 0.0 |
| `SocketBindDeny` | 0.0 |
| `OOMRules` | 0.0 |
| `NFTSet` | 0.0 |
| `IPAddressAllow` | 0.0 |
| `MemoryMaxScale` | 0.0 |
| `MemorySwapMax` | -0.0 |
| `StartupMemorySwapMax` | -0.0 |
| `SocketBindAllow` | -0.0 |
| `DeviceAllow` | -0.0 |
| `MemorySwapMaxScale` | -0.0 |
| `IODeviceLatencyTargetUSec` | -0.0 |
| `BindNetworkInterface` | -0.0 |
| `IOWriteBandwidthMax` | -0.0 |
| `CPUWeight` | -0.0 |
| `MemoryHigh` | -0.0 |
| `StartupAllowedCPUs` | -0.0 |
| `StartupMemoryHigh` | -0.0 |
| `StartupAllowedMemoryNodes` | -0.0 |
| `IOWeight` | -0.0 |
| `MemoryZSwapMaxScale` | -0.0 |
| `TasksMaxScale` | -0.0 |
| `IPAddressDeny` | -0.1 |
| `MemoryMin` | -0.1 |
| `CPUQuotaPerSecUSec` | -0.1 |
| `MemoryLowScale` | -0.1 |
| `AllowedMemoryNodes` | -0.1 |
| **sum** | **17.4** |

## Inside context.Kill

What it shows and why it costs what it costs: [details/context.Kill.md](../details/context.Kill.md).

`context.Kill` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit |
|---|---:|
| `KillMode` | 0.4 |
| `RestartKillSignal` | 0.3 |
| `WatchdogSignal` | 0.3 |
| `FinalKillSignal` | 0.3 |
| `SendSIGHUP` | 0.3 |
| `KillSignal` | 0.3 |
| `SendSIGKILL` | 0.3 |
| **sum** | **2.2** |

## Inside context.Exec

What it shows and why it costs what it costs: [details/context.Exec.md](../details/context.Exec.md).

`context.Exec` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, while each row also pays the fixed cost of a non-empty object, so the rows don't add up exactly to the section's top-level cost.

| field | µs/unit | with proposals: µs/unit (decrease) |
|---|---:|---|
| `Limits` | 15.5 | 7.5 (−52 %, ex-1, ex-2) |
| `CapabilityBoundingSet` | 11.6 | 6.4 (−45 %, ex-3) |
| `RootImagePolicy` | 3.9 | 2.1 (−46 %, ex-3) |
| `MountImagePolicy` | 3.9 | 2.3 (−41 %, ex-3) |
| `ExtensionImagePolicy` | 3.8 | 2.0 (−46 %, ex-3) |
| `NoNewPrivileges` | 2.4 |  |
| `RestrictNamespaces` | 2.3 | 1.5 (−32 %, ex-3) |
| `DelegateNamespaces` | 2.0 | 1.3 (−35 %, ex-3) |
| `WorkingDirectory` | 1.6 |  |
| `LogLevelMax` | 1.5 |  |
| `IOSchedulingClass` | 1.5 | syscall read once per call (ex-1); within noise |
| `PrivateDevices` | 1.4 |  |
| `StandardOutput` | 1.4 |  |
| `ProtectHostname` | 1.4 |  |
| `StandardInput` | 1.4 |  |
| `ProtectKernelTunables` | 1.4 |  |
| `ProtectControlGroups` | 1.4 |  |
| `MemoryDenyWriteExecute` | 1.4 |  |
| `SystemCallErrorNumber` | 1.4 |  |
| `ProtectKernelLogs` | 1.4 |  |
| `StandardError` | 1.3 |  |
| `RestrictSUIDSGID` | 1.3 |  |
| `PrivateUsers` | 1.3 |  |
| `ProtectKernelModules` | 1.3 |  |
| `RestrictRealtime` | 1.3 |  |
| `PrivatePBF` | 1.3 |  |
| `PrivateIPC` | 1.3 |  |
| `MemoryTHP` | 1.3 |  |
| `OOMScoreAdjust` | 1.3 |  |
| `PrivateNetwork` | 1.3 |  |
| `SyslogFacility` | 1.3 |  |
| `SyslogLevelPrefix` | 1.3 |  |
| `LockPersonality` | 1.3 |  |
| `ProtectSystem` | 1.3 |  |
| `ProtectProc` | 1.3 |  |
| `RemoveIPC` | 1.3 |  |
| `PrivatePIDs` | 1.3 |  |
| `TimerSlackNSec` | 1.3 | syscall read once per call (ex-1); within noise |
| `SyslogLevel` | 1.3 |  |
| `IOSchedulingPriority` | 1.2 | syscall read once per call (ex-1); within noise |
| `ProtectHome` | 1.2 |  |
| `CPUSchedulingPolicy` | 1.2 | syscall read once per call (ex-1); within noise |
| `Environment` | 1.2 |  |
| `ProtectClock` | 1.2 |  |
| `ProcSubset` | 1.2 |  |
| `RuntimeDirectoryPreserve` | 1.2 |  |
| `PrivateTmp` | 1.2 |  |
| `KeyringMode` | 1.2 |  |
| `IgnoreSIGPIPE` | 1.2 |  |
| `CPUSchedulingPriority` | 1.2 | syscall read once per call (ex-1); within noise |
| `MountAPIVFS` | 1.2 |  |
| `Nice` | 1.2 | syscall read once per call (ex-1); within noise |
| `RootEphemeral` | 1.2 |  |
| `CPUSchedulingResetOnFork` | 1.1 |  |
| `BPFDelegateAttachments` | 1.1 |  |
| `BPFDelegatePrograms` | 1.1 |  |
| `BPFDelegateCommands` | 1.1 |  |
| `CoredumpFilter` | 1.0 | syscall read once per call (ex-1); within noise |
| `UtmpMode` | 1.0 |  |
| `BPFDelegateMaps` | 1.0 |  |
| `DynamicUser` | 0.9 |  |
| `BindLogSockets` | 0.9 |  |
| `UMask` | 0.8 |  |
| `NoExecPaths` | 0.3 |  |
| `LogFilterPatterns` | 0.2 |  |
| `StandardInputData` | 0.2 |  |
| `TTYVHangup` | 0.2 |  |
| `AmbientCapabilities` | 0.1 |  |
| `RootHashSignature` | 0.1 |  |
| `NUMAMask` | 0.1 |  |
| `BindPaths` | 0.1 |  |
| `StandardOutputFileDescriptorName` | 0.1 |  |
| `ReadWritePaths` | 0.1 |  |
| `SystemCallArchitectures` | 0.1 |  |
| `TTYColumns` | 0.1 |  |
| `SystemCallLog` | 0.1 |  |
| `SystemCallFilter` | 0.1 |  |
| `CPUAffinity` | 0.1 |  |
| `InaccessiblePaths` | 0.1 |  |
| `LoadCredential` | 0.0 |  |
| `UnsetEnvironment` | 0.0 |  |
| `UserNamespacePath` | 0.0 |  |
| `TTYPath` | 0.0 |  |
| `LoadCredentialEncrypted` | 0.0 |  |
| `SetCredential` | 0.0 |  |
| `RootHashSignaturePath` | 0.0 |  |
| `RootDirectory` | 0.0 |  |
| `LogExtraFields` | 0.0 |  |
| `EnvironmentFiles` | 0.0 |  |
| `PrivateMounts` | 0.0 |  |
| `TemporaryFileSystem` | 0.0 |  |
| `ExecPaths` | 0.0 |  |
| `MemoryKSM` | 0.0 |  |
| `LogsDirectory` | 0.0 |  |
| `BindReadOnlyPaths` | 0.0 |  |
| `UtmpIdentifier` | 0.0 |  |
| `SupplementaryGroups` | 0.0 |  |
| `SecureBits` | 0.0 |  |
| `NetworkNamespacePath` | 0.0 |  |
| `RootHash` | 0.0 |  |
| `LogNamespace` | 0.0 |  |
| `TTYRows` | 0.0 |  |
| `RestrictAddressFamilies` | 0.0 |  |
| `SetLoginEnvironment` | 0.0 |  |
| `StateDirectory` | 0.0 |  |
| `CacheDirectory` | 0.0 |  |
| `PAMName` | 0.0 |  |
| `SELinuxContext` | 0.0 |  |
| `StandardErrorFileDescriptorName` | -0.0 |  |
| `RootMStack` | -0.0 |  |
| `ExecSearchPath` | -0.0 |  |
| `RootHashPath` | -0.0 |  |
| `MountFlags` | -0.0 |  |
| `Group` | -0.0 |  |
| `TTYReset` | -0.0 |  |
| `ImportCredential` | -0.0 |  |
| `User` | -0.0 |  |
| `SmackProcessLabel` | -0.0 |  |
| `ExtensionImages` | -0.0 |  |
| `TimeoutCleanUSec` | -0.0 |  |
| `IOUringFilter` | -0.0 |  |
| `MountImages` | -0.0 |  |
| `ConfigurationDirectory` | -0.0 |  |
| `RootVerity` | -0.0 |  |
| `ReadOnlyPaths` | -0.0 |  |
| `NUMAPolicy` | -0.0 |  |
| `RuntimeDirectory` | -0.0 |  |
| `RootImage` | -0.0 |  |
| `StandardInputFileDescriptorName` | -0.0 |  |
| `AppArmorProfile` | -0.0 |  |
| `IPCNamespacePath` | -0.0 |  |
| `TTYVTDisallocate` | -0.0 |  |
| `RestrictFilesystems` | -0.0 |  |
| `RootImageOptions` | -0.1 |  |
| `ExtensionDirectories` | -0.1 |  |
| `LogRateLimit` | -0.1 |  |
| `SyslogIdentifier` | -0.1 |  |
| `SetCredentialEncrypted` | -0.1 |  |
| `PassEnvironment` | -0.1 |  |
| `Personality` | -0.2 |  |
| **sum** | **115.4** | whole `context.Exec`: 79.0 (−21 %, ex-1–3) |
