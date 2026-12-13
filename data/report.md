# io.systemd.Unit.List: cost per field, per unit

| | |
|---|---|
| date | `2026-12-15T19:10:20Z` |
| systemd | `https://github.com/aleivag/systemd @ b39ce1049df2761a99e72623bd9fe7b9311109d3` |
| patches | `0001-bench-inner-field-filter.patch` |
| buildtype | `debugoptimized` |
| kernel | `6.16.1-0_fbk5_0_g0e127f210adc` |
| cpu | `AMD EPYC-Genoa Processor` |
| cpus | `96` |

1000 units, 31 rounds. Full List: 1115.8 ms; `fields: ["context.ID"]` only: 5.5 ms.

Each value is the median, over 31 back-to-back pairs, of (request with the field − the same request without it), divided by 1000. 1 µs/unit = 1 ms on the whole List call. Values within a few tenths of a µs of zero are noise.

"units with it" is how many of the 1000 units carry the field in a full reply: a field costs nothing on units where it is omitted, so its cost depends on what is loaded.

## Top-level fields

`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`.

| field | µs/unit | units with it |
|---|---:|---:|
| `runtime.NeedDaemonReload` | 363.3 | 1000 |
| `runtime.CGroup` | 260.3 | 795 |
| `context.Exec` | 184.8 | 886 |
| `context.CGroup` | 31.8 | 889 |
| `context.Service` | 20.9 | 793 |
| `runtime.Service` | 18.4 | 793 |
| `context.Kill` | 4.9 | 887 |
| `context.After` | 3.7 | 890 |
| `context.Before` | 3.5 | 817 |
| `runtime.InactiveExitTimestamp` | 3.5 | 994 |
| `runtime.StateChangeTimestamp` | 3.3 | 994 |
| `runtime.ActiveEnterTimestamp` | 3.3 | 994 |
| `runtime.ConditionTimestamp` | 3.0 | 798 |
| `runtime.AssertTimestamp` | 2.9 | 798 |
| `runtime.CanLiveMount` | 2.7 | 1000 |
| `runtime.InvocationID` | 2.6 | 975 |
| `context.StartLimit` | 2.4 | 1000 |
| `context.FragmentPath` | 2.2 | 799 |
| `runtime.SubState` | 2.2 | 1000 |
| `runtime.FreezerState` | 2.2 | 1000 |
| `runtime.AssertResult` | 2.2 | 1000 |
| `context.Description` | 2.1 | 995 |
| `context.CollectMode` | 2.1 | 1000 |
| `runtime.ActiveState` | 2.1 | 1000 |
| `runtime.LoadState` | 2.1 | 1000 |
| `runtime.ConditionResult` | 2.1 | 1000 |
| `context.Conflicts` | 2.1 | 798 |
| `runtime.CanIsolate` | 2.1 | 1000 |
| `runtime.CanFreeze` | 2.1 | 1000 |
| `runtime.CanStop` | 2.1 | 1000 |
| `context.DebugInvocation` | 2.1 | 1000 |
| `runtime.CanReload` | 2.0 | 1000 |
| `runtime.CanStart` | 2.0 | 1000 |
| `context.DefaultDependencies` | 2.0 | 1000 |
| `runtime.UnitFileState` | 2.0 | 799 |
| `context.Requires` | 1.9 | 888 |
| `context.AllowIsolate` | 1.9 | 1000 |
| `context.Type` | 1.7 | 1000 |
| `context.RequiresMountsFor` | 1.5 | 884 |
| `context.Transient` | 1.5 | 1000 |
| `context.SurviveFinalKillSignal` | 1.4 | 1000 |
| `context.RequiredBy` | 1.3 | 3 |
| `context.StopWhenUnneeded` | 1.3 | 1000 |
| `context.OnFailureJobMode` | 1.3 | 1000 |
| `context.RefuseManualStop` | 1.2 | 1000 |
| `context.Perpetual` | 1.2 | 1000 |
| `context.OnSuccessJobMode` | 1.2 | 1000 |
| `context.RefuseManualStart` | 1.2 | 1000 |
| `context.IgnoreOnIsolate` | 1.1 | 1000 |
| `runtime.Mount` | 1.1 | 77 |
| `runtime.Following` | 1.0 | 90 |
| `context.Mount` | 1.0 | 77 |
| `runtime.CanClean` | 0.9 | 0 |
| `runtime.Markers` | 0.9 | 0 |
| `runtime.Swap` | 0.8 | 16 |
| `runtime.InactiveEnterTimestamp` | 0.8 | 0 |
| `runtime.Socket` | 0.8 | 0 |
| `runtime.Automount` | 0.8 | 0 |
| `runtime.JobId` | 0.8 | 0 |
| `runtime.Timer` | 0.8 | 0 |
| `runtime.Path` | 0.8 | 0 |
| `runtime.ActivationDetails` | 0.8 | 0 |
| `runtime.ActiveExitTimestamp` | 0.8 | 0 |
| `runtime.Scope` | 0.8 | 1 |
| `context.ConflictedBy` | 0.8 | 1 |
| `context.WantsMountsFor` | 0.5 | 93 |
| `context.WantedBy` | 0.5 | 7 |
| `context.PartOf` | 0.5 | 0 |
| `context.JoinsNamespaceOf` | 0.5 | 0 |
| `context.Triggers` | 0.5 | 0 |
| `context.BindsTo` | 0.4 | 0 |
| `context.UpheldBy` | 0.4 | 0 |
| `context.PropagatesStopTo` | 0.4 | 0 |
| `context.Wants` | 0.4 | 34 |
| `context.BoundBy` | 0.4 | 0 |
| `context.StopPropagatedFrom` | 0.4 | 0 |
| `context.JobRunningTimeoutUSec` | 0.4 | 101 |
| `context.Upholds` | 0.4 | 0 |
| `context.OnFailureOf` | 0.4 | 0 |
| `context.TriggeredBy` | 0.4 | 0 |
| `context.PropagatesReloadTo` | 0.4 | 0 |
| `context.ReloadPropagatedFrom` | 0.4 | 0 |
| `context.OnSuccess` | 0.4 | 0 |
| `context.OnFailure` | 0.4 | 0 |
| `context.OnSuccessOf` | 0.4 | 0 |
| `context.Requisite` | 0.4 | 0 |
| `context.RequisiteOf` | 0.4 | 0 |
| `context.ConsistsOf` | 0.4 | 0 |
| `context.SourcePath` | 0.4 | 76 |
| `context.Documentation` | 0.3 | 9 |
| `context.Swap` | 0.3 | 16 |
| `context.UnitFilePreset` | 0.3 | 7 |
| `context.JobTimeoutRebootArgument` | 0.3 | 0 |
| `context.AccessSELinuxContext` | 0.3 | 0 |
| `context.RebootArgument` | 0.3 | 0 |
| `context.JobTimeoutAction` | 0.3 | 0 |
| `context.Names` | 0.3 | 0 |
| `context.FailureAction` | 0.3 | 0 |
| `context.Conditions` | 0.3 | 0 |
| `context.SuccessAction` | 0.2 | 0 |
| `context.JobTimeoutUSec` | 0.2 | 0 |
| `context.DropInPaths` | 0.2 | 0 |
| `context.SuccessActionExitStatus` | 0.2 | 0 |
| `context.StartLimitAction` | 0.2 | 0 |
| `context.FailureActionExitStatus` | 0.2 | 0 |
| `context.Asserts` | 0.2 | 0 |
| `context.Socket` | 0.2 | 0 |
| `context.Timer` | 0.2 | 0 |
| `context.Tags` | 0.2 | 0 |
| `context.Automount` | 0.2 | 0 |
| `context.Path` | 0.2 | 0 |
| `context.Scope` | 0.2 | 1 |
| `context.ID` | -0.0 | 1000 |

