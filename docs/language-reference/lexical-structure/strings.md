---
description: Ordinary strings, enhanced strings, escapes and interpolation.
icon: material/text
tags:
    - Lexical Structure
    - Language Reference
---

# Strings

Topaz distinguishes ordinary strings and enhanced strings.

## Ordinary strings

Ordinary strings use apostrophe delimiters and do not interpret backslash escapes. Doubling an apostrophe does not escape it. A single UTF-16 code unit between apostrophes is a [character literal](../inbuilt-types/characters.md), not a string. Use `String('A')` or `"A"` when a string value is required.

```topaz
var Greeting := 'Hello';
var Empty := '';
var Letter := 'A';
```

See [Strings](../inbuilt-types/strings.md) for the available storage types.

## Enhanced strings

Enhanced strings use double quotes. `${...}` evaluates an expression and converts it to text at runtime.

```topaz
var Count := 3;
var Text := "There are ${Count} items";
var Quoted := "It's \"Topaz\".";
var TwoLines := "first\nsecond";
```

Escapes include `\\`, `\"`, `\$`, `\0`, `\b`, `\t`, `\n`, `\v`, `\f`, and `\r`. Use `\x` followed by two hex digits, `\u` followed by four, or `\U` followed by six to insert a Unicode value. Use `\${` to write a literal `${`.

### Choose the delimiter based on the text

Use ordinary strings for literal paths or templates whose backslashes and dollar signs must remain unchanged. Use enhanced strings for text that contains an apostrophe, needs escapes, or includes a computed value.

```topaz
var Folder := 'C:\Reports';
var Count := 2;
PrintLine("Saved ${Count + 1} files in ${Folder}");
PrintLine("Template marker: \${name}");
```

The first line includes `3` and the original path. The second prints `${name}` literally. Escapes are interpreted in the text of the enhanced string, not applied a second time to values substituted into it.

## Syntax

```bnf
<Plain Quoted Literal> ::= "'" {<Non-Apostrophe Character>} "'"
<Enhanced String Literal> ::= '"' {<Text> | <Escape> | "${" <Expression> "}"} '"'
```


