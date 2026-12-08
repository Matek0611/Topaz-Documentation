---
tags:
    - Standard Library
    - Core Library
    - GUI
    - Development
---

# System Native Components

Import built-in desktop controls directly from `Core.GUI`. A control is available under the same Topaz name across supported backends, but its appearance and interaction may follow the host desktop.

| Use case | Built-in components |
|---|---|
| Display or edit text | `TextLabel`, `TextBox` |
| Trigger an action or choose a state | `Button`, `CheckBox`, `RadioButton`, `ToggleSwitch` |
| Display lists and hierarchies | `ComboBox`, `ListBox`, `ListView`, `TreeView` |
| Group or scroll content | `Panel`, `GroupBox`, `ScrollView`, `TabControl` |
| Present progress or choose a numeric value | `ProgressBar`, `Slider`, `SpinEdit` |
| Render custom content | `CustomControl`, `Canvas`, `Graphic` |

Use built-in controls when their existing behavior matches your needs. Bundled `Crystal` modules provide additional UI building blocks. They are separate package imports, such as `Crystal.Ribbon`, and require the package to be available to the interpreter.

