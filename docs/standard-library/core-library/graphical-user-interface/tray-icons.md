---
description: Core.GUI.TrayIcon adds an entry to the Windows notification area, the macOS menu bar, or a Linux desktop tray.
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Tray Icons

`Core.GUI.TrayIcon` adds an entry to the Windows notification area, the macOS menu bar, or a Linux desktop tray. Use it for commands that should remain reachable without bringing the main window to the foreground. An icon does not keep a script running by itself. Keep the application event loop active and retain the tray object for as long as it is needed.

Use [Crystal.Toasts](../../preinstalled-packages/crystal/toasts.md) for notifications with input fields, buttons, or progress. A tray icon is not required for that API.

## Create an icon and attach a menu

Save an image named `tray.png` in the working directory before running this example.

```topaz
use Core.GUI(Application, ContextMenu, Graphic, TrayIcon, Window);
use Core.IO(PrintLine);

var MainWindow := Window();
MainWindow.Title := 'Tray example';

var Tray := TrayIcon();
var Picture := Graphic();
Picture.Load('tray.png');
Tray.Icon := Picture;
Tray.Tooltip := 'Tray example';
Tray.Events['Click'] := ^@VarArgs function(): Boolean;
  PrintLine('Tray activated');
  Result := true;
end;

var Menu := ContextMenu();
Menu.Add('Show window', ^@VarArgs function(): Boolean;
  MainWindow.Show();
  Result := true;
end);
Menu.Add('-');
Menu.Add('Quit', ^@VarArgs function(): Boolean;
  Tray.Visible := false;
  Application.Terminate();
  Result := true;
end);
Menu.Attach(Tray);

Tray.Visible := true;
MainWindow.Show();
Application.Run();
Tray.Visible := false;
```

Activation prints `Tray activated`. Open the icon's menu to show the window or quit. On Windows and GTK, the context-menu gesture opens the menu. On macOS, activation calls the click handler and then opens the attached menu. Keep a window or another way to quit if the desktop does not show tray entries.

## `TrayIcon` reference

| Member | Behavior |
|---|---|
| `TrayIcon()` | Creates an icon with `Visible` initially `false`. It is not a child of a window. |
| `Visible: Boolean` | Requests that the desktop show or remove the icon. Reading it returns the requested state, not confirmation that the desktop displayed the icon. |
| `Icon: Graphic` | The image used for the tray entry. Assign a loaded image for portability. In particular, the GTK backend does not create its status icon until it has a usable image. |
| `Tooltip: String` | The tooltip text, initially empty. Windows and GTK use it when the desktop displays a tooltip. |
| `Events` | Register callbacks by event name using the [GUI event handler convention](events.md). |
| `ContextMenu.Attach(Tray)` | Attaches the menu to the tray icon rather than to a window or control. |

| Event | When it is sent |
|---|---|
| `Click` | The icon is activated. |
| `contextmenu` | The Windows or GTK backend receives the context-menu gesture. |
| `dblclick` | The Windows backend receives a double-click. |
| `ToastClick` | The user activates a Windows tray balloon sent by `Notify()`. |
| `toastclose` | A Windows tray balloon closes, including after activation or timeout. |

### `TrayIcon.Notify(Title, Text[, Kind[, Timeout[, Icon]]]): Boolean`

Request a Windows shell balloon. `Kind` defaults to `0` (plain). Use `1` for information, `2` for warning, or `3` for error. `Timeout` is a requested duration in milliseconds and defaults to `5000` when omitted or nonpositive. Windows can override the duration. An optional `Graphic` supplies a custom balloon image, separate from the tray icon's own image.

`true` means the Windows shell accepted the request. It does not confirm that the balloon was visible. The macOS and GTK implementations return `false`. Use `Crystal.Toasts.Toast` if you need a cross-platform notification instead of a shell balloon.

## Compatibility

:::compatibility
{
  "Windows": [
    {"feature": "Tray icon", "support": "full", "version": "Windows notification area"},
    {"feature": "TrayIcon.Notify", "support": "full", "version": "Shell balloon"}
  ],
  "macOS": [
    {"feature": "Tray icon", "support": "full", "version": "Cocoa menu bar"},
    {"feature": "TrayIcon.Notify", "support": "no", "version": "Returns false"}
  ],
  "Linux": [
    {"feature": "Tray icon", "support": "full", "version": "GTK 3 desktop tray"},
    {"feature": "TrayIcon.Notify", "support": "no", "version": "Returns false"}
  ]
}
:::

On Linux, the desktop session must support GTK status icons. On Windows, check the notification area's overflow before assuming a visible icon failed to register.
