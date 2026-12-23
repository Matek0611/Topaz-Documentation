---
description: Instructions that read, change and write shared data as one step.
icon: material/lock
tags:
    - Language Reference
    - Assembly
---

# Atomics

Read-modify-write on shared data. The interpreter runs each one inside a [`synchronized`](../../concurrency/synchronized.md) block for you.

## ldadd

Adds to a memory location and returns the **previous** value.

```text
ldadd rd, rn, [m]         rd = [m]; [m] = rd + rn
```

## cas

Compare and swap.

```text
cas rd, rn, [m]           if [m] = rd then [m] = rn; rd = previous [m]
```

`rd` holds the expected value going in and the previous value coming out. The swap happened when the two are equal.

## dmb

A memory barrier. It is accepted for familiarity and does nothing.

```text
dmb
```

## Example

```topaz
var Counter: array of Integer := [5];
var Previous: Integer := 0;
var Swapped: Integer := 0;
asm
    mov     w0, #10
    ldadd   w1, w0, [Counter, #0]   // Counter: 5 -> 15
    str     w1, [Previous]

    mov     w2, #15                 // expected
    mov     w3, #99                 // replacement
    cas     w2, w3, [Counter, #0]   // Counter: 15 -> 99
    str     w2, [Swapped]
end;
PrintLine(Previous);
PrintLine(Swapped);
PrintLine(Counter[0]);
```

```text
5
15
99
```
