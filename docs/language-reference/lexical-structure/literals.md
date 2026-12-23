---
description: How to write integer, floating-point, text, array and map values in source code.
icon: material/text-recognition
tags:
    - Lexical Structure
    - Language Reference
---

# Literals

## Integers

Integers may be decimal, binary, octal, or hexadecimal. Hexadecimal literals start with `$`, binary literals start with `%`, and octal literals start with `&`.

```topaz
var Decimal := 1_000_000;
var Hex := $FF;
var Binary := %1010;
var Octal := &17;
```

Use single underscores between digits as separators. Do not place one next to the base prefix, at the end, or next to another underscore. The minus sign is a separate unary operator. Nonnegative values through `2147483647` are `Integer`. Larger values through `9223372036854775807` are `LongInteger`. For values above the signed 64-bit maximum, use the string conversion described in [Unsigned Integers](../inbuilt-types/unsigned-integers.md).

## Floats

Floating-point literals use a decimal point or exponent:

```topaz
var Pi := 3.14159;
var Exponent := 4e5;
```

Write a leading zero for values less than one, such as `0.25`. The decimal separator in source is a period regardless of your locale. Two consecutive periods have a different meaning in [counted loops](../inbuilt-types/ranges.md).

## Characters

Character literals use `#` followed by an integer code in the range `0..65535`. A single UTF-16 code unit in apostrophes also produces a character literal:

```topaz
var Tab := #9;
var Letter := 'A';
var Omega := #$03A9;
```

## Strings

Ordinary strings use apostrophes and have no quote escape. Use an enhanced string for text containing apostrophes:

```topaz
var Text := 'Hello';
var Quote := "It's";
```

Enhanced strings use double quotes and support `${...}` interpolation:

```topaz
var Name := 'Jan';
var Greeting := "Hello, ${Name}!";
```

## Other literals

- `true` and `false` are Boolean literals.
- `nil` is the null pointer literal.
- `[...]` creates an array/list literal.
- `#[Key: Value]` creates a map literal.

The delimiters distinguish a positional collection from a key-based collection. In this example, the array lookup returns `30` and the map lookup returns `10`.

```topaz
var Delays := [10, 30, 60];
var Limits := #['retry': 10, 'timeout': 60];
PrintLine(Delays[1]);
PrintLine(Limits['retry']);
```

## Syntax

```bnf
<Integer Literal> ::= <Decimal Integer> | "$" <Hexadecimal Integer> | "%" <Binary Integer> | "&" <Octal Integer>
<Float Literal> ::= <Digit>+ "." <Digit>+ [<Exponent>] | <Digit>+ <Exponent>
<Exponent> ::= ("e" | "E") ["+" | "-"] <Digit>+
<Character Literal> ::= "#" <Integer Literal> | "'" <Single UTF-16 Code Unit> "'"
<String Literal> ::= "'" {<Non-Apostrophe Character>} "'"
<Enhanced String Literal> ::= '"' {<Text> | <Escape> | "${" <Expression> "}"} '"'
<Collection Literal> ::= "[" [<Expression> ["," <Expression>]*] "]" | "#[" [<Expression> ":" <Expression> ["," <Expression> ":" <Expression>]*] "]"
<Literal> ::= <Integer Literal> | <Float Literal> | <Character Literal> | <String Literal> | <Enhanced String Literal> | <Collection Literal> | "true" | "false" | "nil"
```
