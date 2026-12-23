---
description: Topaz uses .. to declare a range type or specify the bounds of a counted loop.
icon: material/numeric-9-plus-circle-outline
tags:
    - Build-in Type
    - Language Reference
---

# Ranges

Topaz uses `..` to declare a **range type** or specify the bounds of a **counted loop**. A range type constrains the value stored in a variable. A counted loop visits successive values. Neither form creates a standalone iterable object. For a lazy integer sequence, use [`Core.Streams.Range()`](../../standard-library/core-library/data-and-collections/sequences.md#create-a-lazy-source).

## Range types

Use `type Name = Lower..Upper` to declare a reusable type, or write the bounds directly in a variable declaration. Both endpoints are included. The lower bound must not come after the upper bound. Equal bounds are allowed and constrain assignments to that one value.

### Choose the bound type

| Bound literals | Example | Stored value and ordering |
|---|---|---|
| Integer | `1..10` | `LongInteger`, ordered numerically. |
| Floating-point, or one integer and one floating-point bound | `-1..1.5` | `Double`, ordered numerically. The integer bound is converted to `Double`. |
| Character | `'a'..'z'` | `WideChar`, ordered by UTF-16 code unit. |
| String | `'aa'..'zz'` | `String`, ordered lexicographically by UTF-16 code units, not by locale. This does not impose a string length or check each character separately. |

Use literals as bounds. You can negate a numeric literal, but variables, named constants, function calls, and arithmetic expressions are not range type bounds. Except for mixed integer and floating-point bounds, both literals must be of the same kind.

### Assign a value

The current interpreter **clamps** values assigned to a range type. A value below the lower bound is stored as the lower bound. A value above the upper bound is stored as the upper bound. A value inside the range stays unchanged. Use an explicit comparison if out-of-range input should cause an error rather than be adjusted.

```topaz
type Score = 1..10;
type Lowercase = 'a'..'z';
type WordRange = 'aa'..'zz';

var Rating: Score := 11;
PrintLine(Rating);
Rating := -4;
PrintLine(Rating);

var Adjustment: -1..1.5 := 2.5;
PrintLine(Adjustment = 1.5);

var Letter: Lowercase := 'A';
PrintLine(Letter);

var WordValue: WordRange := 'zzz';
PrintLine(WordValue);
```

```text
10
1
true
a
zz
```

For character ranges, uppercase `A` comes before lowercase `a`. For string ranges, `zzz` comes after `zz` because it extends the upper-bound string. Older interpreter builds may lack some range types or use different assignment behavior.

## Counted loops

Use `..` between the starting and final bounds of a counted `for` loop. Unlike range type bounds, loop bounds can be expressions evaluated when the loop runs. The loop visits the final bound only if a step lands on it exactly.

```topaz
for var I := 1..5 do
  PrintLine(I);
```

The default step is `1`. Write `: Step` after the final bound to change it. Use a negative step for a descending loop:

```topaz
for var I := 5..1:-2 do
  PrintLine(I);
```

With `var`, the loop declares its counter. Without `var`, it uses an existing variable.

### Walk a character interval

Character bounds let a counted loop visit successive character code units. This is ordinal traversal, not traversal in a locale's alphabet order.

```topaz
var Letters := '';
for var Letter := 'a'..'e' do
  Letters := Letters + String(Letter);
PrintLine(Letters);
```

The output is `abcde`. A string range type such as `'aa'..'zz'` is a constraint on assignments, not a way to enumerate words.

### Predict which values a step visits

The final bound is a limit, not an extra item. The following loop visits `2`, `5`, and `8`. The next step would pass `10`, so the loop stops.

```topaz
var Total := 0;
for var Position := 2..10:3 do
  Total += Position;
PrintLine(Total);
```

The total is `15`. Use a positive step for ascending traversal and a negative step for descending traversal. The default positive step does not automatically reverse when the first bound is greater than the last. Use a nonzero step. If you need a sequence that can be passed to another function, use an array or [`Core.Streams.Range`](../../standard-library/core-library/data-and-collections/sequences.md) instead of assigning `2..10` to a variable.

## Syntax

```bnf
<Range Type> ::= <Bound> ".." <Bound>
<Bound> ::= ["-"] <Numeric Literal> | <Character Literal> | <String Literal>
<Counted Loop> ::= "for" <Counter> ":=" <Expression> ".." <Expression> [":" <Expression>] "do" <Statement>
<Counter> ::= <Identifier> | "var" <Identifier> [":" <Type Name>]
```
