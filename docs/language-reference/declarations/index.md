---
description: Declarations introduce values, types, and callable APIs. A declaration can appear at the top level or inside a function or block where the grammar permits it.
icon: material/variable
tags:
    - Language Reference
---

# Declarations

Declarations introduce values, types, and callable APIs. A declaration can appear at the top level or inside a function or block where the grammar permits it. Use a semicolon to terminate declarations.

## Variables and constants

Use `var` for a binding whose value may be assigned later. An explicit type documents the storage type and lets an uninitialized variable receive that type's default value. Otherwise, an initializer supplies the type.

```topaz
var Attempts: Integer;
var Name := 'Zofia';
var Limit: Integer := 10;

Attempts := 1;
PrintLine(Name, ' ', Attempts, '/', Limit);
```

Use `const` for a value that should not be reassigned. A constant needs an initializer.

```topaz
const DefaultPort: Integer := 8080;
const Greeting := 'Ready';
```

`:=` assigns or initializes a value. `=` introduces a type definition or compares values, depending on context. For dynamic storage, declare `Auto` explicitly. An omitted type is inferred from the initializer and does not mean `Auto`.

| Declaration | Type behavior | Reassignment |
|---|---|---|
| `var Count: Integer` | Explicitly `Integer`. No initializer uses the type's default value. | Allowed when the assigned value is compatible. |
| `var Count := 1` | Inferred from the initializer. | Allowed when the assigned value is compatible with the inferred type. |
| `var Value: Auto := 1` | Explicitly dynamic. Can hold values of different runtime types. | Allowed. |
| `const Name := 'Topaz'` | Inferred from its required initializer. | Not allowed. |

See [Automatic Type](../inbuilt-types/automatic-type.md) for dynamic values and [Built-in Types](../inbuilt-types/) for available types and their operations.

## Type declarations

Use `type Name = ...;` to introduce a named type. The right-hand side can describe an enum, record, union, component, feature, attribute, event, or another supported type expression. Each type form has its own layout, construction, and runtime rules.

| Type form | Reference |
|---|---|
| Enum | [Enums](../inbuilt-types/enums.md) |
| Record and union | [Records and Unions](../inbuilt-types/records.md) |
| Component | [Components](../composition-oriented-programming/components.md) |
| Feature | [Features](../composition-oriented-programming/features.md) |
| Attribute | [Attributes](../composition-oriented-programming/attributes.md) |
| Event | [Events](../composition-oriented-programming/events.md) |
| Array, map, range, and scalar aliases | [Built-in Types](../inbuilt-types/) |

## Callable declarations

Functions, methods, constructors, destructors, operators, and generators introduce callable behavior. Their parameters, result types, attributes, and bodies have different constraints. Use the [Functions](../composition-oriented-programming/functions.md) reference for the signatures and grammar. Components and features can declare members as part of their type.

## Imports and source declarations

`use` imports names from a `Core` module, a source module, or a preinstalled package. A `module` declaration names a source module. Neither statement is interchangeable with a `var` or `type` declaration. See [Source Files](../lexical-structure/source-files.md#packages-and-modules) for import forms, paths, aliases, and package lookup.

## Syntax

```bnf
<Variable Declaration> ::= "var" <Variable Group> {"," <Variable Group>} ";"
<Variable Group> ::= <Name> {"," <Name>} (":" <Type> [":=" <Expression>] | ":=" <Expression>)
<Constant Declaration> ::= "const" <Constant Group> {"," <Constant Group>} ";"
<Constant Group> ::= <Name> {"," <Name>} [":" <Type>] ":=" <Expression>
<Type Declaration> ::= "type" <Name> "=" <Type Definition> ";"
```

Several groups can share one `var` statement:

```topaz
var A, B: Integer := 1, C := 'x';
PrintLine("${A} ${B} ${C}");
```

```text
1 1 x
```