## Inside `runtime.Service`

`fields: ["context.ID", "runtime.Service"]` with `runtime.Service` reduced to <field> vs reduced to an empty object. Sum of the rows: 12.3 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `ExecStartStatus` | 3.4 | 792 |
| `ExecMain` | 3.4 | 792 |
| `MainPID` | 2.0 | 792 |
| `CleanResult` | 0.5 | 793 |
| `Result` | 0.5 | 793 |
| `StatusErrno` | 0.5 | 793 |
| `RestartUSecNext` | 0.5 | 793 |
| `TimeoutAbortUSec` | 0.4 | 793 |
| `ReloadResult` | 0.4 | 793 |
| `LiveMountResult` | 0.4 | 793 |
| `ExecReloadPostStatus` | 0.1 | 0 |
| `ExecStartPreStatus` | 0.1 | 0 |
| `StatusText` | 0.0 | 0 |
| `GID` | 0.0 | 0 |
| `ExecStartPostStatus` | 0.0 | 0 |
| `StatusBusError` | 0.0 | 0 |
| `ExecStopPostStatus` | 0.0 | 0 |
| `NFileDescriptorStore` | 0.0 | 0 |
| `ExecConditionStatus` | -0.0 | 0 |
| `ExecReloadStatus` | -0.0 | 0 |
| `ExecStopStatus` | -0.0 | 0 |
| `UID` | -0.0 | 0 |
| `ControlPID` | -0.0 | 0 |
| `StatusVarlinkError` | -0.0 | 0 |
| `NRestarts` | -0.1 | 0 |

