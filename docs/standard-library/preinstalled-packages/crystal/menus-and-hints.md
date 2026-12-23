---
description: Show Crystal context menus and rich hints with a title, text, picture and footer.
tags:
    - Standard Library
    - GUI
---

# Context menus and hints

`Crystal.Hints` provides a context menu and a hint that follow the [Crystal theme](index.md).

## `CrystalContextMenu`

```topaz
use Core.GUI(Window, Application as App);
use Crystal.Boxes(CrystalListBox);
use Crystal.Hints(CrystalContextMenu);

var MainWindow := Window();
MainWindow.Title := 'Contacts';
MainWindow.Resize(320, 240);

var Names := CrystalListBox();
Names.Items := ['Ada', 'Grace', 'Zofia'];
MainWindow.AddElement(Names);

var Menu := CrystalContextMenu();
Menu.AddItem('Rename', 'F2').OnClick := ^function();
  PrintLine('rename ', Names.SelectedText());
end;
Menu.AddSeparator();
Menu.AddCheck('Sort by name', true);

Names.OnContextMenu := ^function();
  Menu.Popup();
end;

MainWindow.Show();
App.Run();
```

| Member | Description |
|---|---|
| `AddItem(Caption[, Shortcut]): RibbonItem` | Adds a command. Assign `OnClick` of the returned item. The shortcut is only displayed. |
| `AddCheck(Caption, Checked): RibbonItem` | Adds an item with a check mark. |
| `AddSubmenu(Caption, Menu): RibbonItem` | Adds an item that opens another menu. |
| `AddLabel(Caption)`, `AddSeparator()` | Add a heading or a line. |
| `Popup()` | Opens the menu at the pointer. |
| `ShowAt(Anchor, X, Y)` | Opens the menu at a position in a panel. |
| `Close()`, `Clear()` | Close the menu or remove its items. |

For menus drawn by the operating system, use [`ContextMenu`](../../core-library/graphical-user-interface/actions-and-menus.md).

## `RichHint`

A hint window with a title, a text, an optional picture and a footer.

| Member | Description |
|---|---|
| `Title`, `Text`, `Footer` | The contents. |
| `SetGraphic(Graphic)`, `ImageSize` | A picture beside the text and its size. |
| `MaxWidth: Double` | The width at which text wraps. |
| `Placement: HintPlacement` | `Below` or `Above` the control. |
| `ShowOffset: Double` | Distance from the control. |
| `AutoHide: Integer` | Hides the hint after this many milliseconds. `0` keeps it open. |
| `ShowAt(Anchor, Left, Top, Right, Bottom)` | Shows the hint next to a rectangle in a panel. |
| `Hide()`, `Shown` | Hide the hint, or check whether it is visible. |
