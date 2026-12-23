---
description: Core.Localization loads translation catalogs and looks up messages in them.
tags:
    - Standard Library
    - Core Library
---

# Localization

`Core.Localization` loads translation catalogs and looks up messages in them. It reads two formats: the gettext **PO** text format and a small **JSON** format. Both are loaded from a string, so you decide where the text comes from (a file, an embedded resource or the network).

```topaz
use Core.Localization(Load, Translate, Plural, Count, Language, Name, Release,
                      PlaceholdersMatch, Compare);
```

For the tooling side (extracting strings from a project and compiling catalogs), see [Localization tooling](../../../tools/localization.md).

## Concepts

- A **catalog** is one language's set of translations. `Load` returns an integer **handle** for it. Keep the handle while you look messages up, then call `Release`.
- A message is found by its **context** and its **id**. The id is normally the original, source-language text. The context separates two messages that share the same id but mean different things, such as the menu command "Open" and the status "Open". Use `''` for a message without a context.
- A **plural** message has several forms, and the catalog's plural rule chooses one from a number.

## Functions

### `Load`

```text
Load(Kind: String, Text: String): Integer
```

Parses `Text` and returns a handle.

| `Kind` | Format |
|---|---|
| `'po'` | gettext PO text. This is also the fallback for any other value. |
| `'json'` | JSON, described below. |

Text that cannot be understood gives an empty catalog, not an error. Check `Count` if you need to know that something was loaded.

### `Translate`

```text
Translate(Handle: Integer, Context: String, Id: String): String
```

Returns the first translation of the message. **A missing message returns an empty string**, so always provide a fallback:

```topaz
use Core.Localization(Load, Translate, Release);

var Catalog := Load('po', 'msgid "Save"' + #10 + 'msgstr "Zapisz"' + #10);
var Caption := Translate(Catalog, '', 'Save');
if Caption = '' then
    Caption := 'Save';
PrintLine(Caption);

var Missing := Translate(Catalog, '', 'Cancel');
if Missing = '' then
    Missing := 'Cancel';
PrintLine(Missing);
Release(Catalog);
```

```text
Zapisz
Cancel
```

### `Plural`

```text
Plural(Handle: Integer, Context: String, Id: String, Count: Integer): String
```

Returns the form selected by the catalog's plural rule for `Count`. When the rule yields a number outside the available forms, the last form is used. `Id` is the singular id (`msgid`) of the message.

### `Count`

```text
Count(Handle: Integer): Integer
```

Returns the number of messages in the catalog, or `-1` for a handle that is not valid (for example after `Release`).

### `Language` and `Name`

```text
Language(Handle: Integer): String
Name(Handle: Integer): String
```

Return the language code and the display name from the catalog header. Both are empty when the header does not give them.

### `Release`

```text
Release(Handle: Integer): Boolean
```

Frees the catalog. Returns `true` if the handle was valid and `false` otherwise, so releasing twice is harmless. Handles are reused, so do not use a handle after releasing it.

### `PlaceholdersMatch`

```text
PlaceholdersMatch(A: String, B: String): Boolean
```

Compares the **placeholders** of two strings and ignores their order. A placeholder is a printf-style marker such as `%s`, `%d`, `%5.2f`, or a name in braces such as `{name}`. A literal `%%` is not a placeholder.

Use it to check that a translator kept the markers: a translation that lost a `%d` would break at run time.

### `Compare`

```text
Compare(A: String, B: String): Integer
```

Compares two strings without regard to case and returns a negative number, zero or a positive number.

## The PO format

A PO file is a list of entries separated by blank lines. Lines starting with `#` are comments.

```text
msgid ""
msgstr ""
"Language: pl\n"
"X-Name: Polski\n"
"Plural-Forms: nplurals=3; plural=(n==1 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);\n"

msgid "Save"
msgstr "Zapisz"

msgctxt "menu"
msgid "Open"
msgstr "Otwórz"

msgid "%d file"
msgid_plural "%d files"
msgstr[0] "%d plik"
msgstr[1] "%d pliki"
msgstr[2] "%d plików"
```

