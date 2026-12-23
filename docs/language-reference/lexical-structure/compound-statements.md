---
description: Group statements and declarations into blocks.
icon: material/graph-outline
tags:
    - Lexical Structure
    - Language Reference
---

# Compound Statements

Compound statements group declarations or statements. Blocks begin with `begin` and end with `end`:

```topaz
begin
  var A := 1;
  var B := A + 1;
end;
```

## Conditions and loops

Use a single statement or a `begin` block after `then`, `else`, or `do`. Do not put a semicolon immediately before `else` after a simple expression statement.

```topaz
var Remaining := 3;
if Remaining > 0 then
  PrintLine('work available')
else
  PrintLine('nothing to do');

while Remaining > 1 do
  Remaining -= 1;

repeat
  Remaining -= 1;
until Remaining = 0;

for var I := 1..3 do
  PrintLine(I);

for var Item in ['one', 'two'] do
  PrintLine(Item);
```

`while` checks its condition before the body, so it can run zero times. `repeat` checks afterward, so it always runs at least once. Use `for ... in` when the items come from a collection or generator. Use a counted `for` when the bounds are known. See [Ranges](../inbuilt-types/ranges.md) for custom steps.

### Loop-body declarations

Declare a value before a loop when its state must carry across iterations. A variable declared inside a `repeat` body is initialized for each pass:

```topaz
var Passes := 0;
var Total := 0;
repeat
  Passes += 1;
  var Current := Passes;
  Total += Current;
until Passes = 3;
PrintLine(Total);
```

`Current` is local to the body and is initialized from the current `Passes` value each time. `Total` is declared outside so it can accumulate. The output is `6`.

Use `inline if Condition then Value else OtherValue` when you need a conditional expression rather than a statement.

### Skip an item or stop scanning

`continue` skips the rest of the current iteration. `break` leaves the loop. Both accept a trailing `if` condition. This scan ignores zero entries and stops at the first negative entry, so the total is `10` and `99` is never added.

```topaz
var Total := 0;
for var Entry in [4, 0, 6, -1, 99] do begin
  continue if Entry = 0;
  break if Entry < 0;
  Total += Entry;
end;
PrintLine(Total);
```

## Selection and exceptions

`case` evaluates its selector once. A branch may have comma-separated labels. Branches do not fall through, so no `break` is needed. An optional `else` handles unmatched values.

```topaz
case 2 of
  1: PrintLine('one');
  2, 3: PrintLine('two or three');
  else PrintLine('other');
end;
```

Use `except` to catch an exception, `except of Type:` for a typed handler, and `finally` for cleanup. A `try` can have both a handler and a `finally` block. In a handler, `exception` is the caught value.

```topaz
use Core.Diagnostics(AssertTrue);
try
  AssertTrue(false, 'example failure');
except of ERuntimeException:
  PrintLine(exception.&Message);
finally
  PrintLine('cleanup');
end;
```

Put recovery in `except` and unconditional cleanup in `finally`. If no typed handler matches, cleanup still runs before the exception propagates. A typed handler takes one statement, so wrap multiple recovery statements in `begin` and `end`.

See [Exceptions and Cleanup](exceptions.md) for rethrowing an exception and returning through `finally`.

## Synchronization

Use `synchronized` to protect a statement or block that accesses shared state. See [Synchronized Statements](../concurrency/synchronized.md) for lock scope, cleanup, and deadlock precautions.

## Syntax

```bnf
<Block Statement> ::= "begin" {<Statement> | <Declaration>} "end" ";"
<If Statement> ::= "if" <Expression> "then" <Statement> ["else" <Statement>]
<While Statement> ::= "while" <Expression> "do" <Statement>
<Repeat Statement> ::= "repeat" {<Statement>} "until" <Expression> ";"
<For Statement> ::= "for" <Counter> (<Counted Bounds> | "in" <Expression>) "do" <Statement>
<Counted Bounds> ::= ":=" <Expression> ".." <Expression> [":" <Expression>]
<Case Branch> ::= <Expression> {"," <Expression>} ":" <Statement>
<Try Statement> ::= "try" {<Statement>} (<Except Clause> [<Finally Clause>] | <Finally Clause>) "end" ";"
<Except Clause> ::= "except" ({<Statement>} | "of" <Typed Handler> {<Typed Handler>} ["else" {<Statement>}])
<Typed Handler> ::= <Type Name> {"," <Type Name>} ["as" <Name>] ":" <Statement> {<Statement>}
<Finally Clause> ::= "finally" {<Statement>}
```
