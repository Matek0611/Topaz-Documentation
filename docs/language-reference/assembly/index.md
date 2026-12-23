---
description: Portable Topaz Assembly is a small, ARM64-flavored instruction set that you can write directly inside a Topaz program.
title: Portable Assembly
icon: material/chip
tags:
    - Language Reference
    - Assembly
---

# Portable Topaz Assembly

**Portable Topaz Assembly** is a small, ARM64-flavored instruction set that you can write directly inside a Topaz program. The same source runs on every platform the interpreter runs on. On x86-64 and ARM64, numeric assembly functions are translated straight to machine code. Everything else is lowered to ordinary Topaz code and behaves exactly like it.

Use it when you want explicit control over a hot numeric loop. For most programs, plain Topaz (with the [automatic JIT](../runtime/optimization.md)) is the better choice.

## Try it

```topaz
@Assembly
function SumTo(n: Integer): Integer;
    mov     w1, wzr         // total
    mov     w2, #1          // counter
  loop:
    cmp     w2, w0
    b.gt    done
    add     w1, w1, w2
    inc     w2
    b       loop
  done:
    mov     w0, w1          // result
end;

PrintLine(SumTo(100));
```

```text
5050
```

`n` arrives in `w0`, and the value left in `w0` is returned.

## Syntax

```bnf
<Assembly Block> ::= "asm" {<Assembly Line>} "end" ";"
<Assembly Function> ::= "@Assembly" <Function Header> {<Assembly Line>} "end" ";"
<Assembly Line> ::= [<Label> ":"] [<Instruction> [";"]]
<Instruction> ::= <Mnemonic> [<Operand> {"," <Operand>}]
<Operand> ::= <Register> | <Vector Register> | <Constant> | <Memory Operand> | <Name>
<Memory Operand> ::= "[" (<Name> | <Object Register>) ["," (<Register> | <Constant>)] "]"
```

Source rules:

- Write **one instruction per line**. A trailing `;` is optional. A label may share a line with its instruction.
- Mnemonics, register names, and labels are **case-insensitive**.
- `//` and `{ ... }` are comments.
- `end` closes the block only when it is the **first word on a line**. So `asm mov w0, #1 end;` on one line does not work, and a label cannot be called `end`.

## How it works

1. When the source is parsed, the assembler encodes each instruction as a 32-bit word.
2. It verifies the words: every register is written before it is read, widths match, the stack is balanced, and no jump leaves the block.
3. It lowers the words to ordinary Topaz statements, or to native machine code when the [requirements](performance.md#direct-translation-to-machine-code) are met.

Because verification happens while parsing, mistakes are reported [before the program starts](errors.md), with the line number.

## In this section

| Page | Read it to |
|---|---|
| [Quick start](quick-start.md) | Write your first block step by step. |
| [Blocks and functions](blocks-and-functions.md) | Choose between `asm ... end` and `@Assembly`, and pass values. |
| [Registers](registers.md) | Learn the register files, widths, and vectors. |
| [Operands](operands.md) | Read and write constants, variables, fields, and elements. |
| [Instruction reference](instructions/index.md) | Look up any instruction. |
| [Performance](performance.md) | Know when code is compiled to machine code. |
| [Error reference](errors.md) | Fix assembler errors. |

## Limitations

The following are not available:

- `adr` and reference registers, `is`, `q` registers, and `[sp, #n]` addressing.
- Native SSE forms for every vector instruction. [Vector instructions](instructions/vectors.md) without one run a lane at a time.
- Direct machine-code translation of memory operands and calls.

!!! warning "ARM64 status"
    The ARM64 native translator has so far only been exercised in a test interpreter, not on ARM64 hardware.

## See also

- [How Topaz Works](../how-topaz-works.md)
- [Optimization levels](../runtime/optimization.md)