The entry with an empty `msgid` is the **header**. These fields are used:

| Field | Meaning |
|---|---|
| `Language` | Value returned by `Language`. |
| `X-Name` or `Language-Name` | Value returned by `Name`. |
| `Plural-Forms` | `nplurals=N; plural=EXPRESSION;`. The expression decides the form index. |

The plural expression is the usual gettext C-style expression in `n`. It supports `+ - * / %`, comparisons, `==`, `!=`, `&&`, `||` and `? :`.

A string can be split over several quoted lines. The escapes `\n`, `\t`, `\r`, `\"` and `\\` are understood.

### Example

```topaz
use Core.Localization(Load, Translate, Plural, Count, Language, Name, Release);

const Po := 'msgid ""' + #10 + 'msgstr ""' + #10 +
  '"Language: pl\n"' + #10 +
  '"X-Name: Polski\n"' + #10 +
  '"Plural-Forms: nplurals=3; plural=(n==1 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);\n"' + #10 + #10 +
  'msgid "Save"' + #10 + 'msgstr "Zapisz"' + #10 + #10 +
  'msgctxt "menu"' + #10 + 'msgid "Open"' + #10 + 'msgstr "Otwórz"' + #10 + #10 +
  'msgid "%d file"' + #10 + 'msgid_plural "%d files"' + #10 +
  'msgstr[0] "%d plik"' + #10 + 'msgstr[1] "%d pliki"' + #10 + 'msgstr[2] "%d plików"' + #10;

var Catalog := Load('po', Po);
PrintLine(Language(Catalog), ' ', Name(Catalog), ' ', Count(Catalog));
PrintLine(Translate(Catalog, '', 'Save'));
PrintLine(Translate(Catalog, 'menu', 'Open'));
PrintLine('[', Translate(Catalog, '', 'Open'), ']');
for var N in [1, 2, 5, 22, 25] do
    PrintLine(N, ': ', Plural(Catalog, '', '%d file', N));
Release(Catalog);
```

```text
pl Polski 3
Zapisz
Otwórz
[]
1: %d plik
2: %d pliki
5: %d plików
22: %d pliki
25: %d plików
```

The message `Open` exists only with the context `menu`, so looking it up without a context returns an empty string.

## The JSON format

```json
{
  "language": "de",
  "name": "Deutsch",
  "plural": "n != 1",
  "strings": {
    "Save": "Speichern",
    "Item": ["Element", "Elemente"]
  }
}
```

- `strings` maps ids to a string, or to an array of plural forms.
- `language`, `name` and `plural` are optional.
- JSON messages have no context. Look them up with `''`.
- If there is no `strings` object, the top-level object itself is treated as the map of messages.

```topaz
use Core.Localization(Load, Translate, Plural, Release);

var Catalog := Load('json', '{"strings":{"Save":"Speichern","Item":["Element","Elemente"]}}');
PrintLine(Translate(Catalog, '', 'Save'));
PrintLine(Plural(Catalog, '', 'Item', 3));
Release(Catalog);
```

```text
Speichern
Elemente
```

## Check translations before shipping

```topaz
use Core.Localization(PlaceholdersMatch);

PrintLine(PlaceholdersMatch('%d of %s', '%s von %d'));   // same markers, any order
PrintLine(PlaceholdersMatch('Hello {name}', '{nam}'));   // a marker was misspelled
```

```text
true
false
```

## Cautions

- `Translate` returns `''` for a missing message. Treat that as "use the source text".
- The catalog table is process-wide. Always `Release` what you `Load`, ideally in a `finally` block, so handles do not pile up.
- Do not cache a handle across a `Release`. Handles are reused.

## See also

- [Localization tooling](../../../tools/localization.md)
- [Text functions](text.md)
- [AppKit](../../preinstalled-packages/appkit.md), whose `AppKit.I18n` module adds application-level catalog handling
