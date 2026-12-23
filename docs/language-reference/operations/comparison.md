---
description: Operators that compare two values.
icon: material/less-than-or-equal
tags:
    - Operations
    - Language Reference
---

# Comparison

Comparison operators are `=`, `<>`, `<`, `<=`, `>`, and `>=`.

```topaz
var Equal := 2 = 2;
var Different := 2 <> 3;
var Ordered := 10 > 5;
```

Built-in comparisons return `Boolean`. The operand types determine which comparisons are available. For example, enum values of the same type compare by their assigned numeric values. `><` also tests inequality, but it binds more tightly than the other comparison operators. Prefer `<>` for ordinary comparisons.

Use `in` to test for an element in an array or a key in a map:

```topaz
var Found := 2 in [1, 2, 3];
var Options := #['color': 'blue'];
var HasColor := 'color' in Options;
```

## Check a boundary explicitly

Use `<=` or `>=` when the endpoint is included. Combine separate parenthesized comparisons rather than chaining comparison operators.

```topaz
function CanReserve(Quantity: Integer, Available: Integer): Boolean;
  exit (Quantity > 0) and (Quantity <= Available);
end;

PrintLine(CanReserve(4, 4));
PrintLine(CanReserve(0, 4));
PrintLine(CanReserve(5, 4));
```

The results are `true`, `false`, and `false`. An order can reserve all available units, but zero and over-capacity requests are excluded.

## Syntax

```bnf
<Comparison Operator> ::= "=" | "<>" | "<" | "<=" | ">" | ">="
<Comparison Expression> ::= <Expression> <Comparison Operator> <Expression>
<Membership Test> ::= <Expression> "in" <Expression>
```
