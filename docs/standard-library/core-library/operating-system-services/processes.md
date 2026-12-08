---
tags:
    - Standard Library
    - Core Library
---

# Processes and System Information

`Core.OS.Process` launches an executable with an argument array. Use `Process.Create(Executable)` to configure a launch, `Start()` to begin execution, and `Wait()` to obtain a `ProcessResult` with `ExitCode`, `Output`, and `ErrorOutput`. An executable that cannot be started is different from a child process that runs and returns a nonzero exit code.

```topaz
use Core.OS(Process, ExePath);
use Core.Text(Trim);

var Child := Process.Create(ExePath());
Child.Arguments := ['-c', 'PrintLine(6 * 7);'];
try
  Child.Start();
  var Finished := Child.Wait();
  PrintLine(Finished.ExitCode);
  PrintLine(Trim(Finished.Output));
finally
  Child.Close();
end;
```

The child prints `42` and exits with code `0` when `ExePath()` points to the command-line interpreter. Pass the executable and arguments as separate values rather than assembling a shell command. Use `WorkingDirectory` to specify where relative paths are resolved. `Environment.Current().Snapshot()` provides an independent environment to edit before assigning it to `Child.Environment`. Use `Contains` to distinguish a missing variable from one with an empty value.

## Inspect the host

`SystemInfo.Capture()` returns a snapshot with `Os`, `Architecture`, and `Cpu` information. For example, `Architecture.PointerBits` describes the current process and `Cpu.Topology.LogicalProcessorCount` describes the processors visible to it. `TryGetGpus()` and the per-device query methods expose an availability result. Check it before treating a missing metric as zero or an empty list as proof that no hardware exists.
