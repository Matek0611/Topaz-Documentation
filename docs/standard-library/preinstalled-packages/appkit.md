---
tags:
    - Standard Library
---

# AppKit

Topaz `AppKit` is a package of application helpers, not Apple's AppKit framework. It does not require a desktop window for settings, event dispatch, or logging.

| Module | Use it to |
|---|---|
| `Events` | Register an argument-free handler with `Subscribe`, deliver optional text with `Publish`, and remove the handler with `Unsubscribe`. Read `LastPayload` during delivery. |
| `Settings` | Configure an application name and read or write preferences as text, integers, booleans, or lists. Check the Boolean result of writes. |
| `Log` | Filter messages with `SetLevel` and inspect recorded lines with `Count` and `Line`. For configurable sinks and structured fields, use [Core.Logging](../core-library/diagnostics.md). |
| `I18n` | Select or load a catalog and retrieve translated strings. `T` and `TN` accept default text for missing entries. |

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
