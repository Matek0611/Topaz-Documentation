---
description: Topaz supports line and block comments.
icon: material/comment-multiple-outline
tags:
    - Lexical Structure
    - Language Reference
---

# Comments

Topaz supports line and block comments.

## Line comments

Use `//` from the comment marker to the end of the line:

```topaz
var Value := 10; // inline comment
// A whole-line comment
```

Use line comments for a local explanation, such as why a limit is applied. The lexer treats markers inside quoted text as text, so a URL containing `//` does not start a comment.

## Block comments

Use braces for block comments. Brace comments can nest:

```topaz
{
  This is a block comment.
  { This is nested. }
}
```

Every opening brace in a block comment needs a matching closing brace. An unclosed block comment is a lexical error, even if the rest of the file would otherwise be valid.

## Documentation comments

Start a documentation comment with `{**` and place it immediately above the declaration it describes. Use `*}` as the closing form in source. The lexer ends the comment at the matching `}`, and the editor strips the optional trailing `*` from rendered documentation. Neither `///` nor an ordinary brace comment attaches documentation to a declaration.

```topaz
{** Converts a duration in `Seconds` to milliseconds.

    The result is a signed 64-bit count. Negative inputs represent
    durations before the caller's reference point.
*}
function ToMilliseconds(Seconds: Integer): LongInteger;
  exit LongInteger(Seconds) * 1000;
end;
```

Start with a summary that makes sense on its own in a hover card. Follow with details the caller needs, such as units, defaults, or error conditions. Use Markdown inline code for names in editor documentation. Use an ordinary comment for notes intended only for someone reading the implementation.

## Syntax

```bnf
<Line Comment> ::= "//" {<Non-Newline Character>}
<Block Comment> ::= "{" {<Character> | <Block Comment>} "}"
<Documentation Comment> ::= "{**" {<Documentation Text> | <Block Comment>} ["*"] "}"
```
