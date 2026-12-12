---
tags:
    - Standard Library
---

# Windows

`Windows` exposes Win32 calls and Topaz wrappers for Windows-specific behavior. For example, use `SystemApi` to query system details through Win32. Prefer [Core.OS](../../core-library/operating-system-services/index.md) when the same code should run outside Windows.

| Modules | Purpose |
|---|---|
| `Kernel32`, `Files`, `SystemApi` | Files, environment, system queries, and other base services |
| `User32`, `Gdi32` | Windows, messages, and drawing |
| `Advapi32`, `Shell32` | Registry and shell integration |
| `Ws2_32`, `Types` | Winsock and native types |

```topaz
use Windows.SystemApi(ProcessorCount);

PrintLine(ProcessorCount() > 0);
```

On a supported host, the comparison prints `true`. The wrapper counts logical processors across processor groups. Use `Windows.Types` for Win32 structures and pass them with `ref` when required by the binding. The package is partly tested on Windows x64.
