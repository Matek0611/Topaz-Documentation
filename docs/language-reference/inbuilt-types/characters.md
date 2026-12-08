---
icon: material/format-text-variant
tags:
    - Build-in Type
    - Language Reference
---

# Characters

## `Char`

An 8-bit character value. A quoted single ASCII character or a numeric literal from `#0` to `#127` is inferred as `Char`:

```topaz
var Letter: Char := 'A';
var Tab: Char := #9;
```

## `WideChar`

A 16-bit Unicode code unit, also available as `UnicodeChar`. Character literals above `127` are inferred as `WideChar`. Use `Integer` to obtain the numeric code.

```topaz
var Omega: WideChar := #$03A9;
PrintLine(Integer(Omega));
```

## Distinguish a code unit from text

`'A'` is a character literal, while `"A"` is a string with one code unit. Use characters for codes and delimiters. Use strings for names, labels, and Unicode characters that require more than one UTF-16 code unit.

```topaz
var Separator: Char := #58;
var Label: String := 'Status';
PrintLine(Label, Separator, ' ready');
PrintLine(Integer(Separator));
```

This displays `Status: ready` and the numeric value `58`. See [string escapes](../lexical-structure/strings.md) for representing Unicode values in text.

## Syntax

```bnf
<Character Type> ::= "Char" | "WideChar" | "UnicodeChar"
<Character Declaration> ::= "var" <Identifier> ":" <Character Type> [":=" <Character Literal>] ";"
```
