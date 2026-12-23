---
description: Text editors, grids, trees and other data views.
tags:
    - Standard Library
    - GUI
---

# Crystal Editors, Data Views, and Docking

Use a Crystal editor when the native `TextBox` no longer fits. Use data views when the program needs its own row or cell model. Docking is a separate concern that organizes those controls into an application workspace.

## `CodeEditor`

Import `CodeEditor` and, for custom highlighting, `SyntaxHighlighter` from `Crystal.Editor`.

| Member | Behavior |
|---|---|
| `Text`, `GetText()`, `SetText(Text)` | Read or replace the plain source buffer. These methods work with text, not file paths. Open and save files separately. |
| `ReadOnly`, `ShowLineNumbers` | Control editability and gutter presentation. Read-only mode is a UI setting, not a file permission. |
| `Highlighter: SyntaxHighlighter` | Sets the highlighter and refreshes highlighting for the current buffer. |
| `CaretLine`, `CaretColumn` | Read the current caret location. `GetLine(Index)` reads a line from the text buffer. |
| `SelectAll()`, `SelectRange(Line, Column, Length)`, `SelectedText()` | Manipulate the editor selection and read the selected text. Line and column coordinates are zero-based. |
| `Undo()`, `Redo()`, `OnChange` | Undo or redo edits. Use `OnChange` to invalidate an application cache or update unsaved-change state. |

## `RichTextBox`

Import from `Crystal.Documents`. Use it for text with formatting rather than source-code editing.

| Member | Behavior |
|---|---|
| `Text`, `GetText()`, `SetText(Text)` | Work with the plain-text form. Do not use plain text as the interchange format when formatting must survive. |
| `LoadRtf(Rtf)`, `ToRtf(): String` | Load or serialize rich text as RTF content. These methods do not handle file I/O. |
| `SelectedText()`, `SelectionToRtf(): String` | Read only the current selection, with or without formatting. |
| `AppendText(Text, Size, Bold)`, `AppendBlock(Block)` | Append text with a size and weight or add an already configured `RichBlock`. |
| `CanUndo()`, `Undo()`, `Redo()` | Inspect undo availability or apply history. The undo and redo methods return whether an operation took place. |

## `ItemView`, `GridView`, and `PropertyGrid`

Import these components from `Crystal.Views`.

### `ItemView`

`Add(Text): ViewItem` creates a top-level entry and `AddTo(Parent, Text): ViewItem` creates a child. `Items` exposes the top-level entries. Use `AddColumn(Caption, Width)` for a column-based view. `Selected()` returns selected items. Keep the returned item when a command needs to refer to it by object rather than by a visible row position.

### `GridView`

`SetSize(Rows, Columns)` allocates the logical grid. `RowCount` and `ColumnCount` expose its size. Use zero-based row and column coordinates with `SetCell(Row, Column, Text)` and `GetCell(Row, Column)`. Reads outside the grid return an empty string and writes outside the grid have no effect. Check the dimensions if an empty string could otherwise mean either an invalid cell or valid empty content.

```topaz
use Crystal.Views(GridView);

var Routes := GridView();
Routes.SetSize(2, 2);
Routes.SetCell(0, 0, 'From');
Routes.SetCell(0, 1, 'To');
Routes.SetCell(1, 0, 'Warszawa');
Routes.SetCell(1, 1, 'Łuków');
PrintLine(Routes.GetCell(1, 0), ' -> ', Routes.GetCell(1, 1));
```

The output is `Warszawa -> Łuków`. Attach `Routes` to a window to display the grid.

![A "Routes" window with a GridView showing From and To in the first row and Warszawa and Łuków in the second](../../../assets/images/examples/crystal-gridview.png){ .screenshot loading=lazy width=360 }


### `PropertyGrid`

`SetTarget(Target)` replaces the object being inspected, clears the previous selection, and reloads the grid. `Reload()` refreshes the inspection data and `ClearTarget()` removes the inspected object. Use [Crystal's design metadata](design.md) to describe inspectable properties on components intended for this workflow. A property grid is not a general editor for arbitrary application data.

## `DockManager` and `DockPanel`

Import from `Crystal.Docking`. Pass a `Core.GUI.Panel` as each registered item's content. A dock manager arranges panel content and retains its own panel model.

| Member | Behavior |
|---|---|
| `AddDocument(Id, Title, Content): DockPanel` | Registers a document tab. Use a stable ID independent of the visible caption. |
| `AddPreviewDocument(Id, Title, Content): DockPanel` | Opens a preview in the main group, replacing the existing preview there if present. Use `AddDocument()` when opening another document must leave the current one in place. |
| `AddTool(Id, Title, Content, Side, Size): DockPanel` | Registers a tool on the `left`, `right`, `top`, or `bottom` edge with an initial size. The first tool on an edge creates a group. Later tools on that edge join the group as tabs. |
| `Panels`, `ActivePanel`, `Find(Id)`, `Activate(Panel)` | Browse registered panels, inspect the active panel, look up an ID, or activate a registered panel. |
| `ClosePanel(Panel)`, `DockBack(Panel)` | Close a panel or bring it back into the dock arrangement. `ClosePanel()` is a workspace operation, not a call to `Window.Close()`. |
| `SaveLayout(): String`, `LoadLayout(Text)` | Serialize or restore the panel arrangement, including groups, sizes, and floating state. This is layout data, not a saved copy of the editors inside the panels. |

Register all document and tool panels with the same IDs before restoring a saved layout. Store the document contents separately, and avoid using `|` or line breaks in panel IDs because the layout uses those delimiters.
