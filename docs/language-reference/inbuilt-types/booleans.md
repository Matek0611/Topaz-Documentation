---
icon: material/checkbox-multiple-marked-circle-outline
tags:
    - Build-in Type
    - Language Reference
---

# Booleans

## `Boolean`

| Property | Value             |
|----------|-------------------|
| Size     | 1 byte (8 bits)   |
| Values   | `false` or `true` |

`Boolean` is the logical type. Numeric conversion treats zero as `false` and nonzero values as `true`, so `Boolean(-5)` is `true`.

## Literals

```topaz
var IsRunning: Boolean := false;
var SomeFlag: Boolean := 2; // converted to true
const Truth := true; // inferred as boolean
```

## Logical operations and conversions

Built-in comparisons produce Boolean values. For Boolean operands, `and` and `or` short-circuit. The `xor` operator evaluates both operands.

### Convert quantities to decisions

Use a comparison when a specific condition matters. Converting a count with `Boolean` tests whether it is nonzero, not whether it is positive.

```topaz
var Adjustment := -5;
PrintLine(Boolean(Adjustment));
PrintLine(Adjustment > 0);
```

The first line is `true` because the value is nonzero. The second is `false` because the value is negative.

See [Logical](../operations/logical.md) and [Comparison](../operations/comparison.md).

## Syntax

```bnf
<Boolean Literal> ::= "true" | "false"
<Boolean Declaration> ::= "var" <Identifier> ":" "Boolean" [":=" <Boolean Literal> | <Expression>] ";"
```

