---
description: Arithmetic operators and how operand types affect the result.
icon: material/multiplication
tags:
    - Operations
    - Language Reference
---

# Arithmetic

Arithmetic expressions use `+`, `-`, `*`, `/`, `div`, `mod`, and `**`.

```topaz
var Sum := 1 + 2;
var Difference := 5 - 3;
var Product := 4 * 7;
var Quotient := 9 / 2;
var IntegerQuotient := 9 div 2;
var Remainder := 9 mod 2;
var Power := 2 ** 8;
```

`9 / 2` produces `4.5`. The integer quotient `9 div 2` is `4`, and the remainder `9 mod 2` is `1`. The `+` and `-` operators also have unary forms. The operand types determine the result type and whether an operation is available.

Unary operators bind more tightly than `**`, and powers group from left to right. Thus `-2 ** 2` is `(-2) ** 2`, while `2 ** 3 ** 2` is `(2 ** 3) ** 2`. Use parentheses when you mean a different grouping.

Compound assignments `+=`, `-=`, `*=`, `/=`, and `**=` apply the operation to a writable target and assign the result back to it.

## Distribute work into full batches

Use `div` to count complete batches and `mod` to count the entries left over. Use `/` when the fractional quotient itself is useful.

```topaz
var Entries := 29;
var BatchSize := 8;
var FullBatches := Entries div BatchSize;
var Remaining := Entries mod BatchSize;

PrintLine(FullBatches);
PrintLine(Remaining);
```

This produces `3` full batches and `5` remaining entries. If the batch size comes from input, validate that it is positive before performing these operations.

## Syntax

```bnf
<Arithmetic Operator> ::= "+" | "-" | "*" | "/" | "div" | "mod" | "**"
<Arithmetic Expression> ::= <Expression> <Arithmetic Operator> <Expression>
<Arithmetic Assignment> ::= <Assignment Target> ("+=" | "-=" | "*=" | "/=" | "**=") <Expression> ";"
```
