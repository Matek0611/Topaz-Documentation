---
description: Use this reference to look up Topaz syntax, runtime behavior, and built-in APIs.
icon: material/book-open-page-variant
tags:
    - Language Reference
---

# Language Reference

Use this reference to look up Topaz syntax, runtime behavior, and built-in APIs. It describes the interpreter implementation, not a language tutorial or a promise that every native backend is available on every host.

## Find a language feature

| Area | Covers |
|---|---|
| [Introduction](introduction.md) | Program shape, core concepts, and a task-oriented reading map. |
| [Declarations](declarations/index.md) | Variables, constants, inferred and dynamic types, and type declarations. |
| [Statements](statements/index.md) | Executable forms and their detailed control-flow references. |
| [Lexical structure](lexical-structure/index.md) | Source files, tokens, comments, literals, strings, preprocessor directives, and exceptions. |
| [Operations](operations/index.md) | Arithmetic, logical and bitwise operations, comparisons, nil operators, and conversions. |
| [Built-in types](inbuilt-types/index.md) | Scalar types, collections, records, ranges, pointers, and tasks. |
| [Composition-oriented programming](composition-oriented-programming/index.md) | Functions, components, features, properties, events, and attributes. |
| [Concurrency](concurrency/index.md) | Async functions, tasks, synchronization, cancellation, and shared state. |
| [Runtime](runtime/index.md) | Optimization levels, execution paths, and host integration. |
| [Portable Assembly](assembly/index.md) | `asm` blocks, `@Assembly` functions, and the full instruction reference. |

## Runtime and integration

| Area | Covers |
|---|---|
| [How Topaz Works](how-topaz-works.md) | Parsing, bytecode, the VM, JIT compilation, and CPU architecture. |
| [Optimization levels](runtime/optimization.md) | The `-O` levels and their current effects. |
| [Extending and embedding](extending-and-embedding.md) | Native libraries, the host API, and embedding Topaz. |
| [Standard library](../standard-library/index.md) | Built-in `Core` modules and separately loaded packages. |

## How to read API references

The grammar and behavior sections describe what the current interpreter accepts. A module or platform table distinguishes API presence from native backend availability. Follow its links for required libraries, tested operations, and platform-specific limits. When documenting a behavior that depends on a backend, validate it on the target operating system and architecture rather than inferring it from a successful import.
