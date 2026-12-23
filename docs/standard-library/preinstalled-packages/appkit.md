---
description: Topaz AppKit is a package of application helpers, not Apple's AppKit framework.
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

| Function | Contract |
|---|---|
| `Configure(Name)` | Selects the application whose settings are used. |
| `GetText(Key[, Default]): String`, `SetText(Key, Value): Boolean` | Read and write text. |
| `GetInt(Key, Default): Integer`, `SetInt(Key, Value): Boolean` | Read and write a whole number. |
| `GetBool(Key, Default): Boolean`, `SetBool(Key, Value): Boolean` | Read and write a Boolean. |
| `GetList(Key): array of String`, `SetList(Key, Items): Boolean` | Read and write a list. Empty items are skipped. |
| `FilePath(): String` | Returns the path of the settings file. |

## I18n: translate the interface

`I18n` keeps English text in the source and takes other languages from `<code>.po` files. It saves the chosen language with `Settings` and publishes a `language` event when it changes.

```topaz
use AppKit.I18n(T, TN, Fmt, Language);

PrintLine(Language());
PrintLine(T('app.open', 'Open'));
PrintLine(Fmt(TN('app.files', '{0} file', '{0} files', 3), '3'));
```

```text
en
Open
3 files
```

| Function | Contract |
|---|---|
| `Configure(Folder)` | Sets the folder with the catalogs. |
| `Init()` | Restores the saved language. The first time, uses the language of the operating system if there is a catalog for it. |
| `SetLanguage(Code): Boolean` | Switches the language. Returns `false` if the catalog can't be loaded. |
| `Language(): String` | Returns `en`, `custom` or the code of the catalog. |
| `T(Id, Default): String` | Translates a text. Returns the default when there is no translation or its placeholders differ. |
| `TN(Id, Singular, Plural, Count): String` | Translates a text that depends on a number. |
| `Fmt(Text[, A0, A1, A2]): String` | Replaces `{0}`, `{1}` and `{2}`. |
| `LoadCustom(Path): Boolean` | Loads and activates a translation from a `.po` or `.json` file. |
| `CustomPath()`, `CustomName()` | Return the file and the name of the custom translation. |
| `CatalogSize(): Integer` | Returns the number of entries in the active catalog. |

See [Core.Localization](../core-library/text-and-encoding/localization.md) for the catalog format.

## Log: inspect recent lines

`SetLevel(Level)` sets a threshold using `debug`, `info`, `warn`, or `error`. `Debug(Text)`, `Info(Text)`, `Warn(Text)` and `Fail(Text)` log at a fixed level, where `Fail` uses the error level. `Write(Level, Text)` takes the level as text. `Count()` reports the number of retained lines. `Line(Index)` uses a zero-based index and returns empty text when the index is outside the buffer. The buffer keeps at most 2,000 lines.

```topaz
use AppKit.Log(SetLevel, Info, Warn, Count);

SetLevel('warn');
Info('not retained');
Warn('retry scheduled');
PrintLine(Count());
```

The output is `1`. For stable structured fields rather than timestamped strings, use [Core.Logging](../core-library/diagnostics-and-development-tools/diagnostics.md).