## Inside `context.Service`

`fields: ["context.ID", "context.Service"]` with `context.Service` reduced to <field> vs reduced to an empty object. Sum of the rows: 17.5 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `ExecStart` | 4.5 | 792 |
| `FileDescriptorStorePreserve` | 0.9 | 793 |
| `TimeoutStopFailureMode` | 0.9 | 793 |
| `TimeoutStartFailureMode` | 0.9 | 793 |
| `RootDirectoryStartOnly` | 0.8 | 793 |
| `OOMPolicy` | 0.8 | 793 |
| `TimeoutStopUSec` | 0.8 | 793 |
| `TimeoutStartUSec` | 0.8 | 793 |
| `RestartUSec` | 0.8 | 793 |
| `ReloadSignal` | 0.8 | 793 |
| `RemainAfterExit` | 0.8 | 793 |
| `GuessMainPID` | 0.8 | 793 |
| `NotifyAccess` | 0.8 | 793 |
| `RestartMode` | 0.8 | 793 |
| `ExitType` | 0.7 | 793 |
| `Type` | 0.7 | 793 |
| `Restart` | 0.6 | 793 |
| `OpenFile` | 0.1 | 0 |
| `SuccessExitStatus` | 0.1 | 0 |
| `RefreshOnReload` | 0.1 | 0 |
| `FileDescriptorStoreMax` | 0.1 | 0 |
| `ExecStopPost` | 0.0 | 0 |
| `ExecReloadPost` | 0.0 | 0 |
| `StandardOutputFileDescriptor` | 0.0 | 0 |
| `RestartForceExitStatus` | 0.0 | 0 |
| `BusName` | 0.0 | 0 |
| `USBFunctionDescriptors` | 0.0 | 0 |
| `RestartPreventExitStatus` | 0.0 | 0 |
| `ExecCondition` | 0.0 | 0 |
| `RestartRandomizedDelayUSec` | 0.0 | 0 |
| `ExecStop` | 0.0 | 0 |
| `RuntimeRandomizedExtraUSec` | 0.0 | 0 |
| `USBFunctionStrings` | 0.0 | 0 |
| `RestartSteps` | 0.0 | 0 |
| `WatchdogUSec` | 0.0 | 0 |
| `RestartMaxDelayUSec` | 0.0 | 0 |
| `StandardErrorFileDescriptor` | -0.0 | 0 |
| `ExecStartPre` | -0.0 | 0 |
| `PIDFile` | -0.0 | 0 |
| `StandardInputFileDescriptor` | -0.0 | 0 |
| `RuntimeMaxUSec` | -0.0 | 0 |
| `ExecStartPost` | -0.0 | 0 |
| `ExtraFileDescriptorNames` | -0.0 | 0 |
| `ExecReload` | -0.0 | 0 |

