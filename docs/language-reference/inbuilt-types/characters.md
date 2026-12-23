---
description: Character types, literals and conversions.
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

## Character codes

`Integer(c)` gives the code of a character, and `Char(n)` or `WideChar(n)` builds one from a code. Arithmetic with an integer works on the code and gives an integer, so convert back to get a character.

```topaz
var Letter: Char := 'A';

PrintLine(Integer(Letter));
PrintLine(Letter + 1);
PrintLine(Char(Integer(Letter) + 1));
PrintLine(Letter < 'B');
PrintLine(WideChar(960));
```

```text
65
66
B
true
π
```

## Read the characters of a string

A string cannot be indexed with `[]` and a `for` loop does not walk its characters. Use `Core.Text.CharCode(Text, Index)` to read the UTF-16 code unit at a zero-based index and `FromCharCode(Code)` to turn a code back into a string.

```topaz
use Core.Text(CharCode, FromCharCode, Length);

const Word := 'abc';
var Shouted := '';
for var I in 0..Length(Word) - 1 do
  Shouted := Shouted + FromCharCode(CharCode(Word, I) - 32);
PrintLine(Shouted);
PrintLine(CharCode('Z', 0) - CharCode('A', 0));
```

```text
ABC
25
```

`CharCode` returns `-1` for an index outside the string. A character outside the Basic Multilingual Plane, such as an emoji, takes two code units.

## Join characters into text

```topaz
PrintLine(#65 + #66);
PrintLine('x' * 3);
PrintLine(String(Char(72)) + 'i');
```

```text
AB
xxx
Hi
```

## Syntax

```bnf
<Character Type> ::= "Char" | "WideChar" | "UnicodeChar"
<Character Declaration> ::= "var" <Identifier> ":" <Character Type> [":=" <Character Literal>] ";"
```
