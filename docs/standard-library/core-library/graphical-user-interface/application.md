---
tags:
    - Standard Library
    - Core Library
    - GUI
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

## Application members

| Member | Behavior |
|---|---|
| `Run()` | Runs the desktop event loop. Initialize windows, attach controls, and register callbacks before calling it. It returns when the application terminates. |
| `Terminate()` | Requests that the application exit. Use it for an explicit **Quit** command, such as a menu item on a tray application. |
| `Name: String` | Application name. Use `Window.Title` to set the caption of a specific window. |
| `Icon: String`, `IconImage: Graphic` | Supply an application icon by path or by an existing graphic. Use the corresponding window properties to set a window icon. |
| `Language: String`, `LanguageWarning: String` | Select the GUI language and inspect the read-only warning associated with language selection. |
| `SetTranslation(Language, Key, Text)` | Adds a localized string for a key. `SetTranslations(Language, Map)` registers several translations at once. |
| `Translate(Key[, Default]): String` | Looks up a string using the application language. Pass a default caption if the key might not have a translation. |
| `FontFamilies(): array of String` | Lists the font families of the system. |
| `Events` | Installs application-wide callbacks. See [handling callback errors](events.md#handle-errors-at-the-application-boundary). |

## Plan the application lifetime

Create windows and UI components on the GUI thread. Keep callbacks short so the event loop can redraw and receive input. If a button saves a file, report an expected failure in that callback rather than relying on a global error handler. Do not start a second event loop just to open another window. Use `Show()` from a callback and let the existing event loop process both windows.

The [Window reference](window.md) distinguishes hiding a secondary window from terminating the entire application.