## Inside `runtime.CGroup`

`fields: ["context.ID", "runtime.CGroup"]` with `runtime.CGroup` reduced to <field> vs reduced to an empty object. Sum of the rows: 269.8 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `MemoryAvailable` | 46.0 | 795 |
| `EffectiveTasksMax` | 21.9 | 795 |
| `CPUUsageNSec` | 19.9 | 795 |
| `IOWriteOperations` | 18.9 | 795 |
| `IOReadOperations` | 18.8 | 795 |
| `IOReadBytes` | 18.7 | 795 |
| `IOWriteBytes` | 18.4 | 795 |
| `MemoryZSwapCurrent` | 14.8 | 795 |
| `MemoryCurrent` | 14.2 | 795 |
| `MemorySwapCurrent` | 14.2 | 795 |
| `MemoryPeak` | 14.1 | 795 |
| `TasksCurrent` | 14.0 | 795 |
| `MemorySwapPeak` | 13.9 | 795 |
| `EffectiveMemoryMax` | 9.2 | 795 |
| `EffectiveMemoryHigh` | 9.1 | 795 |
| `Path` | 1.2 | 795 |
| `OOMKills` | 0.7 | 795 |
| `ManagedOOMKills` | 0.7 | 795 |
| `ID` | 0.7 | 795 |
| `IPIngressBytes` | 0.1 | 0 |
| `IPIngressPackets` | 0.1 | 0 |
| `IPEgressBytes` | 0.1 | 0 |
| `EffectiveMemoryNodes` | 0.1 | 0 |
| `IPEgressPackets` | 0.1 | 0 |
| `EffectiveCPUs` | 0.0 | 0 |

## Inside `context.CGroup`

