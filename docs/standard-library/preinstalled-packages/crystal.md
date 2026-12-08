---
tags:
    - Standard Library
    - GUI
---

# Crystal

Crystal adds higher-level desktop controls to [Core.GUI](../core-library/graphical-user-interface/index.md). Use `Core.GUI` to create the application window and run its event loop. Use Crystal when you need controls such as a code editor, a property grid, or a docking layout.

| Task | Modules |
|---|---|
| Build forms and menus | `Buttons`, `Boxes`, `Menus`, `Hints`, `Sliders`, `Status` |
| Organize application commands and panels | `Toolbars`, `Ribbon`, `Docking`, `Gallery` |
| Present and edit data or documents | `Views`, `Editor`, `Documents`, `RichText`, `RichLayout` |
| Share styling, resources, or layout logic | `Themes`, `Resources`, `Design`, `Attributes`, `Math` |

```topaz
use Core.GUI(Window, Application);
use Crystal.Buttons(CrystalButton);

var MainWindow := Window();
MainWindow.Title := 'Crystal example';
MainWindow.AddChild(CrystalButton.New('Refresh'));
MainWindow.Show();
Application.Run();
```

The window displays a button labeled **Refresh**. The label does not attach an action. Register a click handler when the button should update application state. This example requires a working desktop backend.
