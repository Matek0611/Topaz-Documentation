---
description: Use an exception handler to recover from an operation that failed.
icon: material/alert-circle-outline
tags:
    - Language Reference
---

# Exceptions and Cleanup

Use an exception handler to recover from an operation that failed. Use `finally` to release resources regardless of whether an operation succeeded. These clauses serve different purposes and can be used together.

## Choose a handler

| Form | Behavior |
|---|---|
| `except` | Runs for any exception reaching the block. |
| `except of ERuntimeException:` | Runs when the exception matches the specified type. Wrap multiple recovery statements in a `begin` block. |
| `exception.&Message` | Reads the caught exception's message inside the handler. |
| `raise` | Rethrows the current exception from a handler. |
| `finally` | Runs when control leaves the protected code, including on an early function return or during exception propagation. |

### Rethrow a failure after recording it

```topaz
use Core.Diagnostics(AssertTrue);

try
  try
    AssertTrue(false, 'Invalid example state');
  except
    PrintLine('Recording failure');
    raise;
  finally
    PrintLine('Releasing resources');
  end;
except of ERuntimeException:
  PrintLine(exception.&Message);
end;
```

The program prints `Recording failure`, `Releasing resources`, and `Invalid example state` in that order. The inner handler does not turn a failure into success. Rethrowing lets the outer handler decide what to do next.

## Name the exception, list types, add a fallback

In a typed handler, `as Name` gives the exception a name, several types can be separated with commas, and `else` handles anything no earlier type matched.

```topaz
use Core.Diagnostics(AssertTrue);

try
  AssertTrue(false, 'first');
except of ERuntimeException as Problem:
  PrintLine(Problem.&Message = exception.&Message);
end;

try
  AssertTrue(false, 'second');
except of Integer, Boolean:
  PrintLine('not this one');
else
  PrintLine('fallback');
end;
```

```text
true
fallback
```

## Syntax

```bnf
<Try Statement> ::= "try" {<Statement>} (<Except Clause> [<Finally Clause>] | <Finally Clause>) "end" ";"
<Except Clause> ::= "except" ({<Statement>} | "of" <Typed Handler> {<Typed Handler>} ["else" {<Statement>}])
<Typed Handler> ::= <Type Name> {"," <Type Name>} ["as" <Name>] ":" <Statement> {<Statement>}
<Finally Clause> ::= "finally" {<Statement>}
<Raise Statement> ::= "raise" [<Expression>] ";"
```

## Return through `finally`

```topaz
function ReadExample(): Integer;
  try
    exit 42;
  finally
    PrintLine('Closing');
  end;
end;

PrintLine(ReadExample());
```

The output is `Closing` followed by `42`. Place cleanup in `finally` so a successful early return cannot bypass it. A common pattern is to acquire a resource before `try` and close it in `finally`. See [Streams](../../standard-library/core-library/files-streams-and-console/streams.md) for a resource example and [Compound Statements](compound-statements.md) for the `try` grammar.
