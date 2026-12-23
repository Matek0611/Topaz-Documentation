---
description: Operators that combine values into expressions.
icon: material/calculator-variant-outline
tags:
    - Language Reference
    - Operations
---

# Operations

Operations combine values into expressions. Use parentheses when they make grouping clearer, especially when combining comparisons with Boolean operations.

| Operation | Reference |
|---|---|
| Arithmetic and integer division | [Arithmetic](arithmetic.md) |
| Equality and ordering | [Comparison](comparison.md) |
| Boolean logic | [Logical](logical.md) |
| Integer bit operations and shifts | [Bitwise](bitwise.md) |
| Nil coalescing and conditional marker | [Nil Operators](nil-operators.md) |
| Explicit conversions and runtime limits | [Typecasting](typecasting.md) |
| Precedence and token spellings | [Operators](../lexical-structure/operators.md) |

An operator being recognized by the parser does not imply that every runtime type implements it. Check the linked operation page for supported operand types and limitations.

## Example

```topaz
var A := 7;
var B := 2;

PrintLine(A + B * 3);
PrintLine((A + B) * 3);
PrintLine(A div B, ' ', A mod B, ' ', A / B);
PrintLine((A > B) and (B > 0));
PrintLine(A shl 1);
```

```text
13
27
3 1 3.5
true
14
```

Multiplication binds tighter than addition, so parentheses change the result in the first two lines.
