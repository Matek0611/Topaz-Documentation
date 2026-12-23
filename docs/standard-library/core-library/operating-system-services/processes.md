---
description: Core.OS.Process launches an executable with an argument array.
tags:
    - Standard Library
    - Core Library
---

# Processes and System Information

`Core.OS.Process` launches an executable with an argument array. Use `Process.Create(Executable)` to configure a launch, `Start()` to begin execution, and `Wait()` to obtain a `ProcessResult` with `ExitCode`, `Output`, and `ErrorOutput`. An executable that cannot be started is different from a child process that runs and returns a nonzero exit code.

## Process lifecycle

| Member | When to use it |
|---|---|
| `Process.Create(Executable)` | Create the process configuration without starting the child. |
| `Arguments` | Set the argument array before `Start()`. Pass arguments without adding shell quoting. |
| `WorkingDirectory`, `Environment` | Override the child's working directory or environment before it starts. |
| `Start()` | Start the configured executable. A failure to launch raises. |
| `Wait()` | Wait for the child to finish and collect its result. Inspect the exit code even if there is output. |
| `Close()` | Release the process component's resources, including after a launch failure. |

### Capture a child process result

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

### Edit an environment snapshot

```topaz
use Core.OS(Environment);

var First := Environment.Current().Snapshot();
First['TOPAZ_EXAMPLE_MODE'] := '';
var Second := First.Snapshot();
Second['TOPAZ_EXAMPLE_MODE'] := 'preview';
PrintLine(First.Contains('TOPAZ_EXAMPLE_MODE'));
PrintLine(First['TOPAZ_EXAMPLE_MODE'] = '');
PrintLine(Second['TOPAZ_EXAMPLE_MODE']);
```

The output is `true`, `true`, and `preview`. Editing the second snapshot does not edit the first or the current process environment. A missing key raises when indexed, so check `Contains` before reading a variable that might not exist.

## Inspect the host

`SystemInfo.Capture()` returns a snapshot with `Os`, `Architecture`, and `Cpu` information. For example, `Architecture.PointerBits` describes the current process and `Cpu.Topology.LogicalProcessorCount` describes the processors visible to it. `TryGetGpus()` and the per-device query methods expose an availability result. Check it before treating a missing metric as zero or an empty list as proof that no hardware exists.

## Platform compatibility

Process components use the native process APIs of each system.

:::compatibility
{
  "Windows": [
    {"feature": "Process components", "support": "full"}
  ],
  "macOS": [
    {"feature": "Process components", "support": "full"}
  ],
  "Linux": [
    {"feature": "Process components", "support": "full"}
  ]
}
:::
