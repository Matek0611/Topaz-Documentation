---
description: Declare types with named integer values.
icon: material/format-list-group
tags:
    - Build-in Type
    - Language Reference
---

# Enums

Enums declare named integer values:

```topaz
type Level = enum (Low, Medium := 5, High);

var L: Level := Level.Medium;
PrintLine(Integer(L)); // 5
PrintLine(String(L));  // Medium
```

The first unassigned value is `0`. A member without an explicit value takes the previous member's value plus one, so `Level.High` is `6`. Members of the same enum compare by their assigned values.

`Core.Reflection` provides `EnumNames` to list names and `EnumParse` to look up a value by name.

## Choose explicit values for an external format

Assign explicit values if an enum is exchanged with a file format or another system that uses stable numeric codes. Otherwise, inserting a member can change the numbers of the members that follow it.

```topaz
type ImportStatus = enum (Pending := 10, Complete := 20, Failed := 90);

var State: ImportStatus := ImportStatus.Complete;
PrintLine(Integer(State));
PrintLine(String(State));
```

The numeric form is `20` and the display form is `Complete`. Use the enum member in application logic rather than comparing against the raw number. Convert explicitly at the boundary where the numeric code is required.

## Default value

An enum variable that is declared without an initializer holds the **first member** of the enum, whatever its number is. If the first member is `A := 5`, the default is `A` and `Integer(...)` of it is `5`. Put a safe "none" or "unknown" member first when an unset variable should mean something.

```topaz
type Level = enum (Low, Medium := 5, High);

var Unset: Level;
PrintLine(String(Unset));
PrintLine(Integer(Unset));
```

```text
Low
0
```

## Compare and order

Members of the same enum compare by their numbers, so every comparison operator works:

```topaz
type Level = enum (Low, Medium := 5, High);

PrintLine(Level.Low < Level.High);
PrintLine(Level.High >= Level.Medium);
PrintLine(Level.Medium = Level.Medium);
```

```text
true
true
true
```

Negative values are allowed, and an unnumbered member continues counting from the previous one:

```topaz
type Direction = enum (Back := -1, Stay, Forward);

PrintLine(Integer(Direction.Back));
PrintLine(Integer(Direction.Stay));
PrintLine(Integer(Direction.Forward));
```

```text
-1
0
1
```

## Use an enum in `case`

An enum is the natural selector for a [`case` statement](../statements/index.md). Each branch names a member:

```topaz
type Level = enum (Low, Medium := 5, High);

function Describe(Value: Level): String;
  case Value of
    Level.Low: exit 'quiet';
    Level.Medium: exit 'normal';
  else
    exit 'loud';
  end;
end;

PrintLine(Describe(Level.Low));
PrintLine(Describe(Level.High));
```

```text
quiet
loud
```

## Store enums in collections

```topaz
type Level = enum (Low, Medium := 5, High);

var Levels: array of Level := [Level.Low, Level.High];
for var Item in Levels do
  PrintLine(Item);
```

```text
Low
High
```

## Reflection

`Core.Reflection` can list and look up members at run time. These functions take **a value of the enum**, not the type name.

| Function | Result |
|---|---|
| `EnumNames(Value)` | An array with the member names in declaration order. |
| `EnumParse(Value, Name)` | The member called `Name`. The name is not case sensitive. |
| `IsEnum(Value)` | `true` when the argument is an enum value. |

```topaz
use Core.Reflection(EnumNames, EnumParse, IsEnum);

type Level = enum (Low, Medium := 5, High);

var Sample: Level := Level.Medium;
PrintLine(EnumNames(Sample));
PrintLine(EnumNames(Sample).Size());
PrintLine(EnumParse(Sample, 'high'));
PrintLine(Integer(EnumParse(Sample, 'high')));
PrintLine(IsEnum(Sample));
PrintLine(IsEnum(3));
```

```text
[`Low`, `Medium`, `High`]
3
High
6
true
false
```

`EnumParse` does not raise an error for an unknown name. It returns the value you passed in unchanged, so an unknown name looks like a successful lookup. Check the name against `EnumNames` first when the text comes from outside the program.

## Common mistakes

- Passing the type to a reflection function. Pass a variable or a member such as `Level.Low`.
- Relying on the position of a member for stored data. Give the members explicit numbers if the numbers are saved in a file or sent to another system.
- Comparing an enum with a plain integer. Convert with `Integer(...)` first, or better, compare two enum values.

## Syntax

```bnf
<Enum Member> ::= <Identifier> [":=" ["-"] <Integer Literal>]
<Enum Declaration> ::= "type" <Identifier> "=" "enum" "(" <Enum Member> ["," <Enum Member>]* ")" ";"
<Enum Value> ::= <Identifier> "." <Identifier>
```
