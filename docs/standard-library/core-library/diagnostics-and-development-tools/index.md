---
description: These modules help you check that a program works and build tools that understand Topaz source.
icon: material/bug-outline
tags:
    - Standard Library
    - Core Library
---

# Diagnostics and Development Tools

These modules help you check that a program works and build tools that understand Topaz source.

## Reference

| Page | Module | Use it to |
|---|---|---|
| [Diagnostics](diagnostics.md) | `Core.Diagnostics`, `Core.Logging`, `Core.Reflection` | Assert invariants, write log records and inspect values and types at run time. |
| [Language tools](language-tools.md) | `Core.Language`, `Core.Lsp` | Check source without running it, complete, format and navigate code, and speak the Language Server Protocol. This includes portable assembly. |

## Choose a tool

- **A condition that must hold:** `AssertTrue` raises a catchable exception when it does not.
- **A record of what happened:** a `Logger` with a sink.
- **Tests for a package:** the [UnitTest](../../preinstalled-packages/unittest/index.md) package.
- **An editor or a linter:** `Core.Language` and `Core.Lsp`. The [language server](../../../tools/language-server.md) is built on them.

```topaz
use Core.Diagnostics(AssertTrue);

try
  AssertTrue(1 + 1 = 3, 'arithmetic broke');
except
  PrintLine(exception.&Message);
end;
```

```text
arithmetic broke
```
