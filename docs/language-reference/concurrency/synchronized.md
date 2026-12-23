---
description: synchronized executes a statement or block while holding the interpreter VM's synchronization lock.
icon: material/lock-outline
tags:
    - Language Reference
    - Concurrency
---

# Synchronized Statements

`synchronized` executes a statement or block while holding the interpreter VM's synchronization lock. All synchronized sections in the same VM use the same lock, even when they occur in different functions. It is not a separate lock per variable or per block.

```topaz
var Count := 0;

@Async function AddOne();
  synchronized begin
    Count += 1;
  end;
end;

var First := AddOne();
var Second := AddOne();
First.Wait();
Second.Wait();
PrintLine(Count);
```

The output is `2`. Each increment is protected, and both tasks finish before the final read. A single statement may be used without `begin` and `end`:

```topaz
synchronized Count += 1;
```

## Example: many tasks, one total

Without `synchronized`, concurrent updates of one variable can be lost. Wrap every update in the section, then wait for all tasks before reading the result.

```topaz
var Total := 0;

@Async function Add(N: Integer);
  synchronized begin
    Total := Total + N;
  end;
end;

var Jobs: array of auto;
for var I in 1..100 do
  Jobs.Add(Add(I));
for var Job in Jobs do
  Job.Wait();
PrintLine(Total);
```

```text
5050
```

## Lock scope and cleanup

- Protect all concurrent reads and writes that must agree on an invariant. An unprotected access does not acquire the lock.
- Keep the protected section short. Unrelated synchronized sections in the same VM contend for the same lock.
- Do not wait for a task inside a synchronized section if that task may need the lock: the waiter can prevent the task from completing.
- The lock is released when execution leaves the section, including on an exception or an early `exit`, `break`, or `continue`.
- This is an in-process VM lock, not a cross-process file lock or a guarantee about independent interpreter instances.

## Syntax

```bnf
<Synchronized Statement> ::= "synchronized" (<Statement> | "begin" {<Statement> | <Declaration>} "end" ";")
```

See [Asynchronous Functions](async-functions.md) for starting and waiting on tasks and [Exceptions and Cleanup](../lexical-structure/exceptions.md) for exception handling.
