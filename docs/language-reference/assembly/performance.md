---
description: Where assembly code runs and how to keep it fast.
icon: material/speedometer
tags:
    - Language Reference
    - Assembly
    - Runtime
---

# Assembly Performance

Where your assembly runs depends on what it uses. Every path gives the **same results**. Only speed differs.

## Direct translation to machine code

On x86-64 and ARM64, an `@Assembly` function is translated straight to machine code when **all** of these hold:

- Its parameters (at most four) and result are `Integer`, `LongInteger`, or `Double`.
- It uses only `w`, `x`, and `d` registers.
- It has no memory operands, calls, `new`, `yield`, `wait`, `len`, atomics, or `cvts`.
- It is not a generator and not `@Async`.

Assembly registers then live in processor registers. This is usually several times faster than the same loop written in Topaz.

## Lowered code

All other assembly becomes Topaz code and follows the same [JIT](../runtime/optimization.md) paths:

| Code | Compiled natively when |
|---|---|
| Assembly function | It uses only types the automatic JIT handles (`Integer`, `Double`, `Boolean`, numeric arrays), or only numeric registers and parameters |
| Inline block in a JIT-compiled function | The function qualifies as above |
| Loop of an inline block elsewhere | The loop JIT accepts it, which needs a condition at the top or bottom of the loop |

Everything else runs as bytecode. Bytecode is also used when the JIT is off (`TOPAZ_NO_AUTOJIT=1`) or the platform has none.

## How jumps are lowered

Jumps become `while`, `repeat`, `if`, `break`, and `continue` when the flow has that shape. Other flow, such as one jump out of two loops at once, is kept as raw jumps.

## Checklist for hot code

1. Keep hot loops in a numeric-only `@Assembly` function.
2. In lowered code, use `w` and `d` registers inside loops.
3. Test the loop condition at the label: `cmp`, then `b.cond` out of the loop.
4. Leave nested loops through a single exit path.
5. Pass `LongInteger` variables to `LongInteger` parameters. A call such as `F(10)` passes an `Integer` and runs the function as bytecode, as for any Topaz function.

Unsigned branches, `csel` conditions, `udiv`, and `urem` compile to native unsigned instructions.

## Measure before you decide

```topaz
@Assembly
function SumLoop(n: Integer): Integer;
    mov     w1, wzr
  loop:
    add     w1, w1, w0
    sub     w0, w0, #1
    cbnz    w0, loop
    mov     w0, w1
end;

var Started := System.Ticks();
PrintLine(SumLoop(100000000));
PrintLine("${System.Ticks() - Started} ms");
```

Run it with and without `TOPAZ_NO_AUTOJIT=1` and compare the times on your own machine.

## Not implemented yet

- Native SSE forms for the remaining vector instructions. Those run one lane at a time.
- Direct translation of memory operands and calls, range-check hoisting, and inlining of assembly functions.
- Moving an inline block into its own native function when the surrounding code cannot be compiled.
- Testing on ARM64 hardware.

## Platform support

Portable assembly runs everywhere the interpreter runs. Direct machine code depends on the processor of the running interpreter, not on the operating system.

:::compatibility
{
  "Windows": [
    {"feature": "Portable execution", "support": "full", "version": "Lowered to Topaz code. Bytecode or JIT"},
    {"feature": "Direct x86-64 machine code", "support": "full", "version": "Eligible numeric functions on x64 builds"},
    {"feature": "Direct ARM64 machine code", "support": "partial", "version": "Implemented, but not yet tested on ARM64 hardware"}
  ],
  "macOS": [
    {"feature": "Portable execution", "support": "full", "version": "Lowered to Topaz code. Bytecode or JIT"},
    {"feature": "Direct x86-64 machine code", "support": "full", "version": "Eligible numeric functions on x64 builds"},
    {"feature": "Direct ARM64 machine code", "support": "partial", "version": "Implemented, but not yet tested on ARM64 hardware"}
  ],
  "Linux": [
    {"feature": "Portable execution", "support": "full", "version": "Lowered to Topaz code. Bytecode or JIT"},
    {"feature": "Direct x86-64 machine code", "support": "full", "version": "Eligible numeric functions on x64 builds"},
    {"feature": "Direct ARM64 machine code", "support": "partial", "version": "Implemented, but not yet tested on ARM64 hardware"}
  ]
}
:::

## See also

- [Optimization levels](../runtime/optimization.md)
