---
description: An instruction works on registers, constants, and memory operands that name Topaz data.
icon: material/code-brackets
tags:
    - Language Reference
    - Assembly
---

# Operands

An instruction works on registers, constants, and **memory operands** that name Topaz data.

## Constants

Write a constant with `#` for numbers. Text uses Topaz quotes.

| Example | Meaning |
|---|---|
| `#5`, `#-3` | Decimal integer |
| `#$FF` | Hexadecimal integer |
| `#1.5` | Floating point number |
| `'text'`, `"text"` | Text |

The `#` is optional before a number, but writing it keeps constants easy to spot.

Constants are accepted only where an instruction's syntax says `operand`: `mov`, `movi`, the last operand of integer and bit instructions, `cmp`, `fcmp`, and a memory index. The `f...` [floating-point instructions](instructions/floating-point.md) take registers only.

!!! note
    Strings follow the [Topaz rules](../lexical-structure/strings.md). A `'...'` string has no escapes, so it cannot contain an apostrophe. Use `"..."` for such text, where `\"` writes a quote. Doubling a quote (`'it''s'`) is an error.

## Memory operands

| Form | Refers to |
|---|---|
| `[x]` | Variable, parameter, or constant `x` |
| `[p.x]` | Field `x` of `p` |
| `[a, #3]` | Element `3` of an array, or a map entry |
| `[a, w1]` | Element or entry whose index or key is in a register |
| `[o1, w2]` | Element of the array or map held in `o1` |

An access through an `o` register always needs an index.

```bnf
<Memory Operand> ::= "[" <Name> ["," <Index>] "]" | "[" <Object Register> "," <Index> "]"
<Name> ::= <Identifier> {"." <Identifier>}
<Index> ::= <Register> | <Constant>
<Constant> ::= ["#"] ["-"] <Number> | <Text>
```

## Records and maps

```topaz
type TPoint = record(
    X: Integer;
    Y: Integer;
);

var p: TPoint;
var Ages: map of (String, Integer) := #['Ann': 41];

asm
    mov     w0, #3
    str     w0, [p.X]           // record field

    mov     o0, 'Ann'
    ldr     w1, [Ages, o0]      // map lookup
    add     w1, w1, #1
    str     w1, [Ages, o0]      // map update
end;

PrintLine(p.X);
PrintLine(Ages['Ann']);
```

```text
3
42
```

Indexes are checked like any Topaz access, so an out-of-range index raises a runtime exception.

## See also

- [Data instructions](instructions/data.md)
- [Memory block instructions](instructions/memory.md)
