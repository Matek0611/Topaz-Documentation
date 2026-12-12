---
icon: material/text-long
tags:
    - Build-in Type
    - Language Reference
---

# Strings

`String` is mapped to Unicode string storage in the current runtime. Lower-level string types are available for source compatibility and native APIs.

```topaz
var Text: String := 'Hello';
var Universal: UnicodeString := 'World';
```

For quoted text, escapes, and interpolation, see [String literals](../lexical-structure/strings.md).

## `AnsiString`

A byte-oriented string interpreted using a code page.

## `WideString`

A wide-character string type distinct from `UnicodeString`.

## `RawByteString`

A raw byte-oriented string representation.

## `UnicodeString`

A UTF-16 string. `String` is an alias for this type.

## C-Type Strings

### `CString`

A narrow C-compatible string pointer.

### `CWideString`

A wide C-compatible string pointer.

## Choose a type at the interface

Use `String` for ordinary text, including user-facing messages and values interpolated into enhanced strings. The `UnicodeString` spelling is useful when the storage representation matters to a declaration. Use `RawByteString` only when an interface expects bytes rather than decoded text.

```topaz
function DisplayName(First: String, Last: String): String;
  exit "${First} ${Last}";
end;

var Heading: UnicodeString := DisplayName('Zofia', 'Wiśniewska');
PrintLine(Heading);
```

The function prints `Zofia Wiśniewska`. There is no conversion step between `String` and `UnicodeString` because they name the same representation. When a native function expects a `CString` or `CWideString`, check its actual encoding and lifetime requirements. A pointer to terminated native text is not a managed Topaz string value.

## Syntax

```bnf
<String Type> ::= "String" | "AnsiString" | "WideString" | "RawByteString" | "UnicodeString" | "CString" | "CWideString"
<String Declaration> ::= "var" <Identifier> ":" <String Type> [":=" <String Literal> | <Enhanced String Literal>] ";"
```

