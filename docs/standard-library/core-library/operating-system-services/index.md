---
icon: material/cog-outline
tags:
    - Standard Library
    - Core Library
    - System
---

# Operating-System Services

Use `Core.OS` for information about the host environment, command-line arguments, and process utilities. Use [`System`](system-object.md) for interpreter timing. File and path operations are covered under [Basic File Handling](../files-streams-and-console/files.md).

Use [Processes and System Information](processes.md) for the component APIs that manage child programs, capture their output, and report CPU and GPU capabilities.

For desktop display scaling, see [GUI display scaling (DPI)](../graphical-user-interface/window.md#display-scaling-dpi). The `PPI` property belongs to `Core.GUI.Window`, not `Core.OS`.

| Task | `Core.OS` members |
|---|---|
| Inspect the runtime host | `OSName()`, `Arch()`, `Locale()`, `IsDarkMode()` |
| Read environment or path settings | `Env(Name)`, `Cwd()`, `HomeDir()`, `TempDir()`, `ConfigDir()` |
| Change process settings | `SetEnv(Name, Value)`, `SetCwd(Path)` |
| Inspect script invocation | `Arguments()`, `ScriptPath()`, `ExePath()` |
| Find or run a program | `Find(Name)`, `Execute(Exe, Args, Cwd)`, `Start(Exe, Args, Cwd)` |
| Inspect or stop an active child | `ReadOutput(Handle)`, `IsRunning(Handle)`, `ExitCode(Handle)`, `Kill(Handle)`, `Release(Handle)` |
| Integrate with the desktop shell | `OpenPath(Path)`, `Reveal(Path)` |
| Inspect the heap | `MemoryUsed()`, `Collect()` |

```topaz
use Core.OS(OSName, Arch, Cwd);

PrintLine(OSName(), ' / ', Arch());
PrintLine(Cwd());
```

The printed values describe the current process and environment. Keep an executable path and its argument array separate when launching a program. Do not assume that a tool installed on one host is present on another.

`SetEnv()` and `SetCwd()` return a Boolean and change process-wide settings. Relative file operations after `SetCwd()` will use the new directory. `ExePath()` identifies the interpreter executable rather than the script. `MemoryUsed()` reports the allocator's total allocated bytes, not total process memory. `Collect()` runs a full garbage collection and then reports the same heap statistic.

## Run a child process

Pass `''` for `Cwd` to inherit the current directory. These convenience functions merge standard error into standard output. Use the [`Process` component](processes.md) if you need separate streams.

| Function | Contract |
|---|---|
| `Execute(Exe, Args, Cwd): array of String` | Waits for the child and returns `[exitCode, output]`. A launch failure returns `['-1', errorMessage]`. A nonzero exit code from an actual child is distinct from a launch failure. |
| `Start(Exe, Args, Cwd): LongInteger` | Returns a handle, including `0`, or `-1` if startup fails. |
| `ReadOutput(Handle): String` | Drains available output since the previous read. Poll it while the child runs and read again after exit. |
| `IsRunning(Handle): Boolean` | Returns `false` after the child exits or when the handle is invalid. |
| `ExitCode(Handle): LongInteger` | Returns the exit status after completion, or `-1` for a running child or an invalid handle. |
| `Kill(Handle): Boolean` | Requests termination of a running child. Does not release the handle. |
| `Release(Handle): Boolean` | Releases the handle and terminates the child if it is still running. Read the exit status and remaining output first when you need them. |

:::compatibility
{
  "Windows": [
    {"feature": "OpenPath and Reveal", "support": "full", "version": "Windows shell"},
    {"feature": "IsDarkMode", "support": "full", "version": "Windows app theme preference"}
  ],
  "macOS": [
    {"feature": "OpenPath and Reveal", "support": "no", "version": "Returns false"},
    {"feature": "IsDarkMode", "support": "no", "version": "Returns false"}
  ],
  "Linux": [
    {"feature": "OpenPath and Reveal", "support": "no", "version": "Returns false"},
    {"feature": "IsDarkMode", "support": "no", "version": "Returns false"}
  ]
}
:::

These functions are registered on all three hosts. A successful import does not imply implementation. In particular, `false` from `IsDarkMode()` does not distinguish a light theme from an unavailable preference.

