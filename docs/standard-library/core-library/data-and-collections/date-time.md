---
description: Work with dates, local clock time, time zones and durations.
tags:
    - Standard Library
    - Core Library
---

# Date and Time

Choose a calendar value for human dates and local clock readings. Choose an `Instant` and a `Duration` when measuring or exchanging elapsed time independently of a calendar representation.

## Constructors and units

| `Core.DateTime` type | Represents |
|---|---|
| `Date` | Calendar year, month, and day. `AddDays`, `AddMonths`, and `AddYears` perform calendar arithmetic. |
| `Time` | Time of day with nanosecond precision. |
| `DateTime` | Calendar date and time without an attached time zone. |
| `Instant` | A point represented by a nanosecond count. Subtracting another instant returns a `Duration`. |
| `Duration` | A nanosecond interval. |

## `Date` value type

### `Date.New(Year, Month, Day): Date` and `Date.Today(): Date`

Construct a calendar date from integral fields, or read the current local date. The supported years are `1` through `9999`. Invalid day and month combinations raise rather than normalize into another month.

### `Date.AddDays(Days): Date`

Return a new calendar date shifted by a signed day count. Calendar boundaries are handled automatically. For example, adding one day to February 29, 2024 returns March 1, 2024.

### `Date.AddMonths(Months, Clamp: Boolean): Date` and `Date.AddYears(Years, Clamp: Boolean): Date`

Shift by a signed number of calendar months or years. If the original day does not exist in the destination month, pass `true` to use the last valid day, or `false` to reject the operation.

## `Time` and `DateTime` value types

### `Time.New(Hour, Minute, Second, Nanosecond): Time`

Construct a time of day from integral fields. The final field is the fractional part of the second, measured in nanoseconds. `Time.Now()` gives the current local time without a date.

### `DateTime.New(Year, Month, Day, Hour, Minute, Second, Nanosecond): DateTime`

Construct a calendar date and time together. The overload `DateTime.New(Date, Time)` combines existing values. `DateTime.Now()` reads the local date and time. None of these forms attaches a time zone to the resulting value.

### `DateTime.Date: Date` and `DateTime.Time: Time`

Read-only properties for the calendar and clock parts. `DateTime.AddDays(Days)` returns a new value with the date shifted and the local clock fields preserved.

## `Instant` and `Duration` value types

### `Instant.New(Nanoseconds: LongInteger): Instant` and `Duration.New(Nanoseconds: LongInteger): Duration`

Construct an instant or interval from signed nanoseconds. `Nanoseconds(): LongInteger` returns the stored count. Do not pass a millisecond timestamp to either constructor without converting its units.

### `Instant.Add(Interval: Duration): Instant` and `Instant.Subtract(Other: Instant): Duration`

Add a duration to return a new instant. Subtract another instant to return the signed difference. `Duration` also supports adding and subtracting durations, returning another interval.

## Example: compare calendar and elapsed arithmetic

```topaz
use Core.DateTime(Date, Instant, Duration);

var LeapDay := Date.New(2024, 2, 29);
PrintLine(LeapDay.AddYears(1, true).Format('dd/MM/yyyy'));

var Start := Instant.New(1000000000);
var Finish := Start.Add(Duration.New(123));
PrintLine(Finish.Subtract(Start).Nanoseconds());
```

The output is `28/02/2025` and `123`. The `true` argument permits clamping the day to a valid date in the target year. `Format` on calendar values accepts patterns such as `yyyy-MM-dd` and `HH:mm:ss.SSS`. Invalid dates and unsupported patterns raise errors.

The module also exposes `Now`, `ISO`, `Format`, `Parse`, `Part`, `Add`, and `Offset` as functions. Those timestamp helpers use milliseconds, unlike the nanosecond-based `Instant` and `Duration` types. Use [System.MonoTime](../operating-system-services/system-object.md) for benchmarking elapsed execution time.

## Get the current time

| You need | Use | Result |
|---|---|---|
| Today's date | `Date.Today()` | A `Date` in local time. |
| The time of day | `Time.Now()` | A `Time` in local time. |
| Date and time together | `DateTime.Now()` | A `DateTime` in local time, with millisecond precision. |
| A timestamp to store or send | `Now()` | Milliseconds since 1970-01-01 UTC, as an integer. |
| A timestamp as text | `ISO(Now())` | UTC text such as `2026-12-15T20:43:07.500Z`. |
| A timestamp in your own pattern | `Format(Now(), 'yyyy-MM-dd', 'UTC')` | Text. The third argument is the time zone. |
| An `Instant` for measuring | `Instant.New(Now() * 1000000)` | Nanoseconds. `Instant` has no `Now()` of its own. |

```topaz
use Core.DateTime(Date, DateTime, Instant, Now, ISO);
use Core.Text(Length);

var Today := Date.Today();
PrintLine(Length(Today.ToString()));
PrintLine(Length(DateTime.Now().Format('yyyy-MM-dd HH:mm')));

var Started := Instant.New(Now() * 1000000);
var Later := Instant.New(Now() * 1000000);
PrintLine((Later - Started).Nanoseconds() >= 0);
PrintLine(Length(ISO(Now())));
```

```text
10
16
true
24
```

`PrintLine(Date.Today())` prints nothing, because calendar values have no text form of their own yet. Call `ToString()` for ISO text such as `2026-12-15`, or `Format(Pattern)` for your own layout.

Calendar values are local and carry no time zone. `Now()`, `ISO` and `Format(..., Zone)` work on UTC timestamps. To measure how long code takes, use [`System.MonoTime`](../operating-system-services/system-object.md), which a clock change cannot disturb.

## Format calendar values

Pass a pattern to the value's `Format` method. A `Date` cannot format time fields, and a `Time` cannot format date fields. Use `DateTime` if you need both.

| Pattern | Example | Notes |
|---|---|---|
| `yyyy-MM-dd` | `2024-02-29` | Month is uppercase `M`. |
| `EEE, d MMM yyyy` | `Thu, 29 Feb 2024` | Weekday and month names are English, independent of the host locale. |
| `HH:mm:ss.SSS` | `22:11:09.123` | Uses a 24-hour clock. Lowercase `m` is minutes. `S` truncates fractional seconds to the requested width. |
| `h:mm a` | `10:11 PM` | Uses a 12-hour clock with an AM or PM marker. |

```topaz
use Core.DateTime(DateTime);

var Moment := DateTime.New(2026, 12, 1, 22, 11, 9, 123456789);
PrintLine(Moment.Format('HH:mm:ss.SSS'));
PrintLine(Moment.Format('h:mm a'));
```

The output is `22:11:09.123` followed by `10:11 PM`. Formatting does not change `Moment` or add time-zone information.
