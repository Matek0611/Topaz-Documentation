---
tags:
    - Standard Library
    - Core Library
    - System
    - Development
---

# `System` Module

`System` exposes interpreter utilities. Use a monotonic clock for elapsed time instead of using wall-clock timestamps, which can change when the system clock is adjusted.

| Member | Behavior |
|---|---|
| `System.Ticks()` | Returns a millisecond tick count. The unsigned result width follows the runtime architecture. |
| `System.Sleep(Duration)` | Pauses execution for a duration specified in milliseconds. |
| `System.MonoTime()` | Returns a signed 64-bit monotonic reading in nanoseconds on Windows, macOS, and Linux. Subtract two readings to measure elapsed time. |
| `System.ResetMonoTimer()` | Stores a fresh timer start for the current thread. |
| `System.CheckMonoTimer()` | Returns nanoseconds elapsed since that thread reset the timer. |

```topaz
var Started := System.MonoTime();
System.Sleep(10);
var Elapsed := System.MonoTime() - Started;
PrintLine(Elapsed div 1000000, ' ms');
```

The scheduler may resume execution later than requested, so the exact output varies. `MonoTime()` readings are not timestamps and should not be compared across hosts. Keep explicit start values if several measurements on one thread overlap.

