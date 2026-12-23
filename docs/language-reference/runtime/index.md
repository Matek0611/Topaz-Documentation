---
description: How the interpreter runs a program and how to configure it.
icon: material/cog-outline
tags:
    - Language Reference
    - Runtime
---

# Runtime

This section describes interpreter execution and runtime configuration rather than language syntax.

| Topic | Reference |
|---|---|
| Choose an interpreter optimization level | [Optimization Levels](optimization.md) |
| Follow source through parsing, bytecode, VM, and JIT paths | [How Topaz Works](../how-topaz-works.md) |
| Integrate native code or host the interpreter | [Extending and embedding](../extending-and-embedding.md) |

Native compilation depends on the interpreter build, CPU architecture, and eligible code. The optimization level does not guarantee that a function or loop will use a native path.
