---
description: A title bar that can hold controls.
tags:
    - Standard Library
    - GUI
---

# Crystal Title Bar

`CrystalTitleBar` from `Crystal.TitleBar` is a title bar that the window draws itself, so it can hold controls. It takes the sizes and colors of the system title bar. On macOS the system close, minimize and zoom buttons stay.

Set its `Window` property to replace the system title bar, and put the bar first in the root panel of the window.

```topaz
use Core.GUI(Window, Panel, Application);
use Crystal.TitleBar(CrystalTitleBar);
use Crystal.Buttons(CrystalButton);

var MainWindow := Window();
MainWindow.Resize(640, 400);

var Bar := CrystalTitleBar();
Bar.Title := 'Trip planner';
Bar.Window := MainWindow;
Bar.AddControl(CrystalButton.New('Refresh'));

var Root := Panel();
Root.Update(#['Width': '100%', 'Height': '100%', 'Display': 'flex', 'FlexDirection': 'column']);
Root.AddChild(Bar);
MainWindow.AddElement(Root);
MainWindow.Show();
Application.Run();
```

## Members

| Member | Behavior |
|---|---|
| `Title`, `Subtitle` | Texts shown on the bar. |
| `Window` | The window that this bar belongs to. Assigning it hides the system title bar. |
| `AddControl(Control)`, `RemoveControl(Control)` | Put a Crystal control on the bar or take it off. |
| `AddView(View)` | Puts a system control, such as a `Button` or `TextBox`, on the bar. |
| `ContentAlign` | Where the controls stand: `left`, `center` (default) or `right`. |
| `Buttons` | Window buttons to draw: `-` minimize, `+` maximize, `x` close. |
| `CanResize` | When `false`, the maximize button is dimmed. |
| `Height` | At least 22. Setting it replaces the system height. |

A double click on a free part of the bar zooms the window.
