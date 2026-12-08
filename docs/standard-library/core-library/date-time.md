---
tags:
    - Standard Library
    - Core Library
---

# Date and Time

Choose a calendar value for human dates and local clock readings. Choose an `Instant` and a `Duration` when measuring or exchanging elapsed time independently of a calendar representation.

| `Core.DateTime` type | Represents |
|---|---|
| `Date` | Calendar year, month, and day. `AddDays`, `AddMonths`, and `AddYears` perform calendar arithmetic. |
| `Time` | Time of day with nanosecond precision. |
| `DateTime` | Calendar date and time without an attached time zone. |
| `Instant` | A point represented by a nanosecond count. Subtracting another instant returns a `Duration`. |
| `Duration` | A nanosecond interval. |

```topaz
use Core.DateTime(Date, Instant, Duration);

var LeapDay := Date.New(2024, 2, 29);
PrintLine(LeapDay.AddYears(1, true).Format('dd/MM/yyyy'));

var Start := Instant.New(1000000000);
var Finish := Start.Add(Duration.New(123));
PrintLine(Finish.Subtract(Start).Nanoseconds());
```

The output is `28/02/2025` and `123`. The `true` argument permits clamping the day to a valid date in the target year. `Format` on calendar values accepts patterns such as `yyyy-MM-dd` and `HH:mm:ss.SSS`. Invalid dates and unsupported patterns raise errors.

The module also exposes `Now`, `ISO`, `Format`, `Parse`, `Part`, `Add`, and `Offset` as functions. Those timestamp helpers use milliseconds, unlike the nanosecond-based `Instant` and `Duration` types. Use [System.MonoTime](operating-system-services/system-object.md) for benchmarking elapsed execution time.
