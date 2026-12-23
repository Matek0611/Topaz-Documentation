---
description: Resizable byte arrays and exact decimal numbers.
tags:
    - Standard Library
    - Core Library
---

# Bytes and Decimal Arithmetic

`Core.Types.Bytes` represents a resizable array of byte values. Use it with binary streams and APIs that produce binary data. A byte buffer is not a string. Decode bytes only when their encoding is known.

`Core.Types.Decimal` represents a decimal value with explicit precision and scale. Precision controls the total number of digits, while scale controls the number after the decimal point. `Decimal.New(Text, Precision, Scale, Rounding)` parses a textual number and applies the requested rounding rule.

## Choose between bytes and numeric types

| Type | Use it for |
|---|---|
| `Bytes` | Preserve binary data such as file content or encoded network values. Access elements by zero-based index. |
| `Decimal` | Calculations that require explicit decimal precision, scale, and rounding. |
| `Currency` | Values that fit the built-in fixed-scale monetary representation. |
| `Double` | Binary floating-point calculations where approximate representation is acceptable. |

## Round a decimal value

```topaz
use Core.Types(Bytes, Decimal);

var Payload: Bytes;
Payload.Add(255);
PrintLine(Payload[0]);

var Amount := Decimal.New('12.345', 12, 2, 'ToEven');
var Fee := Decimal.New('0.01', 12, 2, 'ToEven');
PrintLine(Amount.Add(Fee, 'ToEven').ToString());
```

The output is `255` and `12.35`. The starting amount rounds to `12.34` because `ToEven` rounds the midpoint to the even digit. `Add`, `Subtract`, `Multiply`, and `Divide` accept a rounding argument and return a new decimal value. Choose precision and rounding from the calculation's rules. If a value exceeds the requested precision, construction raises rather than silently widening the result.

See [floating-point numbers](../../../language-reference/inbuilt-types/floating-point-numbers.md) for `Double` and the built-in, fixed-scale `Currency` type.

### Round once after mixed-scale arithmetic

```topaz
use Core.Types(Decimal);

var Base := Decimal.New('1.01', 12, 2, 'ToEven');
var Extra := Decimal.New('0.005', 12, 3, 'ToEven');
PrintLine(Base.Add(Extra, 'ToEven').ToString());
PrintLine(Base.ToString());
```

The output is `1.02` and `1.01`. Addition uses the exact sum before rounding to the left operand's scale. Rounding `Extra` to two places before adding it would give a different result. `Add` returns a new value and does not change `Base`.

## `Bytes` reference

`Bytes` is an array of unsigned 8-bit values (`0` to `255`) that grows as you add to it.

| Member | Behavior |
|---|---|
| `Add(Value)` | Appends one byte. |
| `Size()` | Number of bytes. |
| `[Index]` | Reads the byte at a zero-based index. An index outside the buffer raises an error. |
| `for var B in Buffer` | Visits each byte in order. |

```topaz
use Core.Types(Bytes);

var Packet: Bytes;
Packet.Add(1);
Packet.Add(255);
Packet.Add(16);

PrintLine(Packet.Size());
PrintLine(Packet[1]);
for var B in Packet do
  Print(B, ' ');
PrintLine();
```

```text
3
255
1 255 16 
```

Reading beyond the end is an error, never a silent read of other memory:

```topaz
use Core.Types(Bytes);

var Packet: Bytes;
Packet.Add(1);
try
  PrintLine(Packet[9]);
except
  PrintLine('index out of range');
end;
```

```text
index out of range
```

Bytes come from and go to [streams](../files-streams-and-console/streams.md), for example `FileStream.Read` returns `Bytes` and `Write` accepts it.

## `Decimal` reference

A `Decimal` stores an exact base-10 number with a fixed **precision** (total digits, `1` to `18`) and **scale** (digits after the point, `0` to `18`). Unlike `Double`, it represents `0.1` and `12.34` exactly, so it suits money and any value people expect to add up exactly.

