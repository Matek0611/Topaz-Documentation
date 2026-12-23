---
description: Signed integer types, their widths and ranges.
icon: material/numeric-negative-1
tags:
    - Build-in Type
    - Language Reference
---

# Signed Integers

Signed integer types are available at several widths.

## `TinyInteger`

The 8-bit signed integer type (`-128` through `127`).

## `SmallInteger`

The 16-bit signed integer type (`-32768` through `32767`).

## `Integer`

The 32-bit signed integer type (`-2147483648` through `2147483647`).

## `LongInteger`

The 64-bit signed integer type (`-9223372036854775808` through `9223372036854775807`).

```topaz
var A: TinyInteger := 12;
var B: SmallInteger := 300;
var C: Integer := 100000;
var D: LongInteger := 5000000000;
```

The lexer treats the minus sign as a unary operator, not part of the literal. See [Literals](../lexical-structure/literals.md) for how positive literals are typed. Use an explicit destination type when a particular storage width matters.

## Widen before calculating a large result

Use `Integer` for quantities that stay in the signed 32-bit range. Use `LongInteger` for totals that can exceed that range. Convert an operand before calculating so the operation itself has a wide operand rather than relying on the type of the destination.

```topaz
var DailyCount: Integer := 1_500_000_000;
var Days: Integer := 2;
var Total: LongInteger := LongInteger(DailyCount) * Days;
PrintLine(Total);
```

The result is `3000000000`, which exceeds the largest `Integer`. Choose `TinyInteger` or `SmallInteger` when the width is required by a data layout or native interface, not simply because the current value is small.

## Overflow wraps around

Arithmetic on a fixed-width integer never raises an error when the result does not fit. It wraps around, like a counter that rolls over. Widen an operand first when a result can be large.

```topaz
var Small: TinyInteger := 127;
Small := Small + 1;
PrintLine(Small);

var Count: Integer := 2147483647;
Count := Count + 1;
PrintLine(Count);
```

```text
-128
-2147483648
```

## Division and remainder

`div` is integer division and truncates toward zero. `mod` takes the sign of the left operand. The `/` operator always divides as floating point. Dividing an integer by zero raises an error.

```topaz
PrintLine(7 div 2);
PrintLine(-7 div 2);
PrintLine(7 mod 3);
PrintLine(-7 mod 3);
PrintLine(7 / 2);
PrintLine(6 / 3);
try
  PrintLine(1 div 0);
except
  PrintLine('integer division by zero raises');
end;
```

```text
3
-3
1
-1
3.5
2
integer division by zero raises
```

## Convert between types

Converting to a narrower type keeps the low bits, so an out-of-range value wraps instead of failing. Converting text that is not a number gives `0`. Check text input before you convert it.

```topaz
PrintLine(Integer(3.9));
PrintLine(Integer(-3.9));
PrintLine(Integer('42'));
PrintLine(Integer('abc'));
PrintLine(TinyInteger(300));
```

```text
3
-3
42
0
44
```

The fraction of a floating point value is dropped, not rounded. Use `Floor`, `Ceiling` or `Truncate` from [`Core.Math`](../../standard-library/core-library/math-and-computing/math-functions.md) when you need a specific rounding rule.

## Literal forms

```topaz
PrintLine(255);
PrintLine($FF);
PrintLine(%1010);
PrintLine(1_000_000);
```

```text
255
255
10
1000000
```

A `$` prefix writes hexadecimal, `%` writes binary, and underscores group digits.

## Syntax

```bnf
<Signed Integer Type> ::= "TinyInteger" | "SmallInteger" | "Integer" | "LongInteger"
<Signed Integer Declaration> ::= "var" <Identifier> ":" <Signed Integer Type> [":=" <Integer Literal>] ";"
```
