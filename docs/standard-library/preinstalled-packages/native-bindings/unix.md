---
tags:
    - Standard Library
---

# Unix

`Unix` binds POSIX APIs for 64-bit Linux and macOS. Use it when you need direct access to file descriptors, native process IDs, or operating-system flags. Prefer [Core.OS](../../core-library/operating-system-services/index.md) and [file handling](../../core-library/files-streams-and-console/files.md) for portable application code.

| Modules | Purpose |
|---|---|
| `Unistd`, `Fcntl`, `Stat`, `Dirent` | File descriptors, file metadata, and directory traversal |
| `Wait`, `Signal`, `Pthread` | Child process status, signals, and native threads |
| `Socket`, `Poll` | Socket operations and descriptor readiness |
| `Mman`, `Dlfcn`, `Environ`, `Time`, `Types` | Memory mappings, dynamic loading, environment, clocks, and ABI types |

```topaz
use Unix.Unistd(getpid);

PrintLine(getpid());
```

On a supported system, this prints the current process ID. The value changes between runs. Use `Unix.Types` for native signatures instead of assuming the type widths. For kernel facilities specific to Linux, see [Linux](linux.md).
