---
description: Search, cut, match, encode and translate text.
icon: material/format-text
tags:
    - Standard Library
    - Core Library
---

# Text and Encoding

Strings in Topaz are plain values with no methods. This section holds the modules that work on them: searching and cutting text, matching patterns, converting between encodings and translating messages.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [String operations](text.md) | `Core.Text` | Measure, copy, search, trim, change case and split text into lines. |
| [Regular expressions](regular-expressions/index.md) | `Core.RegEx` | Test, search and replace text by pattern, and read capture groups. |
| [Base64, hex and escaping](base64-and-hex.md) | `Core.Encoding` | Convert text to Base64, hexadecimal, percent-encoded URL values and escaped HTML. |
| [Localization](localization.md) | `Core.Localization` | Load translation catalogs and look up translated messages. |

## Choose a tool

- **A fixed piece of text:** use `Find` and `Copy` from `Core.Text`. They are simpler and faster than a pattern.
- **A shape of text, such as a date or an e-mail address:** use [regular expressions](regular-expressions/index.md).
- **Text that must travel safely inside a URL, an HTML page or a binary channel:** use [`Core.Encoding`](base64-and-hex.md).
- **Text that users read in more than one language:** use [`Core.Localization`](localization.md).

## Example

```topaz
use Core.Text(Trim, Upper);
use Core.Encoding(Base64Encode, Base64Decode);

var Name := Trim('  topaz  ');
var Packed := Base64Encode(Upper(Name));
PrintLine(Packed);
PrintLine(Base64Decode(Packed));
```

```text
VE9QQVo=
TOPAZ
```

## See also

- [Strings](../../../language-reference/inbuilt-types/strings.md) in the language reference.
- [Characters](../../../language-reference/inbuilt-types/characters.md).
