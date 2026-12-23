---
description: The operator symbols that the lexer recognizes.
icon: material/plus-minus
tags:
    - Lexical Structure
    - Language Reference
---

# Operators

The following operator spellings are recognized by the lexer.

## Arithmetic

| Operator | Meaning |
|---|---|
| `+`, `-` | Addition and subtraction |
| `*` | Multiplication |
| `/` | Real division |
| `div` | Integer division |
| `mod` | Modulo/remainder |
| `**` | Exponentiation |

## Comparison

`=`, `<>`, `<`, `<=`, `>`, and `>=`. The runtime also implements `><` as inequality, but it has different precedence from `<>`.

## Logical and bitwise

`and`, `or`, `xor`, and `not` operate on Booleans or integers. `shl` (`<<`) and `shr` (`>>`) shift integers.

## Assignment

| Operator | Meaning |
|---|---|
| `:=` | Assignment |
| `+=`, `-=`, `*=`, `/=` | Compound arithmetic assignment |
| `**=` | Compound exponentiation |
| `<<=`, `>>=` | Compound shift assignment |

## Other tokens

| Token | Meaning |
|---|---|
| `.` | Member access |
| `..` | [Counted-loop bounds or a range type](../inbuilt-types/ranges.md) |
| `=>` | Starts the expression body of an anonymous event |
| `?` | [Parsed nil-condition marker](../operations/nil-operators.md#parsed-marker-not-safe-navigation). The current bytecode interpreter does not implement safe navigation. |
| `??` | [Nil coalescing](../operations/nil-operators.md) |
| `@` | Attribute application |
| `^` | Starts an anonymous event expression |
| `in` | Collection membership |
| `is`, `as` | Parsed as infix operators. See [Typecasting](../operations/typecasting.md) for runtime limitations. |

## Precedence

From tightest to loosest:

| Level | Forms |
|---|---|
| Postfix | Calls, indexing, member access |
| Unary | `+`, `-`, `not`, `ref` |
| Power | `**` |
| Multiplicative | `*`, `/`, `div`, `mod`, `and`, `shl`, `shr`, `<<`, `>>`, `><`, `as` |
| Additive | `+`, `-`, `or`, `xor` |
| Coalescing | `??` |
| Relational | `=`, `<>`, `<`, `<=`, `>`, `>=`, `in`, `is` |

Binary operators at the same level group from left to right, including `**`. Use parentheses to override grouping. Assignment is separate and requires a writable target.

### Group comparisons before combining them

Logical `and` and `or` bind more tightly than relational operators. Put each comparison in parentheses when combining conditions. Here the check accepts capacities from `1` through `10`, including both endpoints.

```topaz
var Capacity := 8;
var Acceptable := (Capacity >= 1) and (Capacity <= 10);
PrintLine(Acceptable);
```

Likewise, write `(Override ?? DefaultValue) = Expected` when you intend to compare a fallback value. The parentheses make the intended order explicit even though coalescing already binds more tightly than equality.

```bnf
<Unary Operator> ::= "+" | "-" | "not"
<Multiplicative Operator> ::= "*" | "/" | "div" | "mod" | "and" | "shl" | "shr" | "<<" | ">>" | "><" | "as"
<Additive Operator> ::= "+" | "-" | "or" | "xor"
<Relational Operator> ::= "=" | "<>" | "<" | "<=" | ">" | ">=" | "in" | "is"
<Assignment Operator> ::= ":=" | "+=" | "-=" | "*=" | "/=" | "**=" | "<<=" | ">>="
```

