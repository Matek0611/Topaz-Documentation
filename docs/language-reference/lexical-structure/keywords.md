---
icon: material/key
tags:
    - Lexical Structure
    - Language Reference
---

# Keywords

The lexer matches these keywords case-insensitively. Case does not change whether a word is reserved, but punctuation changes how it is used: `@Async` applies an attribute. Prefix a reserved word with `&` when it must be used as an ordinary name, such as `&Message`.

| Keyword | Use |
|---|---|
| `begin`, `end` | Explicit statement blocks |
| `var`, `const`, `type`, `ref` | Declarations and references |
| `array`, `map` | Collection types |
| `record`, `union` | Structured types |
| `feature`, `component`, `property`, `get`, `set`, `via` | Composition and accessors |
| `function`, `method`, `operator`, `constructor`, `destructor` | Callable declarations |
| `generator`, `yield` | Generators |
| `event`, `task` | Event and asynchronous types |
| `attribute` | Custom declarations |
| `if`, `then`, `else` | Conditional statements |
| `case`, `of` | Multi-way selection |
| `for`, `in`, `while`, `repeat`, `until`, `do` | Loops |
| `break`, `continue`, `exit` | Control flow |
| `try`, `except`, `finally`, `raise` | Exception handling |
| `and`, `or`, `xor`, `not`, `div`, `mod`, `shl`, `shr`, `is`, `as` | Operator tokens |
| `true`, `false`, `nil` | Literal values |
| `use`, `module`, `package` | Source organization |
| `private`, `public`, `static`, `synchronized` | Visibility and modifiers |
| `self`, `result` | Contextual references |
| `async` | Asynchronous functions |
| `inline`, `asm`, `external`, `abstract` | Inline constructs and implementation declarations |
| `varargs`, `mapargs` | Variable argument and named argument parameters |
| `platform`, `message`, `deprecated`, `experimental`, `unimplemented` | Attributes and directives |

## Reserved words and contextual names

`enum`, `extension`, and `repeatable` are not lexer keywords. The parser gives them special meaning in an enum definition, an extension declaration, or an attribute option list, respectively. Built-in type names such as `Integer` are also not lexer keywords, but they cannot be reused where a declaration requires a new name.

Escaping is useful when accessing a member whose public name is reserved. The `&` instructs the lexer to read the following word as an identifier. It does not become part of the name.

```topaz
type Report = record (
  &Message: String;
);

var Status: Report;
Status.&Message := 'Ready';
PrintLine(Status.&Message);
```

For new declarations, prefer a name like `StatusMessage` that readers can use without escaping.
