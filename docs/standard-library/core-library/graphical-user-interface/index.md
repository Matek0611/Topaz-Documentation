---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
---

# Graphical User Interface

`Core.GUI` provides desktop windows, controls, drawing surfaces, and an application event loop. Build a tree of components, show the top-level window, then run the application loop. Use [Application](application.md) for a complete starter script.

| Task | Reference |
|---|---|
| Start the event loop and own the application lifetime | [Application](application.md) |
| Configure a top-level window | [Window](window.md) |
| Build an interface from containers and controls | [Components](components.md) |
| Respond to interaction | [Events](events.md) |
| Choose built-in or bundled controls | [System components](system-components.md) |
| Ask the user to choose files, fonts, or actions | [Native dialogs](dialogs.md) |

:::compatibility
{
  "Windows": [{"feature": "Desktop GUI backend", "support": "partial", "version": "Win32", "timeline": [[true, "Uses the Windows desktop backend. Test drawing and system integration on the target host.", ""]]}],
  "macOS": [{"feature": "Desktop GUI backend", "support": "partial", "version": "Cocoa", "timeline": [[true, "Uses the Cocoa desktop backend. Native interaction can differ from Windows.", ""]]}],
  "Linux": [{"feature": "Desktop GUI backend", "support": "partial", "version": "GTK 3", "timeline": [[true, "Loads GTK 3 and its supporting libraries at runtime. A graphical desktop session is required.", ""]]}]
}
:::

The table identifies the backend present in source rather than promising identical visuals or feature coverage. Test layout, input, and window behavior on each desktop you ship to.

