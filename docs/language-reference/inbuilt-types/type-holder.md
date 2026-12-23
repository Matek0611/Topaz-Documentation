---
description: Use a type as a value at run time.
icon: material/information-box-outline
tags:
    - Build-in Type
    - Language Reference
---

# Type Holder

A type name can appear in a value expression. Refer to the name without parentheses to obtain a runtime type value. Calling the named type instead requests its construction or conversion behavior.

```topaz
type Count = Integer;
var Kind := Count;
PrintLine(Kind);
PrintLine(Count(3.5));
```

`Type` is a keyword, not a type annotation for these bindings. Use an initializer as shown above rather than declaring `var Kind: Type`.

## Keep type values separate from instances

In the example, `Kind` holds the type value for the alias `Count`, while `Count(3.5)` returns the converted number `3`. Use the bare name when passing type information to an API that expects it. Use the named type call when you need a value of that type.

A type annotation is resolved from a name in the declaration. It does not read a runtime variable to choose the storage type. For example, the binding named `Kind` above is not itself a type alias. Declare an alias with `type` to reuse it in annotations.

## Syntax

```bnf
<Type Value Binding> ::= "var" <Identifier> ":=" <Type Name> ";"
```
