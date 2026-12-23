---
description: Unsigned integer types, their widths and ranges.
icon: material/numeric
tags:
    - Build-in Type
    - Language Reference
---

# Unsigned Integers

Unsigned integer types are available at several widths.

## `TinyNatural`

The 8-bit unsigned integer type (`0` through `255`).

## `SmallNatural`

The 16-bit unsigned integer type (`0` through `65535`).

## `Natural`

The 32-bit unsigned integer type (`0` through `4294967295`).

## `LongNatural`

The 64-bit unsigned integer type (`0` through `18446744073709551615`).

```topaz
var A: TinyNatural := 255;
var B: SmallNatural := 60000;
var C: Natural := 4000000000;
var D: LongNatural := 10000000000;
```

Hexadecimal, binary, and octal literals can also initialize unsigned types. In the current interpreter, bare integer literals above the signed 64-bit maximum do not reliably preserve their value. Convert a decimal string for values in that part of the `LongNatural` range:

```topaz
var Maximum := LongNatural('18446744073709551615');
PrintLine(Maximum);
```

## Work with a fixed-width bit field

An unsigned type is a good fit for flags and measurements that cannot be negative. Choose the width from the format or interface you are working with. This example reads the upper byte of a 16-bit value with a right shift.

```topaz
var Header: SmallNatural := $ABCD;
var UpperByte: TinyNatural := Header shr 8;
PrintLine(UpperByte);
```

The upper byte is `$AB`, so the output is `171`. Check parsed input before narrowing it if out-of-range values should be rejected by your application. See [Bitwise](../operations/bitwise.md) for masks and shifts.

## Underflow wraps around

Subtracting past zero does not raise an error. The value wraps to the top of the range:

```topaz
var Remaining: Natural := 5;
Remaining := Remaining - 6;
PrintLine(Remaining);
```

```text
4294967295
```

Compare before you subtract when the left side may be smaller:

```topaz
var Available: Natural := 5;
var Wanted: Natural := 6;
if Wanted > Available then
  PrintLine('not enough')
else
  PrintLine(Available - Wanted);
```

```text
not enough
```

## Shifts and masks

```topaz
PrintLine(1 shl 10);
PrintLine(256 shr 4);
PrintLine(6 and 3);
PrintLine(6 or 3);
PrintLine(6 xor 3);
```

```text
1024
16
2
7
5
```

See [Bitwise operations](../operations/bitwise.md) for more.

## Syntax

```bnf
<Unsigned Integer Type> ::= "TinyNatural" | "SmallNatural" | "Natural" | "LongNatural"
<Unsigned Integer Declaration> ::= "var" <Identifier> ":" <Unsigned Integer Type> [":=" <Expression>] ";"
```
