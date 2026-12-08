---
tags:
    - Standard Library
    - Core Library
---

# Source Analysis and LSP

`Core.Language` analyzes Topaz source text for editors and other developer tools. Use `Diagnostics(Text)` or `Diagnostics(Text, Path)` to check source without running it. Supply the real file path when the editor has one.

```topaz
use Core.Language(Diagnostics);

PrintLine(Diagnostics('var Count := 42;').Size());
PrintLine(Diagnostics('var Count := ;').Size() > 0);
```

The first line is `0`, and the second is `true` because the second declaration has no initializer expression. Each diagnostic is a string with fields in the form `line|column|length|severity|message`. Line and column numbers are zero-based.

| Task | Entry points |
|---|---|
| Show syntax or structure | `Tokens`, `Symbols`, `Outline`, `Folds`, `FoldMap`, `Breadcrumb` |
| Offer editing assistance | `Complete`, `Hover`, `Signature`, `WordAt`, `Format` |
| Navigate source | `Definition`, `References`, `SymbolAt` |
| Surface annotations | `Diagnostics`, `DiagnosticsAsync`, `Lens`, `ParamHints`, `Sticky`, `Spans` |

These are editor-facing functions. Do not assume that all of them use the diagnostic record format.

## Work with Language Server Protocol messages

`Core.Lsp.Connection.New(Input, Output)` creates a framed JSON-RPC connection over streams. `Request` expects a response, while `Notify` does not. `Pump` processes incoming traffic. The `Client` component provides `Initialize`, document synchronization methods, `Shutdown`, and `Finish`. Dispose of peers when finished.

`Server.Handle(Document)` can process a parsed JSON-RPC message directly. Use it to test message handling without starting a transport. Use `Server.Run()` when the server should read and write messages on its connection. Keep protocol output separate from ordinary logs so log text does not damage the framing.
