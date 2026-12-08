---
tags:
    - Standard Library
    - Core Library
---

# Bytes and Decimal Arithmetic

`Core.Types.Bytes` represents a resizable array of byte values. Use it with binary streams and APIs that produce binary data. A byte buffer is not a string. Decode bytes only when their encoding is known.

`Core.Types.Decimal` represents a decimal value with explicit precision and scale. Precision controls the total number of digits, while scale controls the number after the decimal point. `Decimal.New(Text, Precision, Scale, Rounding)` parses a textual number and applies the requested rounding rule.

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

See [floating-point numbers](../../language-reference/inbuilt-types/floating-point-numbers.md) for `Double` and the built-in, fixed-scale `Currency` type.
