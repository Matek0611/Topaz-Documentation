---
icon: material/source-branch
tags:
    - Language Reference
    - Concurrency
---

# Concurrency

Topaz can run functions asynchronously using the interpreter's task pool. Calling an `@Async` function returns a task; call `Wait()` to obtain its result or observe its failure.

| Topic | Use it for |
|---|---|
| [Asynchronous functions](async-functions.md) | Start work, collect results, handle failures, and request cancellation. |
| [Synchronized statements](synchronized.md) | Protect shared state used by concurrent code. |
| [Task type](../inbuilt-types/tasks.md) | Look up task members and states. |

Concurrency does not make shared mutable state automatically safe. Protect every access participating in the same invariant, and avoid waiting for another task while holding the synchronization lock.