`fields: ["context.ID", "context.CGroup"]` with `context.CGroup` reduced to <field> vs reduced to an empty object. Sum of the rows: 24.6 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `MemoryPressureWatch` | 1.4 | 889 |
| `MemoryPressureThresholdUSec` | 1.4 | 889 |
| `ManagedOOMPreference` | 1.4 | 889 |
| `IOPressureThresholdUSec` | 1.4 | 889 |
| `ManagedOOMMemoryPressure` | 1.3 | 889 |
| `CPUPressureThresholdUSec` | 1.3 | 889 |
| `CPUPressureWatch` | 1.3 | 889 |
| `IOPressureWatch` | 1.3 | 889 |
| `DevicePolicy` | 1.2 | 889 |
| `ManagedOOMSwap` | 1.2 | 889 |
| `MemoryZSwapWriteback` | 1.2 | 889 |
| `CoredumpReceive` | 1.2 | 889 |
| `IPAccounting` | 1.1 | 889 |
| `TasksAccounting` | 1.1 | 889 |
| `MemoryMax` | 1.1 | 792 |
| `Delegate` | 1.1 | 889 |
| `IOAccounting` | 1.0 | 889 |
| `MemoryAccounting` | 1.0 | 889 |
| `Slice` | 1.0 | 887 |
| `CPUSetPartition` | 0.9 | 889 |
| `IOReadIOPSMax` | 0.1 | 0 |
| `MemorySwapMax` | 0.1 | 0 |
| `IOWriteBandwidthMax` | 0.1 | 0 |
| `MemoryHighScale` | 0.0 | 0 |
| `DelegateControllers` | 0.0 | 0 |
| `IOWriteIOPSMax` | 0.0 | 0 |
| `IOReadBandwidthMax` | 0.0 | 0 |
| `BindNetworkInterface` | 0.0 | 0 |
| `IOWeight` | 0.0 | 0 |
| `DisableControllers` | 0.0 | 0 |
| `TasksMax` | 0.0 | 0 |
| `AllowedCPUs` | 0.0 | 0 |
| `SocketBindDeny` | 0.0 | 0 |
| `OOMRules` | 0.0 | 0 |
| `MemoryHigh` | 0.0 | 0 |
| `StartupCPUWeight` | 0.0 | 0 |
| `MemoryLowScale` | 0.0 | 0 |
| `CPUWeight` | 0.0 | 1 |
| `MemoryMaxScale` | 0.0 | 0 |
| `StartupMemoryHigh` | 0.0 | 0 |
| `MemorySwapMaxScale` | 0.0 | 0 |
| `IPAddressAllow` | 0.0 | 0 |
| `CPUQuotaPeriodUSec` | 0.0 | 0 |
| `StartupMemoryLow` | 0.0 | 0 |
| `MemoryMin` | 0.0 | 0 |
| `SocketBindAllow` | 0.0 | 0 |
| `StartupMemorySwapMax` | 0.0 | 0 |
| `DelegateSubgroup` | 0.0 | 0 |
| `MemoryLow` | 0.0 | 0 |
| `NFTSet` | 0.0 | 0 |
| `IPIngressFilterPath` | 0.0 | 0 |
| `IPAddressDeny` | 0.0 | 0 |
| `IODeviceWeight` | -0.0 | 0 |
| `StartupAllowedCPUs` | -0.0 | 0 |
| `CPUQuotaPerSecUSec` | -0.0 | 0 |
| `MemoryMinScale` | -0.0 | 0 |
| `StartupIOWeight` | -0.0 | 0 |
| `StartupMemoryZSwapMax` | -0.0 | 0 |
| `StartupAllowedMemoryNodes` | -0.0 | 0 |
| `AllowedMemoryNodes` | -0.0 | 0 |
| `MemoryZSwapMax` | -0.0 | 0 |
| `DeviceAllow` | -0.0 | 0 |
| `TasksMaxScale` | -0.0 | 0 |
| `BPFProgram` | -0.0 | 0 |
| `ManagedOOMMemoryPressureLimit` | -0.0 | 0 |
| `IODeviceLatencyTargetUSec` | -0.0 | 0 |
| `IPEgressFilterPath` | -0.0 | 0 |
| `MemoryZSwapMaxScale` | -0.0 | 0 |
| `RestrictNetworkInterfaces` | -0.0 | 0 |
| `StartupMemoryMax` | -0.0 | 0 |
| `ManagedOOMMemoryPressureDurationUSec` | -0.0 | 0 |

## Inside `context.Kill`

`fields: ["context.ID", "context.Kill"]` with `context.Kill` reduced to <field> vs reduced to an empty object. Sum of the rows: 3.5 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `KillMode` | 0.6 | 887 |
| `RestartKillSignal` | 0.6 | 887 |
| `FinalKillSignal` | 0.5 | 887 |
| `WatchdogSignal` | 0.5 | 887 |
| `KillSignal` | 0.5 | 887 |
| `SendSIGKILL` | 0.4 | 887 |
| `SendSIGHUP` | 0.4 | 887 |

## Inside `context.Exec`

`fields: ["context.ID", "context.Exec"]` with `context.Exec` reduced to <field> vs reduced to an empty object. Sum of the rows: 168.2 µs/unit.

