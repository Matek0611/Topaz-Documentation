---
description: The reserved words of Topaz.
icon: material/key
tags:
    - Lexical Structure
    - Language Reference
---

# Keywords

The Topaz lexer recognizes the reserved words below without regard to case. A reserved word is not an ordinary identifier: use the `&` prefix when a declaration or member must use that spelling, for example `&Message`. The `@` prefix introduces a declaration attribute. It is not part of the attribute's name.

## Reserved words

| Group | Words | Meaning |
|---|---|---|
| Blocks and declarations | `begin`, `end`, `var`, `const`, `type`, `ref` | Group statements, declare values and types, or pass a writable reference. |
| Built-in and structured types | `array`, `map`, `record`, `union`, `feature`, `component`, `event`, `task` | Declare or refer to built-in and composition-oriented type forms. |
| Component members | `property`, `get`, `set`, `via`, `private`, `public`, `static` | Declare accessors, select a feature implementation, or set member visibility and behavior. |
| Callable declarations | `function`, `method`, `operator`, `constructor`, `destructor`, `generator` | Declare callable members and generators. |
| Callable body and arguments | `yield`, `varargs`, `mapargs`, `async`, `abstract`, `external`, `inline` | Produce generator values or mark special function behavior. In source, function directives are written with `@`, for example `@Async` and `@VarArgs`. |
| Conditional control flow | `if`, `then`, `else`, `case`, `of` | Select a statement or match a case branch. |
| Loops | `for`, `in`, `while`, `repeat`, `until`, `do`, `break`, `continue` | Iterate over bounds or values, or control the current loop. |
| Function control flow | `exit`, `result`, `self` | Return from a function and refer to its result or current receiver. |
| Exceptions | `try`, `except`, `finally`, `raise` | Handle, clean up after, or propagate an exception. |
| Expressions | `and`, `or`, `xor`, `not`, `div`, `mod`, `shl`, `shr`, `is`, `as` | Logical, integer arithmetic, bit-shift, and type-related operators. |
| Literal values | `true`, `false`, `nil` | Boolean values and the null pointer value. |
| Source organization | `use`, `module`, `package` | Import modules or declare/load source and package units. |
| Synchronized execution | `synchronized` | Protect a statement or block with the VM synchronization lock. |
| Assembly and custom metadata | `asm`, `attribute` | Embed a [Portable Assembly](../assembly/index.md) block or declare a custom attribute type. |
| Built-in declaration hints | `platform`, `message`, `deprecated`, `experimental`, `unimplemented` | Attach platform, message, or status metadata to declarations. |

This table lists reserved lexer words, not every operator token or built-in attribute name. Punctuation such as `+`, `:=`, `@`, `^`, and `..` has separate syntax. See [Operators](operators.md) and [Attributes](../composition-oriented-programming/attributes.md).

## Reserved words and contextual names

`enum`, `extension`, and `repeatable` are not reserved lexer keywords. The parser gives them special meaning in an enum definition, an extension declaration, or an attribute option list, respectively. Built-in type names such as `Integer` are also not lexer keywords, but they cannot be reused where a declaration requires a new name. `await` is not a Topaz expression or reserved lexer word. Wait for an asynchronous result with `Task.Wait()` or `Task.&Result`.

Escaping is useful when accessing a member whose public name is reserved. The `&` instructs the lexer to read the following word as an identifier. It does not become part of the name.

```topaz
type Report = record (
  &Message: String;
);

var Status: Report;
Status.&Message := 'Ready';
PrintLine(Status.&Message);
```

For new declarations, prefer a name like `StatusMessage` that readers can use without escaping. For asynchronous function declarations, task results, and cancellation, see [Asynchronous Functions](../concurrency/async-functions.md).
