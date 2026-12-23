---
description: The System object, which is available without an import.
tags:
    - Standard Library
    - Core Library
    - System
---

# `System` Module

`System` is always available. You do not need a `use` declaration. It gives you the clock, a way to pause, and a simple timer for measuring how long code takes.

## Choosing a clock

| You want to... | Use |
|---|---|
| Measure how long something took | `System.MonoTime()` |
| Time one section of code on this thread | `System.ResetMonoTimer()` and `System.CheckMonoTimer()` |
| Wait before continuing | `System.Sleep(Milliseconds)` |
| A rough, cheap millisecond counter | `System.Ticks()` |
| The current date and time of day | [`Core.DateTime`](../data-and-collections/date-time.md), not `System` |

Wall-clock time can jump when the user or the network changes the system clock. A monotonic clock only moves forward, so elapsed-time measurements stay correct.

## Members

### `System.Ticks`

```text
System.Ticks(): unsigned integer
```

Returns a tick count in milliseconds. The width of the unsigned result follows the runtime architecture, so a 32-bit build wraps sooner than a 64-bit one. Subtract two readings rather than interpreting one reading as a date.

### `System.Sleep`

```text
System.Sleep(Duration: Integer)
```

Pauses the **current thread** for `Duration` milliseconds. Other [tasks](../../../language-reference/concurrency/index.md) keep running. The scheduler can resume you later than requested, never meaningfully earlier.

### `System.MonoTime`

```text
System.MonoTime(): LongInteger
```

Returns a monotonic reading in **nanoseconds** on Windows, macOS and Linux. The starting point is arbitrary, so a single reading means nothing on its own. Subtract two readings to get a duration.

### `System.ResetMonoTimer`

```text
System.ResetMonoTimer()
```

Stores the current monotonic time as the start of the timer for the current thread. Every thread has its own timer.

### `System.CheckMonoTimer`

```text
System.CheckMonoTimer(): LongInteger
```

Returns the nanoseconds elapsed since the current thread last called `ResetMonoTimer`.

## Examples

### Measure elapsed time

```topaz
var Started := System.MonoTime();
System.Sleep(25);
var Elapsed := System.MonoTime() - Started;
PrintLine(Elapsed >= 25 * 1000000);
```

```text
true
```

### Convert nanoseconds for display

`MonoTime` counts nanoseconds. Divide to get a unit people read:

```topaz
var Elapsed: LongInteger := 2500000000;
PrintLine(Elapsed div 1000000, ' ms');
PrintLine(Elapsed div 1000000000, ' s');
```

```text
2500 ms
2 s
```

### Use the thread timer

The thread timer saves you from holding on to a start value:

```topaz
System.ResetMonoTimer();
System.Sleep(20);
PrintLine(System.CheckMonoTimer() >= 20 * 1000000);
```

```text
true
```

### Time a calculation

```topaz
function SumTo(N: Integer): LongInteger;
    var Total: LongInteger := 0;
    for var I in 1..N do
        Total := Total + I;
    exit Total;
end;

var Started := System.MonoTime();
var Total := SumTo(1000000);
var Elapsed := System.MonoTime() - Started;
PrintLine(Total);
PrintLine(Elapsed > 0);
```

```text
500000500000
true
```

## Cautions

- Readings are not timestamps. Do not store them, send them to another machine or compare them across hosts.
- The timer from `ResetMonoTimer` belongs to one thread. If several measurements on a thread overlap, keep explicit start values from `MonoTime` instead.
- `Sleep` blocks the calling thread. In a GUI program, long sleeps on the main thread freeze the window, so use a timer or an [asynchronous task](../../../language-reference/concurrency/index.md) instead.
- Exact timings vary with the machine and the load, so tests should check bounds (`>=`) rather than exact values.

## See also

- [Processes](processes.md)
- [Date and time](../data-and-collections/date-time.md)
- [Benchmarks and diagnostics](../diagnostics-and-development-tools/diagnostics.md)
