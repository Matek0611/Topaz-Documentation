---
description: "Apply @Async to a function or method to schedule its body on the interpreter's task pool."
icon: material/function
tags:
    - Language Reference
    - Concurrency
---

# Asynchronous Functions

Apply `@Async` to a function or method to schedule its body on the interpreter's task pool. An async event prototype also produces a task when invoked. The call returns a `Task` for the eventual result rather than waiting synchronously for the function body to finish. The declared result type describes the value produced by the task, not the type returned directly by the call.

```topaz
@Async function DoubleValue(Value: Integer): Integer;
  exit Value * 2;
end;

var First: Task of Integer := DoubleValue(3);
var Second: Task of Integer := DoubleValue(4);
PrintLine(First.Wait() + Second.Wait());
```

Both calls are made before either wait. The output is `14`. The order in which the tasks complete is not specified. A task may already have completed by the time the caller examines it. Use `Wait()` rather than polling when the result is needed.

## Run many tasks and collect the results

Start every task first, keep the tasks in an array, and wait for them afterwards. Use `array of auto` to hold tasks.

```topaz
@Async function Square(N: Integer): Integer;
  exit N * N;
end;

var All: array of auto;
for var I in 1..5 do
  All.Add(Square(I));

var Sum := 0;
for var Item in All do
  Sum := Sum + Item.Wait();
PrintLine(Sum);
```

```text
55
```

## Handle a failure

An exception inside the function does not stop the caller when the task starts. The task becomes `faulted`, and the error is raised again when you call `Wait()`.

```topaz
@Async function Divide(N: Integer): Integer;
  exit 100 div N;
end;

var Good := Divide(4);
var Bad := Divide(0);
PrintLine(Good.Wait());
try
  PrintLine(Bad.Wait());
except
  PrintLine('failed: ', exception.&Message);
end;
PrintLine(Bad.Status);
PrintLine(Bad.IsDone);
PrintLine(Bad.Error);
```

```text
25
failed: EDivByZero: Division by zero
faulted
true
EDivByZero: Division by zero
```

A task that you never wait for can fail without anyone noticing. Wait for every task, or read its `Status`.

## Cancel a task

`Cancel()` asks the task to stop and returns `true` when the request was accepted. A later `Wait()` raises, and the status becomes `canceled`.

```topaz
@Async function Slow(Milliseconds: Integer): Integer;
  System.Sleep(Milliseconds);
  exit Milliseconds;
end;

var Job := Slow(300);
PrintLine(Job.Cancel());
try
  PrintLine(Job.Wait());
except
  PrintLine('canceled');
end;
PrintLine(Job.Status);
```

```text
true
canceled
canceled
```

## Declaration and arguments

The attribute may appear on the same line as the declaration or on a preceding line. An asynchronous function without a declared result type still returns a task that can be waited on. Nested asynchronous functions can access their enclosing scope, but shared mutable values need synchronization. The function body may call other async functions and wait on their tasks.

`ref` parameters are not permitted in an asynchronous function or asynchronous event prototype. Pass ordinary arguments instead. Do not rely on a reference parameter to update the caller. Generators cannot also be asynchronous.

```bnf
<Async Function> ::= "@Async" <Function Declaration>
<Task Type> ::= "Task" ["of" <Type Expression>]
```

## Results, failures, and cancellation

| Operation | Meaning |
|---|---|
| `Pending.Wait()` | Wait for completion and return the result. A failure or cancellation raises an exception. |
| `Pending.&Result` | Obtain the result, waiting if necessary. `&` escapes the `Result` keyword. |
| `Pending.Status` | Inspect `created`, `running`, `done`, `canceled`, or `faulted`. |
| `Pending.IsDone` | Check whether the task has reached a terminal state. |
| `Pending.Cancel()` | Request cancellation. The Boolean result reports whether the request was accepted. |
| `Pending.Error`, `Pending.ErrorCode` | Inspect error information after failure. |

Catch errors around `Wait()` when the caller can recover. Cancellation is a request, not a rollback: the task may already have performed side effects. Canceling a task that is waiting for another task does not cancel the task it is waiting for. Waiting inside an asynchronous function is supported, including nested task chains.

```topaz
var Pending := DoubleValue(21);
try
  PrintLine(Pending.Wait());
except of ERuntimeException:
  PrintLine(exception.&Message);
end;
```

Topaz uses task methods for waiting. `await` is not a Topaz keyword in the current interpreter. See [Tasks](../inbuilt-types/tasks.md) for the type reference and [Synchronized Statements](synchronized.md) for shared state.
