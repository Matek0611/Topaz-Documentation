---
icon: material/numeric-9-plus-circle-outline
tags:
    - Build-in Type
    - Language Reference
---

# Ranges

Use `..` between the starting and final bounds of a counted `for` loop. The loop includes both bounds when the step reaches the final bound exactly.

```topaz
for var I := 1..5 do
  PrintLine(I);
```

The default step is `1`. Write `: Step` after the final bound to change it. Use a negative step for a descending loop:

```topaz
for var I := 5..1:-2 do
  PrintLine(I);
```

With `var`, the loop declares its counter. Without `var`, it uses an existing variable.

## Predict which values a step visits

The final bound is a limit, not an extra item. The following loop visits `2`, `5`, and `8`. The next step would pass `10`, so the loop stops.

```topaz
var Total := 0;
for var Position := 2..10:3 do
  Total += Position;
PrintLine(Total);
```

The total is `15`. Use a positive step for ascending traversal and a negative step for descending traversal. If you need a sequence that can be passed to another function, use an array or generator rather than assigning `2..10` to a variable. The parser recognizes range-shaped expressions and type declarations, but the runtime does not implement general-purpose range values or usable range type aliases.

## Syntax

```bnf
<Counted Loop> ::= "for" <Counter> ":=" <Expression> ".." <Expression> [":" <Expression>] "do" <Statement>
<Counter> ::= <Identifier> | "var" <Identifier> [":" <Type Name>]
```