### Create

```text
Decimal.New(Text: String, Precision: Integer, Scale: Integer, Rounding: String): Decimal
```

Parses `Text`, rounds it to `Scale` digits with the given rounding rule and checks that it fits in `Precision` digits.

| Problem | Error |
|---|---|
| The text is not a number | `EConvertError` (TL662, invalid Decimal value) |
| The rounded value needs more than `Precision` digits | `ERangeError` (TL660, precision overflow) |
| `Precision` or `Scale` is outside its range | `ERangeError` |
| The rounding name is unknown | `EArgumentException` (TL316) |

### Rounding rules

The rounding name is not case sensitive. It decides what happens to the digits that do not fit.

| Name | Rule | `2.5` as a whole number | `-2.5` | `2.51` to one digit |
|---|---|---|---|---|
| `ToEven` | Nearest value. A tie goes to the even digit ("banker's rounding"). | `2` | `-2` | `2.5` |
| `AwayFromZero` | Nearest value. A tie goes away from zero. | `3` | `-3` | `2.6` |
| `TowardZero` | Drop the extra digits. | `2` | `-2` | `2.5` |
| `Floor` | Always toward negative infinity. | `2` | `-3` | `2.5` |
| `Ceiling` | Always toward positive infinity. | `3` | `-2` | `2.6` |

```topaz
use Core.Types(Decimal);

for var Rule in ['ToEven', 'AwayFromZero', 'TowardZero', 'Floor', 'Ceiling'] do
  PrintLine(Rule, ' ', Decimal.New('2.5', 5, 0, Rule).ToString(), ' ',
            Decimal.New('-2.5', 5, 0, Rule).ToString());
```

```text
ToEven 2 -2
AwayFromZero 3 -3
TowardZero 2 -2
Floor 2 -3
Ceiling 3 -2
```

### Arithmetic

```text
Add(Other: Decimal, Rounding: String): Decimal
Subtract(Other: Decimal, Rounding: String): Decimal
Multiply(Other: Decimal, Rounding: String): Decimal
Divide(Other: Decimal, Rounding: String): Decimal
ToString(): String
```

Each operation returns a **new** value and leaves both operands unchanged. The result has the scale of the left operand and is rounded with the rule you pass. Dividing by zero raises `EDivByZero` (TL663).

```topaz
use Core.Types(Decimal);

var Ten := Decimal.New('10.00', 12, 2, 'ToEven');
var Three := Decimal.New('3', 12, 2, 'ToEven');

PrintLine(Ten.Add(Three, 'ToEven').ToString());
PrintLine(Ten.Subtract(Three, 'ToEven').ToString());
PrintLine(Ten.Multiply(Three, 'ToEven').ToString());
PrintLine(Ten.Divide(Three, 'ToEven').ToString());
PrintLine(Ten.Divide(Three, 'AwayFromZero').ToString());
```

```text
13.00
7.00
30.00
3.33
3.34
```

### Why not `Double`?

```topaz
use Core.Types(Decimal);

var Total := Decimal.New('0.00', 12, 2, 'ToEven');
var Dime := Decimal.New('0.10', 12, 2, 'ToEven');
for var I in 1..3 do
  Total := Total.Add(Dime, 'ToEven');
PrintLine(Total.ToString());

var Sum: Double := 0.1 + 0.2;
PrintLine(Sum = 0.3);
```

```text
0.30
false
```

Three dimes always add up to `0.30`. The `Double` sum `0.1 + 0.2` is not exactly `0.3`.

## Limits

- A `Decimal` holds at most 18 digits. Use it for amounts, not for arbitrary-size mathematics.
- Pick the rounding rule that your domain requires. Accounting rules usually say whether a half rounds to even or away from zero.
- `Decimal` has no operator syntax yet. Call `Add`, `Subtract`, `Multiply` and `Divide`.

