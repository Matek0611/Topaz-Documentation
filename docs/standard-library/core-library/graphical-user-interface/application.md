---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
---

# GUI Application

Import `Application` from `Core.GUI` to access the application-wide event loop. `Application` is an existing library value, not a window type or an object you construct.

```topaz
use Core.GUI(Window, Application as App);

var MainWindow := Window();
MainWindow.Title := 'Topaz example';
MainWindow.Center();
MainWindow.Show();
App.Run();
```

Run the script from a graphical desktop. It opens a centered window titled **Topaz example**. `Show()` makes the window visible and `Run()` processes desktop events. Code placed after `Run()` is not setup code because it runs only after the loop returns.

Install application-level handlers through `App.Events` before starting the loop. Prefer handling an expected failure where it occurs, rather than routing every action error to a general application handler.

