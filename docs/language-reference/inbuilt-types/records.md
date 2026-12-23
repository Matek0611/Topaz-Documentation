---
description: Records store named fields together. Choose a record for a value whose shape is known, such as a point or a fixed layout expected by an external interface.
icon: material/card-bulleted-outline
tags:
    - Build-in Type
    - Language Reference
---

# Records and Unions

Records store named fields together. Choose a record for a value whose shape is known, such as a point or a fixed layout expected by an external interface. To declare several fields of the same type, put their names in parentheses:

```topaz
type Point = record (
  (X, Y): Integer;
);

var P: Point;
P.X := 10;
P.Y := 20;
```

Fields can contain nested records or unions. A count in brackets after the field type reserves repeated inline storage:

```topaz
type Matrix = record (
  Values: Double[9];
);
```

Records can include one `constructor:` and one `destructor:` hook. Each takes a statement or a `begin` block. These hooks use `Self` to access the record. Inline nested records and unions cannot declare their own hooks.

```topaz
type Counter = record (
  Count: Integer;
  constructor: Self.Count := 1;
  destructor: begin
    PrintLine('Final count: ', Self.Count);
  end;
);

var Item: Counter;
Item.Count += 1;
```

## Unions

A union declaration shares storage between fields:

```topaz
type Payload = union (
  Number: LongInteger;
  Flag: Boolean;
);

var Value: Payload;
Value.Number := 4294967297;
```

A union has no automatic tag that tracks which field was last written. Read a field only when the active representation is known.

## Track the active union field

Keep a separate tag if code must decide later which field to read. This example stores the tag and the payload in an enclosing record.

```topaz
type PayloadKind = enum (NumberValue, FlagValue);

type Entry = record (
  Kind: PayloadKind;
  Data: union (Number: Integer; Flag: Boolean;);
);

var Item: Entry;
Item.Kind := PayloadKind.NumberValue;
Item.Data.Number := 42;

if Item.Kind = PayloadKind.NumberValue then
  PrintLine(Item.Data.Number);
```

The example prints `42` and does not read the overlapping `Flag` field. Keep writes to the tag and payload together so later readers can trust the tag.

## Syntax

```bnf
<Field Names> ::= <Identifier> | "(" <Identifier> {"," <Identifier>} ")"
<Record Field> ::= <Field Names> ":" (<Type Name> ["[" <Integer Literal> "]"] | <Nested Record>) ";"
<Record Hook> ::= ("constructor" | "destructor") ":" <Statement>
<Record Declaration> ::= "type" <Identifier> "=" ("record" | "union") "(" {<Record Field> | <Record Hook>} ")" ";"
<Nested Record> ::= ("record" | "union") "(" {<Record Field>} ")"
```
