---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
---

# GUI Window

`Core.GUI.Window` is a top-level container. Create it with `Window()`, set `Title`, and attach the root content with `AddChild`. Use `Center()` to request centered positioning and `Show()` to display the window.

| Member | Role |
|---|---|
| `Title` | Text presented as the window title by the desktop. |
| `AddChild(Component)` | Attaches content to the window. |
| `Center()` | Requests centered placement. |
| `Show()` | Makes the window visible. It does not replace the application event loop. |

If the interface uses several controls, put them in a [container](components.md) and attach that container to the window. This keeps the layout separate from the top-level shell. For a complete script including the event loop, see [GUI Application](application.md).

