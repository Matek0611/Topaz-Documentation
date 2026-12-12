---
icon: material/application-cog-outline
tags:
    - Standard Library
---

# AppKit

Topaz `AppKit` is a package of application helpers, not Apple's AppKit framework. It does not require a desktop window for settings, event dispatch, or logging.

| Module | Use it to |
|---|---|
| `Events` | Register an argument-free handler with `Subscribe`, deliver optional text with `Publish`, and remove the handler with `Unsubscribe`. Read `LastPayload` during delivery. |
| `Settings` | Configure an application name and read or write preferences as text, integers, booleans, or lists. Check the Boolean result of writes. |
| `Log` | Filter messages with `SetLevel` and inspect recorded lines with `Count` and `Line`. For configurable sinks and structured fields, use [Core.Logging](../core-library/diagnostics-and-development-tools/diagnostics.md). |
| `I18n` | Select or load a catalog and retrieve translated strings. `T` and `TN` accept default text for missing entries. |

## Events: publish and remove a subscription

```topaz
use AppKit.Events(Subscribe, Publish, LastPayload, Unsubscribe);

var Token := Subscribe('document.saved', ^function();
  PrintLine(LastPayload());
end);
try
  Publish('document.saved', 'report.txt');
finally
  Unsubscribe(Token);
end;
```

The handler prints `report.txt`. Keep the subscription token so you can unregister the handler when its owner is no longer active.

| Function | Contract |
|---|---|
| `Subscribe(Name, Handler): Integer` | Registers a function without parameters and returns a token. |
| `Publish(Name, Payload)` | Calls the handlers registered for that name. Omit the payload to send empty text. |
| `LastPayload(): String` | Returns the text during delivery. Outside event delivery it returns empty text. |
| `Unsubscribe(Token): Boolean` | Removes the subscription and returns `false` for an unknown token. |

## Settings: choose defaults and handle failed writes

`Configure(Name)` selects the application store for subsequent operations in the module. Use a stable application name. `GetInt(Key, Default)` returns the supplied default for missing, malformed, or out-of-range values. `GetBool(Key, Default)` recognizes `true` and `false`. The setter functions return a Boolean that reports whether saving succeeded.

Use [Core.Storage](../core-library/data-and-collections/storage.md) when you need to address several application identifiers explicitly. Neither API is a credential store.

## Log: inspect recent lines

`SetLevel(Level)` sets a threshold using `debug`, `info`, `warn`, or `error`. `Warn(Text)` logs at warning level and `Fail(Text)` uses the error level. `Count()` reports the number of retained lines. `Line(Index)` uses a zero-based index and returns empty text when the index is outside the buffer. The buffer keeps at most 2,000 lines.

```topaz
use AppKit.Log(SetLevel, Info, Warn, Count);

SetLevel('warn');
Info('not retained');
Warn('retry scheduled');
PrintLine(Count());
```

The output is `1`. For stable structured fields rather than timestamped strings, use [Core.Logging](../core-library/diagnostics-and-development-tools/diagnostics.md).
