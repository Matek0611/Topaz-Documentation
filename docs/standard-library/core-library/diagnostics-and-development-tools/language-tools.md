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
| Show syntax or structure | `Keywords`, `Tokens`, `Symbols`, `Outline`, `Folds`, `FoldMap`, `Breadcrumb` |
| Offer editing assistance | `Complete`, `Hover`, `Signature`, `WordAt`, `Format` |
| Navigate source | `Definition`, `References`, `SymbolAt` |
| Surface annotations | `Diagnostics`, `DiagnosticsAsync`, `Lens`, `ParamHints`, `Sticky`, `Spans` |

These are editor-facing functions. Do not assume that all of them use the diagnostic record format.

### Build editor suggestions and source views

| Function | Contract |
|---|---|
| `Keywords(): array of String` | Returns the editor's keyword vocabulary in lowercase. Each array entry is a word, not a delimited record. It is based on the interpreter's lexer keyword list and includes editor-specific additions. |
| `WordAt(Text, Line, Column): String` | Reads the word at a source position. Use it when you only need the token text rather than symbol information. |
| `Complete(Text, Line, Column): array of String` | Returns context-aware completion records. Use it instead of `Keywords()` when symbols and members should be suggested as well. |
| `Format(Text, Width): String` | Returns formatted source text without running it. |

## Work with Language Server Protocol messages

`Core.Lsp.Connection.New(Input, Output)` creates a framed JSON-RPC connection over streams. `Request` expects a response, while `Notify` does not. `Pump` processes incoming traffic. The `Client` component provides `Initialize`, document synchronization methods, `Shutdown`, and `Finish`. Dispose of peers when finished.

`Server.Handle(Document)` can process a parsed JSON-RPC message directly. Use it to test message handling without starting a transport. Use `Server.Run()` when the server should read and write messages on its connection. Keep protocol output separate from ordinary logs so log text does not damage the framing.

### Connection and server contracts

| Member | Role |
|---|---|
| `Connection.New(Input, Output)` | Creates a protocol connection over two streams. Use a transport when requests come from another process or editor. |
| `Connection.Request(Method, Params)` | Sends a request and returns an object representing the pending response. |
| `Connection.Notify(Method, Params)` | Sends a message that does not receive a response. |
| `Server.Handle(Document)` | Processes one JSON-RPC message without transport framing. A handled notification yields a JSON null document. |
| `Server.State` | Reports the server lifecycle state. A new server is `Created`, `initialize` moves it to `Initializing`, and `initialized` moves it to `Running`. |

### Verify an initialization exchange

```topaz
use Core.Lsp(Server);
use Core.Json(Document);

var Host := Server();
var Initialize := Document.Parse('{"jsonrpc":"2.0","id":"start","method":"initialize","params":{"capabilities":{}}}');
var Reply := Host.Handle(Initialize);
PrintLine(Reply.Root['id'].AsString());
PrintLine(Reply.Root['result']['capabilities']['positionEncoding'].AsString());
PrintLine(Host.State);
```

The output is `start`, `utf-16`, and `Initializing`. The response preserves the request ID. The negotiated position encoding is for LSP positions, not UTF-8 byte offsets. See [Extensions](../../../tools/extensions/index.md) to use these features through an editor rather than implementing a client.
