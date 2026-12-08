---
tags:
    - Standard Library
    - Core Library
---

# Localization

`Core.Localization` loads a gettext PO catalog or a supported JSON catalog from text. Use `Load('po', Text)` or `Load('json', Text)` and keep the returned handle while looking up messages. `Translate(Handle, Context, Id)` retrieves the first translation. `Plural(Handle, Context, Id, Count)` selects a form according to the catalog. `Release(Handle)` frees the catalog.

```topaz
use Core.Localization(Load, Translate, Release);

var Catalog := Load('po', 'msgid "Save"' + #10 + 'msgstr "Guardar"' + #10);
try
  var Caption := Translate(Catalog, '', 'Save');
  if Caption = '' then
    Caption := 'Save';
  PrintLine(Caption);
finally
  Release(Catalog);
end;
```

The result is `Guardar`. Pass an empty context for an unscoped message. A missing translation returns empty text, so provide a source-language fallback when empty output would be inappropriate.

`Count`, `Language`, and `Name` expose catalog metadata. Use `PlaceholdersMatch` and `Compare` to check placeholders or compare catalogs before shipping them. The bundled `AppKit.I18n` module adds application-level catalog handling.
