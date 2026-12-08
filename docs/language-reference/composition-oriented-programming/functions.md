---
icon: material/function
tags:
    - COP
    - Language Reference
---

# Functions

Functions declare parameters and a result type:

```topaz
function Add((A, B): Integer): Integer;
  Result := A + B;
end;
```

Separate parameters with commas. Put names that share a type in an inner pair of parentheses, as above. A parameter can have a default:

```topaz
function Twice(Value: Integer, Scale: Integer := 2): Integer;
  Result := Value * Scale;
end;
```

Omit the return type for a function that performs an action without producing a value. In a value-returning function, assign `Result` to set the return value and keep executing. Use `exit` with an expression to return immediately. A plain `exit` leaves the function without assigning a new result.

Use `ref` in both the parameter declaration and the call to allow the function to update the caller's variable:

```topaz
function Increment(ref Value: Integer);
  Value += 1;
end;

var Count := 0;
Increment(ref Count);
PrintLine(Count);
```

Functions can be nested or overloaded by parameter type. Prefer fixed parameters when the caller must pass a known set of values. Supply a default when a parameter has an ordinary value that the caller may override. For example, `Twice(6)` returns `12`, while `Twice(6, 3)` returns `18`.

### Accept an open set of arguments

`@VarArgs` exposes positional arguments as the zero-indexed `VarArgs` array. `@MapArgs` exposes named arguments in `MapArgs`. Write `Label: Value` at the call site and use the uppercase key inside the function. A function can accept both kinds of arguments.

```topaz
@VarArgs @MapArgs function PrintSelection();
  if 'LABEL' in MapArgs then
    PrintLine(MapArgs['LABEL']);
  for var Item in VarArgs do
    PrintLine(Item);
end;

PrintSelection('draft', 'final', Label: 'Available versions');
```

This prints a heading followed by `draft` and `final`. To make a named value optional, test for its key before reading it. This call syntax uses a colon, unlike [named attribute arguments](attributes.md), which use `:=`.

Mark a function `@Async` to return a [task](../inbuilt-types/tasks.md) when called.

## Functions and Procedures

### Syntax

```bnf
<Identifier List> ::= "(" <Identifier> ["," <Identifier>]* ")"
<Function Parameter> ::= ["const" | "ref"] (<Identifier List> | <Identifier>) ":" <Type Expression> [ ":=" <Basic Expression> ]
<Function Parameters> ::= "(" [<Function Parameter> ["," <Function Parameter>]*] ")"
<Function Attributes> ::= {"@Abstract" | "@Async" | "@Native" | "@VarArgs" | "@MapArgs" | <External Attribute> | <Hint Attribute> | <Custom Attribute>}
<Function Prototype> ::= <Function Attributes> "function" <Identifier> <Function Parameters> [":" <Type Expression>] ";"
<Function Body> ::= {<Statement> | <Declaration>}
<Function Declaration> ::= <Function Prototype> <Function Body> "end" ";"
```

## Methods

Methods operate on an instance through `Self`. Component operators use `operator` followed by an overloadable symbol. The parameter represents the right operand in a binary operator declaration, while `Self` represents the left operand.

Declare an extension method with `extension TypeName.method` to add a callable member without changing the original type:

```topaz
extension Integer.method Doubled(): Integer;
  Result := Self * 2;
end;

var Number := 21;
PrintLine(Number.Doubled());
```

### Syntax

```bnf
<Method Prototype> ::= <Function Attributes> "method" <Identifier> <Function Parameters> [":" <Type Expression>] ";"
<Method Declaration> ::= <Method Prototype> <Function Body> "end" ";"
```

## Constructors

### Syntax

```bnf
<Constructor Prototype> ::= <Function Attributes> "constructor" [<Identifier>] <Function Parameters> [":" <Type Expression>] ";"
<Constructor Declaration> ::= <Constructor Prototype> <Function Body> "end" ";"
```

## Destructors

### Syntax

```bnf
<Destructor Prototype> ::= <Function Attributes> "destructor" [<Identifier>] <Function Parameters> [":" <Type Expression>] ";"
<Destructor Declaration> ::= <Destructor Prototype> <Function Body> "end" ";"
```

## Generators

Declare a generator with the type it yields, and use `yield` to supply the next item to a `for ... in` loop:

```topaz
generator CountTo(Limit: Integer): Integer;
  for var I := 1..Limit do
    yield I;
end;

for var Number in CountTo(3) do
  PrintLine(Number);
```

`CountTo(3)` supplies `1`, `2`, and `3` in order. A generator can produce items incrementally instead of building an array first. Use an array when the caller needs indexing or wants to reuse a materialized set of results.

### Syntax

```bnf
<Generator Prototype> ::= <Function Attributes> "generator" <Identifier> <Function Parameters> [":" <Type Expression>] ";"
<Generator Body> ::= {<Statement> | <Declaration> | "yield" <Expression> ";"}
<Generator Declaration> ::= <Generator Prototype> <Generator Body> "end" ";"
```
