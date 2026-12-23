---
description: Core.Encoding converts text to and from Base64, hexadecimal, percent-encoded URL values, and escaped HTML.
tags:
    - Standard Library
    - Core Library
    - Networking
---

# Text Encodings and Escaping

`Core.Encoding` converts text to and from Base64, hexadecimal, percent-encoded URL values, and escaped HTML. Every function takes a `String` and returns a `String`.

## Base64 and hexadecimal

| Function | Contract |
|---|---|
| `Base64Encode(Text)` | Represents the UTF-8 bytes of the input as Base64 text. |
| `Base64Decode(Text)` | Decodes Base64 and interprets the bytes as UTF-8. A decoder error can produce an empty string, which is also the result for empty input. |
| `HexEncode(Text)` | Emits two lowercase hexadecimal digits per UTF-8 byte. |
| `HexDecode(Text)` | Reads hexadecimal pairs and interprets the result as UTF-8. An invalid pair yields an empty string. A final unpaired character is ignored. |

These are not binary buffer APIs. Use streams with [`Bytes`](../math-and-computing/bytes-and-decimal.md) for arbitrary binary data. Do not use the decoders as validators for untrusted input.

```topaz
use Core.Encoding(Base64Encode, Base64Decode, HexEncode);

var Encoded := Base64Encode('Topaz');
PrintLine(Encoded);
PrintLine(Base64Decode(Encoded));
PrintLine(HexEncode('Topaz'));
```

The example prints `VG9wYXo=`, then `Topaz`, then `546f70617a`. Use Base64 to carry text through a field that needs ASCII. Base64 is reversible and provides no confidentiality. `Core.Encoding` does not export Base32 or Base85.

## URL values

`UrlEncode(Text)` leaves ASCII letters, digits, `-`, `_`, `.`, and `~` unchanged. It replaces each other UTF-8 byte with `%HH`, including spaces as `%20`. Encode individual path segments or query values, not the complete URL. Encoding the entire URL would also escape separators such as `/`, `?`, and `&`.

`UrlDecode(Text)` decodes percent escapes and treats a literal `+` as a space. Encode a literal plus as `%2B` for a round trip. Incomplete or unrecognized percent escapes do not produce a validation error.

```topaz
use Core.Encoding(UrlEncode, UrlDecode);

var Encoded := UrlEncode('Łuków + centrum');
PrintLine(Encoded);
PrintLine(UrlDecode(Encoded));
```

```text
%C5%81uk%C3%B3w%20%2B%20centrum
Łuków + centrum
```

## HTML text

`HtmlEscape(Text)` replaces `&`, `<`, `>`, double quotes, and apostrophes with `&amp;`, `&lt;`, `&gt;`, `&quot;`, and `&#39;` respectively. Use it when inserting plain text into HTML, not as a sanitizer for an HTML document or as an encoder for JavaScript, CSS, or URL values.

`HtmlUnescape(Text)` reverses those five spellings. It is not a general entity decoder and leaves entities such as `&nbsp;` and `&#x41;` unchanged. It decodes `&amp;` last, so `&amp;lt;` becomes `&lt;`, not `<`, in a single call.

```topaz
use Core.Encoding(HtmlEscape, HtmlUnescape);

var LabelText := HtmlEscape('Zofia & Jan <Siedlce>');
PrintLine(LabelText);
PrintLine(HtmlUnescape(LabelText));
```

The output is `Zofia &amp; Jan &lt;Siedlce&gt;` followed by `Zofia & Jan <Siedlce>`.