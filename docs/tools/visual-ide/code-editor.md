---
icon: material/code-braces
description: Completion, navigation, refactoring, templates and display options in the Topaz Visual IDE code editor.
tags:
    - Tools
---

# Code editor

The code editor opens each file in its own tab. It understands Topaz source, so navigation and renaming work on symbols and not on text.

![The code editor with folded block markers, usage counts beside declarations and parameter names in calls](../../assets/images/examples/tvide-editor.png){ .screenshot loading=lazy }

## Navigate

| Command | Shortcut | Result |
|---|---|---|
| Declaration | ++f12++ | Goes to the place where the symbol under the caret is declared. |
| Usages | ++alt+f7++ | Lists every use of the symbol. |
| Back, Forward | ++ctrl+alt+minus++, ++ctrl+alt+equal++ | Moves through the places you visited. |
| Line | ++ctrl+l++ | Goes to a line number. |
| Next problem, Previous problem | ++f2++, ++shift+f2++ | Moves between compiler messages. |

The **Structure** panel lists the declarations of the active file. Select one to go to it.

## Change code

| Command | Shortcut | Result |
|---|---|---|
| Actions | ++alt+enter++ | Offers the changes available at the caret. |
| Rename | ++shift+f6++ | Renames a symbol and its uses. |
| Format | ++ctrl+alt+l++ | Applies standard indentation and spacing. |
| Comment | ++ctrl+slash++ | Comments or uncomments the selected lines. |
| Find, Replace | ++ctrl+f++, ++ctrl+alt+f++ | Searches the active file. |

**Edit** > **Insert template** adds the skeleton of an `if`, `for`, `while`, `function`, `component` or `try` block.

## Check a program

**Check** compiles the active file without running it. Problems appear in the **Messages** panel and, when **Inline errors** is on, beside the line that caused them.

## Display options

Set these in the **View** menu.

| Option | Shows |
|---|---|
| Minimap | A small overview of the file at the right edge. |
| Sticky scroll | The declarations that contain the first visible line. |
| Breadcrumbs | The path of declarations to the caret. |
| Usage lens | The number of uses beside each declaration. |
| Parameter hints | Parameter names in calls. |
| Rendered docs | Documentation comments as formatted text. |
| Inline errors | Compiler messages beside the code. |
| Code folding | Markers that collapse a block. |
| Block colors | A tint behind nested blocks. |
| Ligatures | Combined glyphs for operators, if the font has them. Off by default. |

![The code editor in the dark theme](../../assets/images/examples/tvide-dark.png){ .screenshot loading=lazy }

## See also

- [Keyboard shortcuts](keyboard-shortcuts.md)
- [Language server](../language-server.md), for similar features in other editors
