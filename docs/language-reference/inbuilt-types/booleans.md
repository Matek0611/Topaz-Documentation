---
description: The logical type, its values and conversions.
icon: material/checkbox-multiple-marked-circle-outline
tags:
    - Build-in Type
    - Language Reference
---

# Booleans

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

## Short-circuit evaluation

`and` stops as soon as the left side is `false`, and `or` stops as soon as it is `true`. The right side is not evaluated at all, so a call on that side does not run:

```topaz
function Loud(): Boolean;
  PrintLine('called');
  exit true;
end;

PrintLine(false and Loud());
PrintLine(true or Loud());
PrintLine(true and Loud());
```

```text
false
true
called
true
```

Use this to guard a check that would fail otherwise, for example `(Count > 0) and (Total / Count > 10)`.

## Conversions

```topaz
PrintLine(Boolean(0));
PrintLine(Boolean(2));
PrintLine(Boolean(-1));
PrintLine(Boolean(0.0));
PrintLine(Integer(true));
PrintLine(Integer(false));
```

```text
false
true
true
false
1
0
```

## Operators

| Operator | Result |
|---|---|
| `not A` | The opposite value |
| `A and B` | `true` when both are `true` (short-circuits) |
| `A or B` | `true` when either is `true` (short-circuits) |
| `A xor B` | `true` when exactly one is `true` (evaluates both) |

```topaz
PrintLine(not (5 > 3));
PrintLine(true xor true);
PrintLine(true xor false);
```

```text
false
false
true
```

## Syntax

```bnf
<Boolean Literal> ::= "true" | "false"
<Boolean Declaration> ::= "var" <Identifier> ":" "Boolean" [":=" <Boolean Literal> | <Expression>] ";"
```

