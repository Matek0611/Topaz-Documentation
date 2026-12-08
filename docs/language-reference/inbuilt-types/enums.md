---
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

## Syntax

```bnf
<Enum Member> ::= <Identifier> [":=" ["-"] <Integer Literal>]
<Enum Declaration> ::= "type" <Identifier> "=" "enum" "(" <Enum Member> ["," <Enum Member>]* ")" ";"
<Enum Value> ::= <Identifier> "." <Identifier>
```
