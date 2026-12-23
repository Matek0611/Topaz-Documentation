---
description: Run the event loop and control an application that has windows.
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
| `Run()` | Runs the desktop event loop. Initialize windows, attach controls, and register callbacks before calling it. It returns when the last visible window closes or when you call `Terminate()`. |
| `Terminate()` | Requests that the application exit. Use it for an explicit **Quit** command, such as a menu item on a tray application. |
| `Name: String` | Application name. Use `Window.Title` to set the caption of a specific window. |
| `Icon: String`, `IconImage: Graphic` | Supply an application icon by path or by an existing graphic. Use the corresponding window properties to set a window icon. |
| `Language: String`, `LanguageWarning: String` | Select the GUI language and inspect the read-only warning associated with language selection. |
| `SetTranslation(Language, Key, Text)` | Adds a localized string for a key. `SetTranslations(Language, Map)` registers several translations at once. |
| `Translate(Key[, Default]): String` | Looks up a string using the application language. Pass a default caption if the key might not have a translation. |
| `FontFamilies(): array of String` | Lists the font families of the system. |
| `AddTask(Action)` | Adds an [action](actions-and-menus.md) to the application's system menu. This is the Dock menu on macOS and the window menu (++alt+space++) on Windows. |
| `ClearTasks()` | Removes the actions added with `AddTask`. |
| `Events` | Installs application-wide callbacks. See [handling callback errors](events.md#handle-errors-at-the-application-boundary). |

## Plan the application lifetime

Create windows and UI components on the GUI thread. Keep callbacks short so the event loop can redraw and receive input. If a button saves a file, report an expected failure in that callback rather than relying on a global error handler. Do not start a second event loop just to open another window. Use `Show()` from a callback and let the existing event loop process both windows.

Closing a window leaves the others open. The application ends when its last visible window closes. A program that lives in the [system tray](tray-icons.md) ends when you call `Terminate()`.

## Desktop functions

`Core.GUI` also exports functions that work with the desktop as a whole.

| Function | Behavior |
|---|---|
| `GetClipboardText(): String` | Returns the text on the clipboard. |
| `SetClipboardText(Text)` | Replaces the clipboard contents with text. |
| `GetClipboardRtf(): String` | Returns the clipboard contents as RTF. Available on Windows. Returns an empty string on other systems. |
| `SetClipboardRich(Text, Rtf)` | Puts plain text and an RTF version of it on the clipboard. The receiving program chooses one. |
| `GetWorkArea()` | Returns the screen area that isn't covered by the taskbar or Dock, as a map with the keys `Left`, `Top`, `Right` and `Bottom`. |
| `KeyPressed(Key): Boolean` | Reports whether a key is held down now. |
| `OpenUrl(Url)` | Opens an address in the default browser. |
| `NativeToastSupported(): Boolean` | Reports whether the system can show native notifications. See [Crystal.Toasts](../../preinstalled-packages/crystal/toasts.md). |

