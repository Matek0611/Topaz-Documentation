---
tags:
    - Standard Library
    - Core Library
    - System
    - Development
---

# Operating-System Services

Use `Core.OS` for information about the host environment, command-line arguments, and process utilities. Use [`System`](system-object.md) for interpreter timing. File and path operations are covered under [Basic File Handling](../standard-input-and-output/files.md).

Use [Processes and System Information](processes.md) for the component APIs that manage child programs, capture their output, and report CPU and GPU capabilities.

| Task | `Core.OS` members |
|---|---|
| Inspect the runtime host | `OSName()`, `Arch()`, `Locale()` |
| Read environment or path settings | `Env(Name)`, `Cwd()`, `HomeDir()`, `TempDir()`, `ConfigDir()` |
| Inspect script invocation | `Arguments()`, `ScriptPath()` |
| Find or run a program | `Find(Name)`, `Execute(Exe, Args, Cwd)`, `Start(Exe, Args, Cwd)` |
| Integrate with the desktop shell | `OpenPath(Path)`, `Reveal(Path)` |

```topaz
use Core.OS(OSName, Arch, Cwd);

PrintLine(OSName(), ' / ', Arch());
PrintLine(Cwd());
```

The printed values describe the current process and environment. Keep an executable path and its argument array separate when launching a program. Do not assume that a tool installed on one host is present on another.

:::compatibility
{
  "Windows": [{"feature": "OpenPath and Reveal", "support": "full", "version": "Windows shell"}],
  "macOS": [{"feature": "OpenPath and Reveal", "support": "no", "version": "Returns false"}],
  "Linux": [{"feature": "OpenPath and Reveal", "support": "no", "version": "Returns false"}]
}
:::

The desktop shell functions are registered on all three hosts. A successful import does not mean the action is implemented. Check the Boolean result.

