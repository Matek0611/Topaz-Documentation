---
description: Logic, shifts, and bit counting on w and x registers.
icon: material/matrix
tags:
    - Language Reference
    - Assembly
---

# Bit Manipulation

Logic, shifts, and bit counting on `w` and `x` registers.

## Syntax

```text
and rd, rn, operand       bitwise AND
orr rd, rn, operand       bitwise OR
eor rd, rn, operand       bitwise exclusive OR
mvn rd, rn                bitwise NOT
lsl rd, rn, operand       logical shift left
lsr rd, rn, operand       logical shift right (fills with zeros)
asr rd, rn, operand       arithmetic shift right (keeps the sign)
ror rd, rn, operand       rotate right
clz rd, rn                count leading zeros
ctz rd, rn                count trailing zeros
cnt rd, rn                count set bits
rev rd, rn                reverse the byte order
```

Shift and rotate counts wrap at the register width, so shifting a `w` register by 35 shifts by 3.

## Example

```topaz
var Shifted: Integer := 0;
var Counts: Integer := 0;
asm
    mov     w0, #$FF
    lsl     w1, w0, #4
    str     w1, [Shifted]

    clz     w2, w0              // 24
    cnt     w3, w0              // 8
    mul     w2, w2, #100
    add     w2, w2, w3
    str     w2, [Counts]
end;
PrintLine(Shifted);
PrintLine(Counts);
```

```text
4080
2408
```

## Logical and arithmetic right shift

```topaz
var r: Integer := 0;
asm
    mov     w0, #-8
    lsr     w1, w0, #28         // 15
    asr     w2, w0, #1          // -4
    add     w0, w1, w2
    str     w0, [r]
end;
PrintLine(r);
```

```text
11
```

## Count the set bits

One instruction does the work of a loop:

```topaz
@Assembly
function PopCount(Value: Integer): Integer;
    cnt     w0, w0
end;

PrintLine(PopCount(255));
PrintLine(PopCount(1024));
```

```text
8
1
```

