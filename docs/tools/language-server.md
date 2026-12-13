---
icon: material/server-network-outline
status: new
description: The topaz-lsp language server, its capabilities, and how to use it from any editor.
tags:
    - Tools
    - Language Server
---

# Language server

`topaz-lsp` is a [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) server for Topaz. It analyzes source without running it and answers editor requests for diagnostics, completion, navigation, and formatting. The [Visual Studio Code](../extensions/vscode.md) and [IntelliJ IDEA](../extensions/intellij-idea.md) extensions start it for you. You can also connect it to any editor with LSP support.

```text
topaz-lsp [--packages=<directory>] [--language=en|pl|auto]
```

The server communicates over standard input and output using LSP framing (`Content-Length` headers and JSON-RPC 2.0 bodies). It has no network mode.

| Option | Effect |
|---|---|
| `-h`, `--help` | Print usage and exit. |
| `-w`, `--version` | Print `topaz-lsp 2026.1` (the build's version) and exit. |
| `-p`, `--packages` | Directory that contains package folders, as for the [interpreter](command-line.md#choose-the-package-directory). Ignored when it does not exist. |
| `-l`, `--language` | Language of diagnostic messages. See [Localization](localization.md). The default is `en`. |

## Capabilities

The server reports these capabilities during `initialize`. Text synchronization is incremental, and positions use UTF-16 offsets as the protocol requires.

| Feature | LSP request | Notes |
|---|---|---|
| Diagnostics | `textDocument/diagnostic` | Errors found while analyzing the document. No cross-file or workspace diagnostics. |
| Completion | `textDocument/completion` | Triggered by `.` and `@`. Items are not resolved lazily. |
| Hover | `textDocument/hover` | Information about the symbol under the cursor. |
| Signature help | `textDocument/signatureHelp` | Triggered by `(` and `,`. |
| Go to definition | `textDocument/definition` | |
| Find references | `textDocument/references` | The server does not declare inter-file dependencies, so treat results as limited to the open document. |
| Document highlight | `textDocument/documentHighlight` | |
| Rename | `textDocument/rename`, `prepareRename` | Same single-document limit as references. |
| Inlay hints | `textDocument/inlayHint` | |
| Document symbols | `textDocument/documentSymbol` | Outline. |
| Formatting | `textDocument/formatting` | Whole document. Indent width can be set in `initializationOptions`. |
| Folding ranges | `textDocument/foldingRange` | |
| Semantic tokens | `textDocument/semanticTokens/full` | Token types: `keyword`, `variable`, `operator`, `type`, `comment`, `number`, `string`, `function`, `property`, `enumMember`. No modifiers. |

Not provided: workspace symbols, code actions, call hierarchy, document links, and debugging. The [editor extensions](../extensions/index.md) inherit these limits.

## Connect another editor

Configure the editor to run `topaz-lsp` for files with the `.tpz` extension and to use standard input and output. To pass the package directory, add `--packages=<directory>` to the command.

A client must send these messages in order:

1. `initialize`, optionally with `initializationOptions` of `{ "indentWidth": 4 }`.
2. The `initialized` notification. The server rejects requests until it arrives and reports `initialized notification is required`.
3. `textDocument/didOpen` for each document, then incremental `didChange` notifications.
4. `shutdown` and `exit` when the editor closes.

!!! note "One open copy per file"
    Opening a document whose URI is already open is a protocol error (`InvalidParams`). Close it first.

## Troubleshooting

- **No diagnostics or completion.** Run `topaz-lsp --version` in a terminal to confirm that the executable starts, then check the path in the editor settings.
- **Imports from packages are unresolved.** Pass `--packages` with the directory that contains the package folders, not a single package. See [Packages](packages/index.md).
- **Messages in the wrong language.** Pass `--language=en` or `--language=pl`.