| field | µs/unit | units with it |
|---|---:|---:|
| `Limits` | 20.5 | 886 |
| `CapabilityBoundingSet` | 12.8 | 886 |
| `RootImagePolicy` | 5.0 | 886 |
| `MountImagePolicy` | 5.0 | 886 |
| `ExtensionImagePolicy` | 4.9 | 886 |
| `RestrictNamespaces` | 3.4 | 886 |
| `DelegateNamespaces` | 3.3 | 886 |
| `WorkingDirectory` | 2.7 | 885 |
| `ProtectHostname` | 2.5 | 886 |
| `StandardOutput` | 2.4 | 886 |
| `SystemCallErrorNumber` | 2.4 | 886 |
| `StandardInput` | 2.3 | 886 |
| `RestrictSUIDSGID` | 2.2 | 886 |
| `RestrictRealtime` | 2.2 | 886 |
| `StandardError` | 2.2 | 886 |
| `ProtectControlGroups` | 2.2 | 886 |
| `IOSchedulingClass` | 2.2 | 886 |
| `SyslogFacility` | 2.2 | 886 |
| `SyslogLevelPrefix` | 2.2 | 886 |
| `ProtectKernelLogs` | 2.2 | 886 |
| `RemoveIPC` | 2.1 | 886 |
| `ProtectClock` | 2.1 | 886 |
| `ProtectKernelTunables` | 2.1 | 886 |
| `MemoryDenyWriteExecute` | 2.1 | 886 |
| `PrivateUsers` | 2.1 | 886 |
| `SyslogLevel` | 2.1 | 886 |
| `LogLevelMax` | 2.1 | 886 |
| `UtmpMode` | 2.1 | 886 |
| `ProtectKernelModules` | 2.1 | 886 |
| `RuntimeDirectoryPreserve` | 2.1 | 886 |
| `LockPersonality` | 2.1 | 886 |
| `PrivateNetwork` | 2.0 | 886 |
| `OOMScoreAdjust` | 2.0 | 886 |
| `PrivateTmp` | 2.0 | 886 |
| `PrivateIPC` | 2.0 | 886 |
| `PrivatePIDs` | 2.0 | 886 |
| `KeyringMode` | 2.0 | 886 |
| `BPFDelegateCommands` | 2.0 | 886 |
| `MemoryTHP` | 2.0 | 886 |
| `Environment` | 2.0 | 792 |
| `PrivatePBF` | 2.0 | 886 |
| `NoNewPrivileges` | 2.0 | 886 |
| `ProtectSystem` | 2.0 | 886 |
| `IOSchedulingPriority` | 1.9 | 886 |
| `PrivateDevices` | 1.9 | 886 |
| `CPUSchedulingPolicy` | 1.9 | 886 |
| `ProtectHome` | 1.9 | 886 |
| `ProtectProc` | 1.9 | 886 |
| `BPFDelegateMaps` | 1.9 | 886 |
| `CPUSchedulingPriority` | 1.9 | 886 |
| `BPFDelegateAttachments` | 1.9 | 886 |
| `CoredumpFilter` | 1.9 | 886 |
| `IgnoreSIGPIPE` | 1.8 | 886 |
| `BPFDelegatePrograms` | 1.8 | 886 |
| `TimerSlackNSec` | 1.8 | 886 |
| `CPUSchedulingResetOnFork` | 1.8 | 886 |
| `Nice` | 1.8 | 886 |
| `RootEphemeral` | 1.8 | 886 |
| `ProcSubset` | 1.8 | 886 |
| `DynamicUser` | 1.8 | 886 |
| `UMask` | 1.7 | 886 |
| `MountAPIVFS` | 1.7 | 886 |
| `BindLogSockets` | 1.6 | 886 |
| `SetLoginEnvironment` | 0.1 | 0 |
| `BindReadOnlyPaths` | 0.1 | 0 |
| `RootHashSignature` | 0.1 | 0 |
| `RootMStack` | 0.1 | 0 |
| `SystemCallLog` | 0.1 | 0 |
| `RootImage` | 0.1 | 0 |
| `SystemCallFilter` | 0.1 | 0 |
| `SmackProcessLabel` | 0.1 | 0 |
| `Group` | 0.0 | 0 |
| `TTYReset` | 0.0 | 0 |
| `SystemCallArchitectures` | 0.0 | 0 |
| `IOUringFilter` | 0.0 | 0 |
| `UtmpIdentifier` | 0.0 | 0 |
| `NetworkNamespacePath` | 0.0 | 0 |
| `LoadCredentialEncrypted` | 0.0 | 0 |
| `LogFilterPatterns` | 0.0 | 0 |
| `SecureBits` | 0.0 | 0 |
| `RestrictFilesystems` | 0.0 | 0 |
| `Personality` | 0.0 | 0 |
| `RootDirectory` | 0.0 | 0 |
| `LogNamespace` | 0.0 | 0 |
| `AppArmorProfile` | 0.0 | 0 |
| `SetCredential` | 0.0 | 0 |
| `User` | 0.0 | 0 |
| `CPUAffinity` | 0.0 | 0 |
| `ReadWritePaths` | 0.0 | 0 |
| `ExecPaths` | 0.0 | 0 |
| `RootHashPath` | 0.0 | 0 |
| `LogsDirectory` | 0.0 | 0 |
| `UnsetEnvironment` | 0.0 | 0 |
| `ImportCredential` | 0.0 | 0 |
| `ConfigurationDirectory` | 0.0 | 0 |
| `CacheDirectory` | 0.0 | 0 |
| `RootVerity` | 0.0 | 0 |
| `RestrictAddressFamilies` | 0.0 | 0 |
| `MemoryKSM` | 0.0 | 0 |
| `TTYColumns` | 0.0 | 0 |
| `AmbientCapabilities` | 0.0 | 0 |
| `TimeoutCleanUSec` | 0.0 | 0 |
| `ReadOnlyPaths` | -0.0 | 0 |
| `TTYPath` | -0.0 | 0 |
| `NoExecPaths` | -0.0 | 0 |
| `StateDirectory` | -0.0 | 0 |
| `TemporaryFileSystem` | -0.0 | 0 |
| `LoadCredential` | -0.0 | 0 |
| `RootHash` | -0.0 | 0 |
| `EnvironmentFiles` | -0.0 | 0 |
| `ExtensionDirectories` | -0.0 | 0 |
| `SetCredentialEncrypted` | -0.0 | 0 |
| `StandardInputFileDescriptorName` | -0.0 | 0 |
| `MountFlags` | -0.0 | 0 |
| `TTYVHangup` | -0.0 | 0 |
| `StandardInputData` | -0.0 | 0 |
| `MountImages` | -0.0 | 0 |
| `LogExtraFields` | -0.0 | 0 |
| `NUMAPolicy` | -0.0 | 0 |
| `StandardErrorFileDescriptorName` | -0.0 | 0 |
| `RuntimeDirectory` | -0.0 | 0 |
| `SupplementaryGroups` | -0.0 | 0 |
| `IPCNamespacePath` | -0.0 | 0 |
| `PAMName` | -0.0 | 0 |
| `SELinuxContext` | -0.0 | 0 |
| `NUMAMask` | -0.0 | 0 |
| `TTYRows` | -0.0 | 0 |
| `TTYVTDisallocate` | -0.0 | 0 |
| `InaccessiblePaths` | -0.0 | 0 |
| `PassEnvironment` | -0.0 | 0 |
| `LogRateLimit` | -0.0 | 0 |
| `PrivateMounts` | -0.0 | 0 |
| `RootImageOptions` | -0.0 | 0 |
| `ExtensionImages` | -0.0 | 0 |
| `ExecSearchPath` | -0.0 | 0 |
| `SyslogIdentifier` | -0.1 | 0 |
| `StandardOutputFileDescriptorName` | -0.1 | 0 |
| `BindPaths` | -0.1 | 0 |
| `UserNamespacePath` | -0.1 | 0 |
| `RootHashSignaturePath` | -0.1 | 0 |
