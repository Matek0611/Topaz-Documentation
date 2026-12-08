---
tags:
    - Standard Library
    - Core Library
---

# Assertions, Logs, and Reflection

Use `Core.Diagnostics.Assert`, `AssertTrue`, or `AssertFalse` to check an invariant. On failure, the assertion raises a catchable Topaz exception with the supplied message. For expected conditions such as a missing optional preference, use ordinary control flow.

## Capture application logs

`Core.Logging.Logger` routes records to sinks. Configure `MinimumLevel` to suppress quieter records and add a sink before logging. Use `WithField` to attach context to a child logger, `LogFields` to add fields on one record, or `Redact` to configure redaction by field name. Avoid placing private values in free-form messages.

```topaz
use Core.Logging(Logger, MemorySink);
use Core.Diagnostics(AssertTrue);

var Capture := MemorySink();
var Log := Logger();
Log.AddSink(Capture);
Log.MinimumLevel := 'Warn';
Log.Info('Not recorded');
Log.Warn('Retry required');

AssertTrue(Capture.Count = 1, 'Only warnings and above should be logged.');
PrintLine(Capture.Count);
```

The output is `1`. A memory sink is useful in tests because it lets you inspect records without writing a file. A JSON formatter is available when another tool needs to consume structured output.

## Inspect declarations and values

`Core.Reflection` provides `TypeName` and `SameType` for types, `EnumNames` and `EnumParse` for enums, and `GetAttributes`, `AttributeCount`, and `AttributeValue` for custom metadata. Component APIs include `GetPropertyNames`, `GetPropertyType`, `GetPropertyValue`, `SetPropertyValue`, and `GetEventNames`. A property accessed through reflection still runs its getter or setter. Use direct member access when the property name is known in source.
