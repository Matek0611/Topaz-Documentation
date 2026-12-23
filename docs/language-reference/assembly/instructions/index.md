---
description: Every instruction of Portable Topaz Assembly, by group.
icon: material/format-list-bulleted
tags:
    - Language Reference
    - Assembly
---

# Instruction Reference

Every instruction of [Portable Topaz Assembly](../index.md), by group.

| Group | Instructions |
|---|---|
| [Data and conversion](data.md) | `nop mov ldr str push pop csel cvt cvts cast` |
| [Integer arithmetic](integer.md) | `add sub mul sdiv udiv srem urem neg abs inc dec sgn smin smax umin umax` |
| [Bit manipulation](bits.md) | `and orr eor mvn lsl lsr asr ror clz ctz cnt rev` |
| [Floating point](floating-point.md) | `fadd fsub fmul fdiv fsqrt fmin fmax fmadd` |
| [Comparison and branches](branches.md) | `cmp fcmp b b.cond cbz cbnz` |
| [Calls and objects](calls.md) | `bl blr ret new` |
| [Memory blocks](memory.md) | `len cpy set` |
| [Vectors](vectors.md) | `movi dup addv sqadd cmgt bsl zip1 smaxv scvtf` and lane-wise forms |
| [Atomics](atomics.md) | `ldadd cas dmb` |
| [Tasks and generators](tasks.md) | `yield wait` |

## Reading the syntax

| Placeholder | Meaning |
|---|---|
| `rd` | Destination register |
| `rn`, `rm`, `ra` | Source registers |
| `operand` | A register **or** a [constant](../operands.md#constants) |
| `[m]` | A [memory operand](../operands.md#memory-operands) |
| `od`, `os` | Destination and source object registers |

Unless a page says otherwise, all registers in one instruction must have the same [width](../registers.md#widths-do-not-mix).
