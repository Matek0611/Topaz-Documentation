---
description: The lexer separates source text into identifiers, keywords, literals, operators, and punctuation.
icon: material/symbol
tags:
    - Lexical Structure
    - Language Reference
---

# Tokens

The lexer separates source text into identifiers, keywords, literals, operators, and punctuation. Whitespace and ordinary comments separate tokens without becoming statements. Documentation comments and preprocessor directives have special handling.

## Identifiers

Identifiers start with a Unicode letter or underscore and may continue with letters, digits, or underscores. Prefix a keyword with `&` to tokenize it as a name, as in `&Result`. A leading `&` followed by octal digits instead starts an octal literal.

## Literals

- Integer literals
- Floating-point literals
- Character literals
- Plain strings
- Enhanced strings
- `true`, `false`, and `nil`

Literal syntax is described in [Literals](literals.md).

## Punctuation

The lexer recognizes parentheses, brackets, comma, colon, semicolon, dot, range dots (`..`), assignment (`:=`), and the map literal prefix `#[`.

## Operators

See [Operators](operators.md) for spellings and precedence. `=>` is an event-body arrow, not the ordinary function body separator.

## Where token boundaries matter

| Source | How the lexer reads it |
|---|---|
| `1..3` | An integer, the range delimiter, and another integer |
| `1.3` | One floating-point literal |
| `&17` | One octal integer literal |
| `&Message` | One identifier, even though `message` is reserved |
| `#[` | The opening token of a map literal |
| `:=` | One assignment token |

Whitespace can separate tokens but cannot split a multi-character token. For example, write `:=` without spaces between its characters.

## Syntax

```bnf
<Identifier> ::= (<Letter> | "_") {<Letter> | <Digit> | "_"}
<Escaped Name> ::= "&" <Identifier>
<Token> ::= <Identifier> | <Escaped Name> | <Keyword> | <Literal> | <Operator> | <Punctuation>
<Punctuation> ::= "(" | ")" | "[" | "#[" | "]" | "," | ":" | ";" | "." | ".."
```
