---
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

Both calls are made before either wait. The output is `14`; the order in which the tasks complete is not specified. A task may already have completed by the time the caller examines it. Use `Wait()` rather than polling when the result is needed.

## Declaration and arguments

The attribute may appear on the same line as the declaration or on a preceding line. An asynchronous function without a declared result type still returns a task that can be waited on. Nested asynchronous functions can access their enclosing scope, but shared mutable values need synchronization. The function body may call other async functions and wait on their tasks.

`ref` parameters are not permitted in an asynchronous function or asynchronous event prototype. Pass ordinary arguments instead; do not rely on a reference parameter to update the caller. Generators cannot also be asynchronous.

```bnf
<Async Function> ::= "@Async" <Function Declaration>
<Task Type> ::= "Task" ["of" <Type Expression>]
```

## Results, failures, and cancellation

| Operation | Meaning |
|---|---|
| `Pending.Wait()` | Wait for completion and return the result; a failure or cancellation raises an exception. |
| `Pending.&Result` | Obtain the result, waiting if necessary. `&` escapes the `Result` keyword. |
| `Pending.Status` | Inspect `created`, `running`, `done`, `canceled`, or `faulted`. |
| `Pending.IsDone` | Check whether the task has reached a terminal state. |
| `Pending.Cancel()` | Request cancellation; the Boolean result reports whether the request was accepted. |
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

Topaz uses task methods for waiting; `await` is not a Topaz keyword in the current interpreter. See [Tasks](../inbuilt-types/tasks.md) for the type reference and [Synchronized Statements](synchronized.md) for shared state.
