---
description: Core.GUI provides desktop windows, controls, drawing surfaces, and an application event loop.
icon: material/window-maximize
tags:
    - Standard Library
    - Core Library
    - GUI
---

# Graphical User Interface

`Core.GUI` provides desktop windows, controls, drawing surfaces, and an application event loop. Build a tree of components, show the top-level window, then run the application loop. Use [Application](application.md) for a complete starter script.

| Task | Reference |
|---|---|
| Start the event loop and own the application lifetime | [Application](application.md) |
| Configure a top-level window | [Window](window.md) |
| Handle high-DPI displays and monitor changes | [Display scaling (DPI)](window.md#display-scaling-dpi) |
| Build an interface from containers and controls | [Components](components.md) |
| Arrange and resize controls using block, flex, or grid | [Layout](components.md#lay-out-children) |
| Show, hide, or style scrollbars | [Scrollbars](components.md#scrollbars) |
| Share commands between buttons, menus, and toolbars | [Actions and Menus](actions-and-menus.md) |
| Draw on an image or implement a custom control | [Graphics and Custom Drawing](drawing.md) |
| Animate controls and values | [Animations](animations.md) |
| Play sound and video | [Media playback](media.md) |
| Respond to interaction | [Events](events.md) |
| Choose built-in or bundled controls | [System components](system-components.md) |
| Ask the user to choose files, fonts, or actions | [Native dialogs](dialogs.md) |
| Add a tray icon, attach a menu, or send a Windows tray balloon | [Tray Icons](tray-icons.md) |
| Display a notification with actions, input, or progress | [Crystal.Toasts](../../preinstalled-packages/crystal/toasts.md) |

:::compatibility
{
  "Windows": [
    {"feature": "Desktop GUI backend", "support": "full", "version": "Win32", "timeline": [[true, "Uses the Windows desktop backend. Test drawing and system integration on the target host.", ""]]}
  ],
  "macOS": [
    {"feature": "Desktop GUI backend", "support": "full", "version": "Cocoa", "timeline": [[true, "Uses the Cocoa desktop backend. Native interaction can differ from Windows.", ""]]}
  ],
  "Linux": [
    {"feature": "Desktop GUI backend", "support": "full", "version": "GTK 3. Needs the GTK runtime and a graphical session", "timeline": [[true, "Loads GTK 3 and its supporting libraries at runtime. A graphical desktop session is required.", ""]]}
  ]
}
:::

The table identifies the backend present in source rather than promising identical visuals or feature coverage. Test layout, input, and window behavior on each desktop you ship to.

For styled controls, component-based editors, docking, and ribbons, see the [Crystal component reference](../../preinstalled-packages/crystal/index.md). A built-in `Button` and a `CrystalButton` are different types. In particular, native controls typically use `Events['click']`, while many Crystal components expose an `OnClick` property.

