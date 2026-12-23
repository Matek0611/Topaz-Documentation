---
description: Sequences, structured text formats, calendar values and saved settings.
icon: material/database-outline
tags:
    - Standard Library
    - Core Library
---

# Data and Collections

This section covers data that a program keeps, reads and exchanges: sequences you can process step by step, structured text formats, calendar values and saved settings.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [Sequences](sequences.md) | Arrays and `Core.Streams` | Filter, map, sort and combine values, either at once or lazily. |
| [JSON](json.md) | `Core.Json` | Parse, build, query and write JSON documents. |
| [CSV](csv.md) | `Core.Csv` | Read and write delimited records over streams. |
| [Dates and times](date-time.md) | `Core.DateTime` | Work with dates, instants and durations. |
| [Storage](storage.md) | `Core.Storage` | Keep small preferences in a per-application file. |

## Choose a format

| You have | Use |
|---|---|
| Nested records from a web service or a configuration file | [JSON](json.md). |
| Rows and columns from a spreadsheet | [CSV](csv.md). |
| A few user preferences | [Storage](storage.md). |
| A large or growing collection | [Sequences](sequences.md), which pull values only when they are needed. |

```topaz
var Scores: array of Integer := [40, 95, 72, 88];

var Best := Scores.Filter(^function(S: Integer): Boolean; Result := S >= 80; end);
PrintLine(Best.Size());
PrintLine(Scores.Sorted()[0]);
```

```text
2
40
```

## See also

- [Arrays](../../../language-reference/inbuilt-types/arrays.md) and [maps](../../../language-reference/inbuilt-types/maps.md) in the language reference.
