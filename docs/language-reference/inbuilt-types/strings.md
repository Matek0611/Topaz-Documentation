---
description: String types and how Topaz stores and converts text.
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

## What you can do with a string

A string has no methods. Use operators for the basics and the [`Core.Text`](../../standard-library/core-library/text-and-encoding/text.md) functions for the rest.

| Task | How |
|---|---|
| Join | `A + B` |
| Repeat | `Text * 3` |
| Compare | `=`, `<>`, `<`, `>`. The comparison is by code, so it is case sensitive and `'a' < 'B'` is `false`. |
| Contains a substring | `'lo' in Text` |
| Interpolate | `"Hi ${Name}"`. Only double-quoted strings interpolate. |
| Length, slice, search, case, trim | `Length`, `Copy`, `Find`, `Upper`, `Lower`, `Trim` from `Core.Text` |
| Replace or match a pattern | `Core.RegEx.Replace`, `Core.RegEx.Match` |

```topaz
var Greeting := 'Hello, World';

PrintLine(Greeting * 2);
PrintLine('World' in Greeting);
PrintLine('x' in Greeting);
PrintLine('apple' < 'banana');
PrintLine('a' < 'B');
PrintLine('abc' = 'ABC');
```

```text
Hello, WorldHello, World
true
false
true
false
false
```

```topaz
use Core.Text(Length, Copy, Find, Upper, Lower, Trim, Insert, Delete);

var Text := Trim('  Hello, World  ');
PrintLine(Length(Text));
PrintLine(Upper(Text));
PrintLine(Lower(Text));
PrintLine(Copy(Text, 0, 5));
PrintLine(Find(Text, 'World', 0));
PrintLine(Find(Text, 'xyz', 0));
PrintLine(Insert(Text, 5, '!!'));
PrintLine(Delete(Text, 5, 7));
```

```text
12
HELLO, WORLD
hello, world
Hello
7
-1
Hello!!, World
Hello
```

Offsets are zero-based and count UTF-16 code units, so `Length('😀')` is `2`.

## Single-quoted and double-quoted strings

Single-quoted strings are literal: there are no escapes and no interpolation. Double-quoted strings understand backslash escapes and `${...}` interpolation.

```topaz
var Name := 'Zażółć';

PrintLine('no ${interpolation} or \n here');
PrintLine("Hi ${Name}! 1 + 2 = ${1 + 2}");
PrintLine("line one\nline two");
PrintLine("say \"hi\"");
```

```text
no ${interpolation} or \n here
Hi Zażółć! 1 + 2 = 3
line one
line two
say "hi"
```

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

