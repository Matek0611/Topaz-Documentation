---
description: "Calling a function marked @Async schedules its body and returns a task."
icon: material/format-list-bulleted-type
tags:
    - Build-in Type
    - Language Reference
---

# Tasks

Calling a function marked `@Async` schedules its body and returns a task. The function's declared result type is the type produced by `Wait()`, not the task type itself. See [Asynchronous Functions](../concurrency/async-functions.md) for declaration and concurrency rules:

```topaz
@Async function Work(Value: Integer): Integer;
  Result := Value * 2;
end;

var Pending: Task of Integer := Work(21);
PrintLine(Pending.Wait());
```

`Task of T` names a task whose result has type `T`. Use `Task` without a result type when the type is not part of the declaration. A task exposes these members:

| Member | Behavior |
|---|---|
| `Wait()` | Waits for completion and returns the result, or raises on failure or cancellation. |
| `Cancel()` | Requests cancellation and returns whether the request was accepted. |
| `Status` | Returns `created`, `running`, `done`, `canceled`, or `faulted`. |
| `IsDone` | Indicates whether the task has reached a terminal state. |
| `&Result` | Waits for and returns the result, like `Wait()`. Escape `Result` because it is a keyword. |
| `Error`, `ErrorCode` | Expose failure details after the task faults. |

Tasks are produced by `@Async` functions, methods, and async event prototypes. Topaz does not use an `await` expression: call `Wait()` or read `&Result`. See [Asynchronous Functions](../concurrency/async-functions.md) for scheduling and cancellation behavior.

## Start independent work before waiting

Create each task before waiting for any result. That gives the interpreter the opportunity to execute independent tasks concurrently. The order of the `Wait()` calls controls how you collect results, not which task finishes first.

```topaz
@Async function Square(Value: Integer): Integer;
  exit Value * Value;
end;

var First := Square(3);
var Second := Square(4);
var Combined := First.Wait() + Second.Wait();
PrintLine(Combined);
```

The script prints `25` regardless of completion order. Handle failures around `Wait()` or `&Result`, where the task's error is propagated to the caller. Cancellation is a request rather than a guarantee that work never ran. In particular, do not use `Cancel()` to undo side effects.

## Check a task without blocking

`IsDone` and `Status` read the task's state and return immediately, while `Wait()` blocks until the task finishes.

```topaz
@Async function Square(Value: Integer): Integer;
  exit Value * Value;
end;

var Pending := Square(7);
PrintLine(Pending.Wait());
PrintLine(Pending.IsDone);
PrintLine(Pending.Status);
```

```text
49
true
done
```

Use `Status` to tell the final states apart: `done` for a result, `faulted` for an error (read it from `Error`), and `canceled` after `Cancel()`. See [Asynchronous functions](../concurrency/async-functions.md#handle-a-failure) for failure and cancellation examples.

## Syntax

```bnf
<Async Attribute> ::= "@Async"
<Async Function> ::= <Async Attribute> <Function Declaration>
<Task Type> ::= "Task" ["of" <Type Name>]
<Task Wait> ::= <Expression> "." "Wait" "(" ")"
```