---
description: Error messages of the Topaz assembler, what they mean and how to fix them.
icon: material/alert-circle
tags:
    - Language Reference
    - Assembly
---

# Assembly Error Reference

The assembler checks a block while the source is parsed, so these errors appear **before the program runs**, with the file and line. `%s` stands for the offending name or token.

```text
Error TL1050: Unknown instruction "foo".
  --> program.tpz:2:1
```

## TL1035

**Message:** `Unterminated string.`

**Fix:** Close the quote on the same line.

## TL1036

**Message:** `The instruction is incomplete.`

**Fix:** An operand is missing. Compare the line with the instruction syntax.

## TL1037

**Message:** `Expected "%s".`

**Fix:** Add the missing token, usually a comma or `]`.

## TL1038

**Message:** `Unknown register "%s".`

**Fix:** Use a register number in [range](registers.md#register-names).

## TL1039

**Message:** `"%s" is not a register.`

**Fix:** This operand must be a register. `f...` instructions do not take constants. `mov` the value first.

## TL1040

**Message:** `Unknown vector arrangement "%s".`

**Fix:** Use `.4s`, `.4i`, `.2d`, `.2l`, `.8h`, or `.16b`.

## TL1041

**Message:** `Too many constants and names in one asm block.`

**Fix:** Split the block into smaller ones.

## TL1042

**Message:** `Expected a number after "#".`

**Fix:** Write digits (or `$` hex) after `#`.

## TL1043

**Message:** `"%s" is not a name.`

**Fix:** A variable, function, or type name is required here.

## TL1044

**Message:** `Operand registers must have the same width.`

**Fix:** Do not mix `w`/`x` or `s`/`d` in one instruction. Convert with [`cvt`](instructions/data.md#cvt).

## TL1045

**Message:** `Access through an o register needs an index.`

**Fix:** Write `[o1, index]`.

## TL1046

**Message:** `The label "%s" is defined twice.`

**Fix:** Rename one of the labels. Labels are case-insensitive.

## TL1047

**Message:** `Unexpected "%s" after the instruction.`

**Fix:** Put each instruction on its own line and remove extra operands.

## TL1048

**Message:** `A floating point instruction needs s or d registers.`

**Fix:** Use `s` or `d` registers.

## TL1049

**Message:** `Unknown condition "%s".`

**Fix:** Use one of the [condition codes](instructions/branches.md#condition-codes).

## TL1050

**Message:** `Unknown instruction "%s".`

**Fix:** Check the [instruction reference](instructions/index.md).

## TL1051

**Message:** `A method call needs an o register.`

**Fix:** Load the object into an `o` register, then call `bl o0.Method`.

## TL1052

**Message:** `"blr" needs a function reference in an o register.`

**Fix:** Load the function into an `o` register.

## TL1053

**Message:** `"new" needs an o register.`

**Fix:** Use an `o` register as the destination.

## TL1054

**Message:** `"wait" needs a task in an o register.`

**Fix:** Pass the task in an `o` register.

## TL1055

**Message:** `"len" needs a w or x destination.`

**Fix:** Use a `w` or `x` destination.

## TL1056

**Message:** `"set" needs a w or x count.`

**Fix:** Use a `w` or `x` register for the count.

## TL1057

**Message:** `A vector destination is required.`

**Fix:** Write the destination as `vN.4i` (or another arrangement).

## TL1058

**Message:** `"movi" needs a constant.`

**Fix:** Give `movi` a constant. Use `dup` for a register.

## TL1059

**Message:** `"addv" needs a vector source.`

**Fix:** Give `addv` a vector register.

## TL1060

**Message:** `The destination of "addv" must match the lane type.`

**Fix:** Match the destination to the lane type, for example `addv w0, v1.4i`.

## TL1061

**Message:** `Unsupported instruction "%s".`

**Fix:** The instruction is recognized but not available in this form.

## TL1062

**Message:** `Unknown label "%s".`

**Fix:** Define the label inside the same block.

## TL1063

**Message:** `The asm block is too large to encode.`

**Fix:** Split the block or function.

## TL1064

**Message:** `The encoded asm is invalid.`

**Fix:** This indicates an internal assembler fault. Please report it.

## TL1065

**Message:** `"%s" is read before it is written on every path.`

**Fix:** Write the register on every path before reading it, including the result register.

## TL1066

**Message:** `"%s" holds a value of another width or arrangement.`

**Fix:** The register number was last written with a different width. See [Registers](registers.md#same-number-same-register).

## TL1067

**Message:** `The zero register cannot be written.`

**Fix:** `wzr` and `xzr` are read-only.

## TL1068

**Message:** `"ret" is not allowed in an inline asm block.`

**Fix:** Jump to a label at the end of the block instead.

## TL1069

**Message:** `"pop" from an empty stack.`

**Fix:** Every `pop` needs an earlier `push` on each path.

## TL1070

**Message:** `"pop" does not match the type that was pushed.`

**Fix:** Pop into the same register type that was pushed.

## TL1071

**Message:** `"csel" must directly follow "cmp".`

**Fix:** Move `cmp` or `fcmp` directly before `csel`.

## TL1072

**Message:** `This instruction needs w or x registers.`

**Fix:** Use integer registers for this operation.

## TL1073

**Message:** `"fsqrt" needs s or d registers.`

**Fix:** Use `s` or `d` registers.

## TL1074

**Message:** `A conditional branch must directly follow "cmp".`

**Fix:** Move `cmp` or `fcmp` directly before `b.cond`, with no label in between.

## TL1075

**Message:** `"yield" is only allowed in a generator.`

**Fix:** Use `yield` only in a generator.

## TL1076

**Message:** `The stack depth differs between the paths that meet here.`

**Fix:** Make every path to this point push and pop the same number of values.

## TL1077

**Message:** `The stack types differ between the paths that meet here.`

**Fix:** Make every path to this point push the same register types.

## TL1078

**Message:** `A branch leaves the asm block.`

**Fix:** Keep all jump targets inside the block.

## TL1079

**Message:** `The stack must be empty at "ret".`

**Fix:** `pop` everything before `ret`.

## TL1080

**Message:** `The stack must be empty at "end".`

**Fix:** `pop` everything before `end`.

## TL1081

**Message:** `A vector load or store needs an index.`

**Fix:** Add an index, for example `[data, #0]`.

## TL1082

**Message:** `Operand vectors must have the same arrangement.`

**Fix:** Use the same `.T` suffix on all vector operands.

## TL1083

**Message:** `Wrong kind of register for this operand.`

**Fix:** Check which register kind the instruction expects.
