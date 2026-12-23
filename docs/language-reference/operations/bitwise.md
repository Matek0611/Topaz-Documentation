---
description: Operators that combine, flip and shift bits.
icon: material/gate-xor
tags:
    - Operations
    - Language Reference
---

# Bitwise

With integer operands, `and`, `or`, and `xor` combine bits, and `not` flips them. Integer operands do not short-circuit. Use `shl` or `<<` for a left shift, and `shr` or `>>` for a right shift.

```topaz
var Left := 1 shl 3;
var Right := 16 shr 2;
var Masked := 6 and 3; // 2
var Compound := 1;
Compound <<= 4;
Compound >>= 1;
```

`<<=` and `>>=` assign the shifted result back to the target. Shifts have the same precedence as multiplication. Add parentheses to make a combined mask or shift unambiguous.

## Set, test, and clear an independent flag

Use `or` to set a bit without changing the others. Use `and` with the mask to test the bit. Use `and` with the inverted mask to clear it.

```topaz
const ReadMask := 1 shl 0;
const WriteMask := 1 shl 1;
var Flags := ReadMask;

Flags := Flags or WriteMask;
PrintLine((Flags and WriteMask) <> 0);

Flags := Flags and (not WriteMask);
PrintLine(Flags);
```

The first output is `true`. The final value is `1` because clearing the write bit leaves the read bit set. Test a mask against zero when you want a Boolean result rather than an integer containing the selected bits.

## Syntax

```bnf
<Shift Operator> ::= "shl" | "shr" | "<<" | ">>"
<Bitwise Binary Operator> ::= "and" | "or" | "xor" | <Shift Operator>
<Shift Expression> ::= <Expression> <Shift Operator> <Expression>
<Shift Assignment> ::= <Assignment Target> ("<<=" | ">>=") <Expression> ";"
```
