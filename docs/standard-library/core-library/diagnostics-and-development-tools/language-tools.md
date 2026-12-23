---
description: Core.Language analyzes Topaz source text for editors and other developer tools.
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
| `Members(Text): array of String` | Lists the declarations in the text with their members. Each entry is `depth\|line\|kind\|name\|signature`, with a zero-based line. Use it for a structure view. |
| `Resolve(Text, Line, Name): array of String` | Finds the declaration of `Name` as seen from a line. Returns the file, line and column. The file is empty when the declaration is in the same text. |
| `Provide(Path, Text)` | Makes the analysis read `Text` instead of the file at `Path`, for unsaved editor buffers. Pass an empty text to remove it. It does not affect what a running program imports. |

## Edit portable assembly

The language functions understand `@Assembly` functions and `asm` blocks as well as ordinary code. Inside assembly text they provide:

- **Highlighting:** `Tokens` marks labels as function names, instructions as keywords and registers as constants. A variable that happens to be named like a register stays a variable.
- **Hover:** `Hover` explains an instruction. On a register that carries a parameter, it names the parameter, for example `scale: Double`.
- **Signature help:** `Signature` shows the operands of the instruction you are typing.
- **Completion:** `Complete` offers the labels of the current block after a branch, and floating point registers after an instruction such as `fadd`. It marks the registers that carry parameters.
- **Navigation:** `Definition` leads from a branch target to its label.
- **Parameter hints:** `ParamHints` shows the parameter name next to each register until the register is overwritten.
- **Diagnostics:** a parameter that you use through its register is not reported as unused.

```topaz
use Core.Language(Hover, Signature, Complete);

const Source := '@Assembly' + #10 +
  'function Count(Values: array of Integer): Integer;' + #10 +
  '    len w1, [Values]' + #10 +
  '  again:' + #10 +
  '    cmp w0, w1' + #10 +
  '    b.lt again' + #10 +
  '    b ' + #10 +
  'end;' + #10;

PrintLine(Signature(Source, 4, 12)[0]);
PrintLine(Hover(Source, 2, 5)[1]);
PrintLine(Complete(Source, 6, 6).Size());
```

```text
cmp rn, rm | #imm
len rd, [name]
1
```

Lines and columns are zero-based. See the [instruction reference](../../../language-reference/assembly/instructions/index.md) for every instruction.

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
