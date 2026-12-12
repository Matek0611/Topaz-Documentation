---
tags:
    - Standard Library
---

# StdC

`StdC` exposes native C libraries on 64-bit builds. Use it to match the types and calling conventions of an existing C interface. Prefer Topaz math, text, or stream APIs when you do not need to cross that boundary.

| Modules | Purpose |
|---|---|
| `Types` | C-compatible aliases for native declarations |
| `Math`, `Ctype` | C math and character classification |
| `Memory`, `StdLib`, `Strings`, `Text` | Memory allocation, native strings, and text conversion |
| `Stdio`, `Time` | C standard I/O and time routines |

```topaz
use StdC.Math(sqrt);

PrintLine(sqrt(81.0) = 9.0);
```

The comparison prints `true` if the C math function is available. The library selected by the module differs by platform. Release C allocations with the matching C deallocator, and do not treat a pointer as a managed Topaz string.
