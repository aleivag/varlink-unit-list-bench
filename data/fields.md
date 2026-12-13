# io.systemd.Unit.List(): every field, µs per unit

Median over 31 back-to-back pairs of (request with the field − the same request without it), divided by the number of units: 1 µs/unit = 1 ms on a List() of 1000 units. Values within a few tenths of a µs of zero are noise. See the [README](../README.md#methodology) for the method.

| units | full List() | `context.ID` only |
|---:|---:|---:|
| 1000 | 1115.8 ms | 5.5 ms |

- [Top-level fields](#top-level-fields)
- [Inside runtime.Service](#inside-runtimeservice)
- [Inside context.Service](#inside-contextservice)
- [Inside runtime.CGroup](#inside-runtimecgroup)
- [Inside context.CGroup](#inside-contextcgroup)
- [Inside context.Kill](#inside-contextkill)
- [Inside context.Exec](#inside-contextexec)

## Top-level fields

`fields: ["context.ID", <field>]` vs `fields: ["context.ID"]`. Linked fields have a page in [details/](../details) that explains what they show and where the time goes.

| field | µs/unit |
|---|---:|
| [`runtime.NeedDaemonReload`](../details/runtime.NeedDaemonReload.md) | 363.3 |
| [`runtime.CGroup`](../details/runtime.CGroup.md) | 260.3 |
| [`context.Exec`](../details/context.Exec.md) | 184.8 |
| [`context.CGroup`](../details/context.CGroup.md) | 31.8 |
| [`context.Service`](../details/context.Service.md) | 20.9 |
| [`runtime.Service`](../details/runtime.Service.md) | 18.4 |
| [`context.Kill`](../details/context.Kill.md) | 4.9 |
| `context.After` | 3.7 |
| `context.Before` | 3.5 |
| `runtime.InactiveExitTimestamp` | 3.5 |
| `runtime.StateChangeTimestamp` | 3.3 |
| `runtime.ActiveEnterTimestamp` | 3.3 |
| `runtime.ConditionTimestamp` | 3.0 |
| `runtime.AssertTimestamp` | 2.9 |
| `runtime.CanLiveMount` | 2.7 |
| `runtime.InvocationID` | 2.6 |
| `context.StartLimit` | 2.4 |
| `context.FragmentPath` | 2.2 |
| `runtime.SubState` | 2.2 |
| `runtime.FreezerState` | 2.2 |
| `runtime.AssertResult` | 2.2 |
| `context.Description` | 2.1 |
| `context.CollectMode` | 2.1 |
| `runtime.ActiveState` | 2.1 |
| `runtime.LoadState` | 2.1 |
| `runtime.ConditionResult` | 2.1 |
| `context.Conflicts` | 2.1 |
| `runtime.CanIsolate` | 2.1 |
| `runtime.CanFreeze` | 2.1 |
| `runtime.CanStop` | 2.1 |
| `context.DebugInvocation` | 2.1 |
| `runtime.CanReload` | 2.0 |
| `runtime.CanStart` | 2.0 |
| `context.DefaultDependencies` | 2.0 |
| `runtime.UnitFileState` | 2.0 |
| `context.Requires` | 1.9 |
| `context.AllowIsolate` | 1.9 |
| `context.Type` | 1.7 |
| `context.RequiresMountsFor` | 1.5 |
| `context.Transient` | 1.5 |
| `context.SurviveFinalKillSignal` | 1.4 |
| `context.RequiredBy` | 1.3 |
| `context.StopWhenUnneeded` | 1.3 |
| `context.OnFailureJobMode` | 1.3 |
| `context.RefuseManualStop` | 1.2 |
| `context.Perpetual` | 1.2 |
| `context.OnSuccessJobMode` | 1.2 |
| `context.RefuseManualStart` | 1.2 |
| `context.IgnoreOnIsolate` | 1.1 |
| `runtime.Mount` | 1.1 |
| `runtime.Following` | 1.0 |
| `context.Mount` | 1.0 |
| `runtime.CanClean` | 0.9 |
| `runtime.Markers` | 0.9 |
| `runtime.Swap` | 0.8 |
| `runtime.InactiveEnterTimestamp` | 0.8 |
| `runtime.Socket` | 0.8 |
| `runtime.Automount` | 0.8 |
| `runtime.JobId` | 0.8 |
| `runtime.Timer` | 0.8 |
| `runtime.Path` | 0.8 |
| `runtime.ActivationDetails` | 0.8 |
| `runtime.ActiveExitTimestamp` | 0.8 |
| `runtime.Scope` | 0.8 |
| `context.ConflictedBy` | 0.8 |
| `context.WantsMountsFor` | 0.5 |
| `context.WantedBy` | 0.5 |
| `context.PartOf` | 0.5 |
| `context.JoinsNamespaceOf` | 0.5 |
| `context.Triggers` | 0.5 |
| `context.BindsTo` | 0.4 |
| `context.UpheldBy` | 0.4 |
| `context.PropagatesStopTo` | 0.4 |
| `context.Wants` | 0.4 |
| `context.BoundBy` | 0.4 |
| `context.StopPropagatedFrom` | 0.4 |
| `context.JobRunningTimeoutUSec` | 0.4 |
| `context.Upholds` | 0.4 |
| `context.OnFailureOf` | 0.4 |
| `context.TriggeredBy` | 0.4 |
| `context.PropagatesReloadTo` | 0.4 |
| `context.ReloadPropagatedFrom` | 0.4 |
| `context.OnSuccess` | 0.4 |
| `context.OnFailure` | 0.4 |
| `context.OnSuccessOf` | 0.4 |
| `context.Requisite` | 0.4 |
| `context.RequisiteOf` | 0.4 |
| `context.ConsistsOf` | 0.4 |
| `context.SourcePath` | 0.4 |
| `context.Documentation` | 0.3 |
| `context.Swap` | 0.3 |
| `context.UnitFilePreset` | 0.3 |
| `context.JobTimeoutRebootArgument` | 0.3 |
| `context.AccessSELinuxContext` | 0.3 |
| `context.RebootArgument` | 0.3 |
| `context.JobTimeoutAction` | 0.3 |
| `context.Names` | 0.3 |
| `context.FailureAction` | 0.3 |
| `context.Conditions` | 0.3 |
| `context.SuccessAction` | 0.2 |
| `context.JobTimeoutUSec` | 0.2 |
| `context.DropInPaths` | 0.2 |
| `context.SuccessActionExitStatus` | 0.2 |
| `context.StartLimitAction` | 0.2 |
| `context.FailureActionExitStatus` | 0.2 |
| `context.Asserts` | 0.2 |
| `context.Socket` | 0.2 |
| `context.Timer` | 0.2 |
| `context.Tags` | 0.2 |
| `context.Automount` | 0.2 |
| `context.Path` | 0.2 |
| `context.Scope` | 0.2 |
| `context.ID` | -0.0 |
| **sum** | **1002.6** |

## Inside runtime.Service

What it shows and why it costs what it costs: [details/runtime.Service.md](../details/runtime.Service.md).

`runtime.Service` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `ExecStartStatus` | 3.4 |
| `ExecMain` | 3.4 |
| `MainPID` | 2.0 |
| `CleanResult` | 0.5 |
| `Result` | 0.5 |
| `StatusErrno` | 0.5 |
| `RestartUSecNext` | 0.5 |
| `TimeoutAbortUSec` | 0.4 |
| `ReloadResult` | 0.4 |
| `LiveMountResult` | 0.4 |
| `ExecReloadPostStatus` | 0.1 |
| `ExecStartPreStatus` | 0.1 |
| `StatusText` | 0.0 |
| `GID` | 0.0 |
| `ExecStartPostStatus` | 0.0 |
| `StatusBusError` | 0.0 |
| `ExecStopPostStatus` | 0.0 |
| `NFileDescriptorStore` | 0.0 |
| `ExecConditionStatus` | -0.0 |
| `ExecReloadStatus` | -0.0 |
| `ExecStopStatus` | -0.0 |
| `UID` | -0.0 |
| `ControlPID` | -0.0 |
| `StatusVarlinkError` | -0.0 |
| `NRestarts` | -0.1 |
| **sum** | **12.3** |

## Inside context.Service

What it shows and why it costs what it costs: [details/context.Service.md](../details/context.Service.md).

`context.Service` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `ExecStart` | 4.5 |
| `FileDescriptorStorePreserve` | 0.9 |
| `TimeoutStopFailureMode` | 0.9 |
| `TimeoutStartFailureMode` | 0.9 |
| `RootDirectoryStartOnly` | 0.8 |
| `OOMPolicy` | 0.8 |
| `TimeoutStopUSec` | 0.8 |
| `TimeoutStartUSec` | 0.8 |
| `RestartUSec` | 0.8 |
| `ReloadSignal` | 0.8 |
| `RemainAfterExit` | 0.8 |
| `GuessMainPID` | 0.8 |
| `NotifyAccess` | 0.8 |
| `RestartMode` | 0.8 |
| `ExitType` | 0.7 |
| `Type` | 0.7 |
| `Restart` | 0.6 |
| `OpenFile` | 0.1 |
| `SuccessExitStatus` | 0.1 |
| `RefreshOnReload` | 0.1 |
| `FileDescriptorStoreMax` | 0.1 |
| `ExecStopPost` | 0.0 |
| `ExecReloadPost` | 0.0 |
| `StandardOutputFileDescriptor` | 0.0 |
| `RestartForceExitStatus` | 0.0 |
| `BusName` | 0.0 |
| `USBFunctionDescriptors` | 0.0 |
| `RestartPreventExitStatus` | 0.0 |
| `ExecCondition` | 0.0 |
| `RestartRandomizedDelayUSec` | 0.0 |
| `ExecStop` | 0.0 |
| `RuntimeRandomizedExtraUSec` | 0.0 |
| `USBFunctionStrings` | 0.0 |
| `RestartSteps` | 0.0 |
| `WatchdogUSec` | 0.0 |
| `RestartMaxDelayUSec` | 0.0 |
| `StandardErrorFileDescriptor` | -0.0 |
| `ExecStartPre` | -0.0 |
| `PIDFile` | -0.0 |
| `StandardInputFileDescriptor` | -0.0 |
| `RuntimeMaxUSec` | -0.0 |
| `ExecStartPost` | -0.0 |
| `ExtraFileDescriptorNames` | -0.0 |
| `ExecReload` | -0.0 |
| **sum** | **17.5** |

## Inside runtime.CGroup

What it shows and why it costs what it costs: [details/runtime.CGroup.md](../details/runtime.CGroup.md).

`runtime.CGroup` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `MemoryAvailable` | 46.0 |
| `EffectiveTasksMax` | 21.9 |
| `CPUUsageNSec` | 19.9 |
| `IOWriteOperations` | 18.9 |
| `IOReadOperations` | 18.8 |
| `IOReadBytes` | 18.7 |
| `IOWriteBytes` | 18.4 |
| `MemoryZSwapCurrent` | 14.8 |
| `MemoryCurrent` | 14.2 |
| `MemorySwapCurrent` | 14.2 |
| `MemoryPeak` | 14.1 |
| `TasksCurrent` | 14.0 |
| `MemorySwapPeak` | 13.9 |
| `EffectiveMemoryMax` | 9.2 |
| `EffectiveMemoryHigh` | 9.1 |
| `Path` | 1.2 |
| `OOMKills` | 0.7 |
| `ManagedOOMKills` | 0.7 |
| `ID` | 0.7 |
| `IPIngressBytes` | 0.1 |
| `IPIngressPackets` | 0.1 |
| `IPEgressBytes` | 0.1 |
| `EffectiveMemoryNodes` | 0.1 |
| `IPEgressPackets` | 0.1 |
| `EffectiveCPUs` | 0.0 |
| **sum** | **269.8** |

## Inside context.CGroup

What it shows and why it costs what it costs: [details/context.CGroup.md](../details/context.CGroup.md).

`context.CGroup` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `MemoryPressureWatch` | 1.4 |
| `MemoryPressureThresholdUSec` | 1.4 |
| `ManagedOOMPreference` | 1.4 |
| `IOPressureThresholdUSec` | 1.4 |
| `ManagedOOMMemoryPressure` | 1.3 |
| `CPUPressureThresholdUSec` | 1.3 |
| `CPUPressureWatch` | 1.3 |
| `IOPressureWatch` | 1.3 |
| `DevicePolicy` | 1.2 |
| `ManagedOOMSwap` | 1.2 |
| `MemoryZSwapWriteback` | 1.2 |
| `CoredumpReceive` | 1.2 |
| `IPAccounting` | 1.1 |
| `TasksAccounting` | 1.1 |
| `MemoryMax` | 1.1 |
| `Delegate` | 1.1 |
| `IOAccounting` | 1.0 |
| `MemoryAccounting` | 1.0 |
| `Slice` | 1.0 |
| `CPUSetPartition` | 0.9 |
| `IOReadIOPSMax` | 0.1 |
| `MemorySwapMax` | 0.1 |
| `IOWriteBandwidthMax` | 0.1 |
| `MemoryHighScale` | 0.0 |
| `DelegateControllers` | 0.0 |
| `IOWriteIOPSMax` | 0.0 |
| `IOReadBandwidthMax` | 0.0 |
| `BindNetworkInterface` | 0.0 |
| `IOWeight` | 0.0 |
| `DisableControllers` | 0.0 |
| `TasksMax` | 0.0 |
| `AllowedCPUs` | 0.0 |
| `SocketBindDeny` | 0.0 |
| `OOMRules` | 0.0 |
| `MemoryHigh` | 0.0 |
| `StartupCPUWeight` | 0.0 |
| `MemoryLowScale` | 0.0 |
| `CPUWeight` | 0.0 |
| `MemoryMaxScale` | 0.0 |
| `StartupMemoryHigh` | 0.0 |
| `MemorySwapMaxScale` | 0.0 |
| `IPAddressAllow` | 0.0 |
| `CPUQuotaPeriodUSec` | 0.0 |
| `StartupMemoryLow` | 0.0 |
| `MemoryMin` | 0.0 |
| `SocketBindAllow` | 0.0 |
| `StartupMemorySwapMax` | 0.0 |
| `DelegateSubgroup` | 0.0 |
| `MemoryLow` | 0.0 |
| `NFTSet` | 0.0 |
| `IPIngressFilterPath` | 0.0 |
| `IPAddressDeny` | 0.0 |
| `IODeviceWeight` | -0.0 |
| `StartupAllowedCPUs` | -0.0 |
| `CPUQuotaPerSecUSec` | -0.0 |
| `MemoryMinScale` | -0.0 |
| `StartupIOWeight` | -0.0 |
| `StartupMemoryZSwapMax` | -0.0 |
| `StartupAllowedMemoryNodes` | -0.0 |
| `AllowedMemoryNodes` | -0.0 |
| `MemoryZSwapMax` | -0.0 |
| `DeviceAllow` | -0.0 |
| `TasksMaxScale` | -0.0 |
| `BPFProgram` | -0.0 |
| `ManagedOOMMemoryPressureLimit` | -0.0 |
| `IODeviceLatencyTargetUSec` | -0.0 |
| `IPEgressFilterPath` | -0.0 |
| `MemoryZSwapMaxScale` | -0.0 |
| `RestrictNetworkInterfaces` | -0.0 |
| `StartupMemoryMax` | -0.0 |
| `ManagedOOMMemoryPressureDurationUSec` | -0.0 |
| **sum** | **24.6** |

## Inside context.Kill

What it shows and why it costs what it costs: [details/context.Kill.md](../details/context.Kill.md).

`context.Kill` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `KillMode` | 0.6 |
| `RestartKillSignal` | 0.6 |
| `FinalKillSignal` | 0.5 |
| `WatchdogSignal` | 0.5 |
| `KillSignal` | 0.5 |
| `SendSIGKILL` | 0.4 |
| `SendSIGHUP` | 0.4 |
| **sum** | **3.5** |

## Inside context.Exec

What it shows and why it costs what it costs: [details/context.Exec.md](../details/context.Exec.md).

`context.Exec` reduced to <field> vs reduced to an empty object. Values that are computed whether or not they are emitted (plain arguments rather than callbacks) are part of that baseline, so the rows can add up to less than the section's top-level cost.

| field | µs/unit |
|---|---:|
| `Limits` | 20.5 |
| `CapabilityBoundingSet` | 12.8 |
| `RootImagePolicy` | 5.0 |
| `MountImagePolicy` | 5.0 |
| `ExtensionImagePolicy` | 4.9 |
| `RestrictNamespaces` | 3.4 |
| `DelegateNamespaces` | 3.3 |
| `WorkingDirectory` | 2.7 |
| `ProtectHostname` | 2.5 |
| `StandardOutput` | 2.4 |
| `SystemCallErrorNumber` | 2.4 |
| `StandardInput` | 2.3 |
| `RestrictSUIDSGID` | 2.2 |
| `RestrictRealtime` | 2.2 |
| `StandardError` | 2.2 |
| `ProtectControlGroups` | 2.2 |
| `IOSchedulingClass` | 2.2 |
| `SyslogFacility` | 2.2 |
| `SyslogLevelPrefix` | 2.2 |
| `ProtectKernelLogs` | 2.2 |
| `RemoveIPC` | 2.1 |
| `ProtectClock` | 2.1 |
| `ProtectKernelTunables` | 2.1 |
| `MemoryDenyWriteExecute` | 2.1 |
| `PrivateUsers` | 2.1 |
| `SyslogLevel` | 2.1 |
| `LogLevelMax` | 2.1 |
| `UtmpMode` | 2.1 |
| `ProtectKernelModules` | 2.1 |
| `RuntimeDirectoryPreserve` | 2.1 |
| `LockPersonality` | 2.1 |
| `PrivateNetwork` | 2.0 |
| `OOMScoreAdjust` | 2.0 |
| `PrivateTmp` | 2.0 |
| `PrivateIPC` | 2.0 |
| `PrivatePIDs` | 2.0 |
| `KeyringMode` | 2.0 |
| `BPFDelegateCommands` | 2.0 |
| `MemoryTHP` | 2.0 |
| `Environment` | 2.0 |
| `PrivatePBF` | 2.0 |
| `NoNewPrivileges` | 2.0 |
| `ProtectSystem` | 2.0 |
| `IOSchedulingPriority` | 1.9 |
| `PrivateDevices` | 1.9 |
| `CPUSchedulingPolicy` | 1.9 |
| `ProtectHome` | 1.9 |
| `ProtectProc` | 1.9 |
| `BPFDelegateMaps` | 1.9 |
| `CPUSchedulingPriority` | 1.9 |
| `BPFDelegateAttachments` | 1.9 |
| `CoredumpFilter` | 1.9 |
| `IgnoreSIGPIPE` | 1.8 |
| `BPFDelegatePrograms` | 1.8 |
| `TimerSlackNSec` | 1.8 |
| `CPUSchedulingResetOnFork` | 1.8 |
| `Nice` | 1.8 |
| `RootEphemeral` | 1.8 |
| `ProcSubset` | 1.8 |
| `DynamicUser` | 1.8 |
| `UMask` | 1.7 |
| `MountAPIVFS` | 1.7 |
| `BindLogSockets` | 1.6 |
| `SetLoginEnvironment` | 0.1 |
| `BindReadOnlyPaths` | 0.1 |
| `RootHashSignature` | 0.1 |
| `RootMStack` | 0.1 |
| `SystemCallLog` | 0.1 |
| `RootImage` | 0.1 |
| `SystemCallFilter` | 0.1 |
| `SmackProcessLabel` | 0.1 |
| `Group` | 0.0 |
| `TTYReset` | 0.0 |
| `SystemCallArchitectures` | 0.0 |
| `IOUringFilter` | 0.0 |
| `UtmpIdentifier` | 0.0 |
| `NetworkNamespacePath` | 0.0 |
| `LoadCredentialEncrypted` | 0.0 |
| `LogFilterPatterns` | 0.0 |
| `SecureBits` | 0.0 |
| `RestrictFilesystems` | 0.0 |
| `Personality` | 0.0 |
| `RootDirectory` | 0.0 |
| `LogNamespace` | 0.0 |
| `AppArmorProfile` | 0.0 |
| `SetCredential` | 0.0 |
| `User` | 0.0 |
| `CPUAffinity` | 0.0 |
| `ReadWritePaths` | 0.0 |
| `ExecPaths` | 0.0 |
| `RootHashPath` | 0.0 |
| `LogsDirectory` | 0.0 |
| `UnsetEnvironment` | 0.0 |
| `ImportCredential` | 0.0 |
| `ConfigurationDirectory` | 0.0 |
| `CacheDirectory` | 0.0 |
| `RootVerity` | 0.0 |
| `RestrictAddressFamilies` | 0.0 |
| `MemoryKSM` | 0.0 |
| `TTYColumns` | 0.0 |
| `AmbientCapabilities` | 0.0 |
| `TimeoutCleanUSec` | 0.0 |
| `ReadOnlyPaths` | -0.0 |
| `TTYPath` | -0.0 |
| `NoExecPaths` | -0.0 |
| `StateDirectory` | -0.0 |
| `TemporaryFileSystem` | -0.0 |
| `LoadCredential` | -0.0 |
| `RootHash` | -0.0 |
| `EnvironmentFiles` | -0.0 |
| `ExtensionDirectories` | -0.0 |
| `SetCredentialEncrypted` | -0.0 |
| `StandardInputFileDescriptorName` | -0.0 |
| `MountFlags` | -0.0 |
| `TTYVHangup` | -0.0 |
| `StandardInputData` | -0.0 |
| `MountImages` | -0.0 |
| `LogExtraFields` | -0.0 |
| `NUMAPolicy` | -0.0 |
| `StandardErrorFileDescriptorName` | -0.0 |
| `RuntimeDirectory` | -0.0 |
| `SupplementaryGroups` | -0.0 |
| `IPCNamespacePath` | -0.0 |
| `PAMName` | -0.0 |
| `SELinuxContext` | -0.0 |
| `NUMAMask` | -0.0 |
| `TTYRows` | -0.0 |
| `TTYVTDisallocate` | -0.0 |
| `InaccessiblePaths` | -0.0 |
| `PassEnvironment` | -0.0 |
| `LogRateLimit` | -0.0 |
| `PrivateMounts` | -0.0 |
| `RootImageOptions` | -0.0 |
| `ExtensionImages` | -0.0 |
| `ExecSearchPath` | -0.0 |
| `SyslogIdentifier` | -0.1 |
| `StandardOutputFileDescriptorName` | -0.1 |
| `BindPaths` | -0.1 |
| `UserNamespacePath` | -0.1 |
| `RootHashSignaturePath` | -0.1 |
| **sum** | **168.2** |
