---
description: The preprocessor selects and expands source before normal parsing.
icon: material/filter-cog-outline
tags:
    - Lexical Structure
    - Language Reference
---

# Preprocessor Directives

The preprocessor selects and expands source before normal parsing. Use it for build variants, platform-specific imports, or declarations that must be omitted on an unsupported target. Use an ordinary `if` statement for decisions based on runtime values.

## Define and expand symbols

| Directive | Behavior |
|---|---|
| `define FLAG` | Defines a marker that can be tested with `def(FLAG)`. |
| `define COUNT := 4` | Defines a symbol with a value. |
| `define DOUBLE(X) := X * 2` | Defines a macro with a parameter. |
| `value Expression` | Evaluates a preprocessor expression and puts its result into the source. |
| `undefine FLAG` | Removes the definition. |

Enclose each directive in vertical bars, as shown below.

```topaz
|define SIZE := 4|
|define DOUBLE(X) := X * 2|

const Capacity := |value DOUBLE(SIZE)|;
PrintLine(Capacity);
```

The output is `8`. `Capacity` is a Topaz constant. `SIZE` and `DOUBLE` are preprocessor names rather than Topaz declarations.

## Select one branch

```topaz
|if def(WINDOWS)|
PrintLine('Windows');
|else if def(LINUX)|
PrintLine('Linux');
|else if def(MACOS)|
PrintLine('macOS');
|else|
PrintLine('Other target');
|end|
```

The first true branch is included. Later conditions and directives in inactive branches are not evaluated. Nest directives by giving each `|if ...|` its own `|end|`. Use `ndef(Name)` when a branch should apply only if the name has not been defined.

## Syntax

Each directive sits between vertical bars. `def`, `ndef`, `val`, `warn`, and `fatal` are alternative spellings.

```bnf
<Directive> ::= "|" <Directive Body> "|"
<Directive Body> ::= <Define> | <Undefine> | <Value> | <Condition> | <Diagnostic>
<Define> ::= ("define" | "def") <Name> ["(" <Parameters> ")"] [":=" <Expression>]
<Undefine> ::= ("undefine" | "ndef") <Name>
<Value> ::= ("value" | "val") <Expression>
<Condition> ::= "if" <Expression> | "else" ["if" <Expression>] | "end"
<Diagnostic> ::= ("warning" | "warn" | "error" | "fatal") <Message>
```

## Reject an unsupported build

Use `|error Message|` in an active branch when unsupported code should fail before execution. Native package modules use this pattern to reject an incompatible platform or pointer width. Do not use it to validate input already read by a running program.

See [Source Files](source-files.md) for where directives fit alongside imports and declarations.
