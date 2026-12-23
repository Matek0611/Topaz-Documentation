---
description: Statements that perform actions and control the flow of a program.
icon: material/code-braces
tags:
    - Language Reference
---

# Statements

Statements perform actions and control execution. A semicolon terminates most simple statements. `begin ... end` groups multiple statements and declarations into a block. Source may contain executable statements at top level or inside a function. The detailed control-flow grammar and examples are in [Compound Statements](../lexical-structure/compound-statements.md).

| Form | Use it for | Important behavior |
|---|---|---|
| Assignment and calls | Update a value or invoke an operation. | `:=` assigns. `=` compares values. An assignment target must be writable. See [Operators](../lexical-structure/operators.md) and [Functions](../composition-oriented-programming/functions.md). |
| `begin ... end` | Group statements and declarations. | A block allows multiple actions where one statement is expected. |
| `if ... then ... else` | Select a branch from a Boolean condition. | Parenthesize comparisons combined with logical operations. See [operator precedence](../lexical-structure/operators.md#precedence). |
| `case ... of` | Select a branch by matching a value. | A selector is evaluated once. Branches do not fall through. |
| `while`, `repeat` | Loop using a Boolean condition. | `while` checks before the body and can run zero times. `repeat` checks after and runs at least once. |
| Counted `for` | Iterate over bounds with an optional step. | Use `..` bounds. Choose a step that moves toward the end bound. See [Ranges](../inbuilt-types/ranges.md). |
| `for ... in` | Iterate over a collection, range, or generator. | Use this form when the body needs each value rather than a numeric counter. |
| `break`, `continue` | Stop a loop or skip to its next iteration. | Both accept a trailing `if` condition. |
| `exit` | Leave a function. | A value-returning function can use `exit Expression` for an immediate result, or assign `Result` and continue. |
| `try`, `except`, `finally`, `raise` | Handle failures and guarantee cleanup. | Separate recovery (`except`) from unconditional cleanup (`finally`). See [Exceptions and Cleanup](../lexical-structure/exceptions.md). |
| `synchronized` | Protect a statement or block that accesses shared state. | Sections share a VM-level lock. See [Synchronized Statements](../concurrency/synchronized.md). |
| `yield` | Produce an item from a generator. | A generator produces values incrementally for `for ... in`. See [Generators](../composition-oriented-programming/functions.md#generators). |

Declarations such as `var`, `const`, and `function` introduce names rather than merely evaluating an expression. See [Declarations](../declarations/index.md) for variable, constant, and type forms and [Source Files](../lexical-structure/source-files.md) for imports and source layout.

## Choose a loop

```topaz
var Total := 0;
for var Value in [4, 0, 6, -1, 99] do begin
  continue if Value = 0;
  break if Value < 0;
  Total += Value;
end;
PrintLine(Total);
```

This prints `10`: zero is skipped, and the loop stops before adding `99`. Use `while` when the next iteration depends on a condition checked before each pass. Use `repeat` when the body must run at least once. Use a counted `for` for numeric bounds and `for ... in` for values from a collection or generator.

Declare accumulators before a loop when their values must survive between iterations. A local declared in a `repeat` body is initialized for each pass. A loop-body local is not a substitute for state carried from the previous pass. See [Loop-body declarations](../lexical-structure/compound-statements.md#loop-body-declarations).

## Syntax

```bnf
<Statement> ::= <Block Statement> | <If Statement> | <Case Statement> | <Loop Statement> | <Try Statement> | <Jump Statement> | <Synchronized Statement> | <Assembly Block> | <Assignment or Call> ";"
<Loop Statement> ::= <While Statement> | <Repeat Statement> | <For Statement>
<Jump Statement> ::= <Break Statement> | <Continue Statement> | <Exit Statement> | <Raise Statement> | <Yield Statement>
<Break Statement> ::= "break" ["(" (<Levels> | "exit") ")"] ["if" <Expression>] ";"
<Continue Statement> ::= "continue" ["(" (<Levels> | "exit") ")"] ["if" <Expression>] ";"
<Exit Statement> ::= "exit" ["*"] [<Expression>] ";"
<Raise Statement> ::= "raise" [<Expression>] ";"
<Yield Statement> ::= "yield" <Expression> ";"
```

The blocks `if`, `case`, the loops, and `try` are described in [Compound Statements](../lexical-structure/compound-statements.md). `asm` is described in [Portable Assembly](../assembly/index.md).

## Leave several loops

`break(n)` and `continue(n)` act on the `n`-th enclosing loop. `exit*` ends the whole program, with an optional exit code, even from inside a function.

```topaz
for var I in [1, 2, 3] do begin
  for var J in [1, 2, 3] do begin
    break(2) if J = 2;
    PrintLine("${I}-${J}");
  end;
end;
```

```text
1-1
```
