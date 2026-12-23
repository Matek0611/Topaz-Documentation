---
description: Declare attributes and use them to add metadata to declarations.
icon: material/at
tags:
    - COP
    - Language Reference
---

# Attributes

Attributes add metadata to declarations. Define an attribute type, its targets, and fields:

```topaz
type Tag = attribute(function, method, repeatable)
  Name: String;
  Count: Integer := 1;
end;

@Tag('demo', Count := 3)
function Sample();
end;
```

## Define an attribute's contract

An attribute must declare at least one target. `repeatable` is an option that permits more than one application to the same declaration. Only one field may omit its initializer. A positional argument initializes that field. Named arguments use `Name := Expression` and can also set writable attribute properties.

Place applications before the declaration. For a record, union, or component, they can also appear immediately after `type`, before the name.

## Attach independent metadata entries

This function has two audience tags. The first tag uses the default priority. The second supplies a different priority. These are two separate metadata entries, not two assignments to a shared field.

```topaz
type Audience = attribute(function, repeatable)
  Name: String;
  Priority: Integer := 1;
end;

@Audience('readers')
@Audience('editors', Priority := 2)
function DocumentTitle(): String;
  exit 'Release notes';
end;

PrintLine(DocumentTitle());
```

Calling `DocumentTitle` still returns `Release notes`. A custom attribute does not change how a function is called. Read custom metadata through `Core.Reflection`. In contrast, built-in attributes such as `@Async`, `@VarArgs`, and `@MapArgs` change how the interpreter exposes or invokes the declaration.

For the built-in `@Kernel` attribute, see [GPU Computing](../../standard-library/core-library/math-and-computing/gpu.md#execute-a-kernel) for supported function signatures, threadgroup sizes, and dispatch examples.

## Syntax

```bnf
<Attribute Target> ::= "function" | "method" | "var" | "property" | "record" | "union" | "component"
<Attribute Option> ::= <Attribute Target> | "repeatable"
<Attribute Field> ::= <Identifier> ":" <Type Expression> [":=" <Expression>] ";"
<Attribute Declaration> ::= "type" <Identifier> "=" "attribute" "(" <Attribute Option> {"," <Attribute Option>} ")" {<Attribute Field> | <Property Declaration>} "end" ";"
<Attribute Application> ::= "@" <Identifier> ["(" [<Attribute Argument> {"," <Attribute Argument>}] ")"]
<Attribute Argument> ::= <Expression> | <Named Attribute Argument>
<Named Attribute Argument> ::= <Identifier> ":=" <Expression>
```
