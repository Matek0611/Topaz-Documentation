---
icon: material/application-brackets-outline
description: Topaz Visual IDE (tvide), a graphical code editor, window designer and debugger for Windows, Linux and macOS.
tags:
    - Tools
    - GUI
    - Experimental
---

# Visual IDE

Topaz Visual IDE (`tvide`) is a graphical development environment for Topaz. It combines a code editor, a window designer, project management and a debugger in one application. It is written in Topaz and runs on Windows, Linux and macOS.

=== "Windows"

    ![Topaz Visual IDE on Windows with the Contacts window open in the designer, the project tree on the left and the properties of a button on the right](../../assets/images/examples/tvide-windows.png){ .screenshot loading=lazy }

=== "Linux"

    ![Topaz Visual IDE on Linux with the same window open in the designer](../../assets/images/examples/tvide-linux.png){ .screenshot loading=lazy }

=== "macOS"

    ![Topaz Visual IDE on macOS with a window open in the designer](../../assets/images/examples/tvide-designer.png){ .screenshot loading=lazy }

## Start the IDE

The IDE is in `tools/tvide` in the [Topaz folder](../index.md#the-topaz-folder). Start it from any folder with [`-m`](../command-line.md#run-programs-and-bundled-tools):

```bash
topaz -m tvide
```

To open files at the same time, add their paths:

```bash
topaz -m tvide Contacts.tpzproj MainForm.tpzw
```

The IDE needs a desktop session. For work in a terminal, use the [Terminal IDE](../terminal-ide.md).

![The start page with commands for a new file, a new window and a new project, and a list of recent files](../../assets/images/examples/tvide-start.png){ .screenshot loading=lazy }

## Main window

| Area | Purpose |
|---|---|
| Menus | **File**, **Edit**, **View**, **Project** and **Run** contain every command. |
| Quick access toolbar | The commands you use most. Choose them with the arrow at its end. |
| Ribbon | The **Home** page is always present. **Window design** and **Debugging** appear only when they apply. |
| Search box | Finds commands by name. Press ++ctrl+shift+p++. |
| Left panel | **Project** lists the open projects and their files. **Structure** outlines the active file. |
| Editor area | One tab for each open file. A window has a **Design** and a **Code** view. |
| Right panel | **Properties** of the selected control. |
| Bottom panel | **Output** of the program, **Messages** from the compiler and **Variables** of a paused program. |

## Appearance and language

The **View** menu switches between the light and dark theme and turns animations and editor aids on or off. The interface is available in English and Polish. It follows the system language until you choose one in **View** > **Language**.

## In this section

<div class="grid cards" markdown>

-   :material-code-braces: __[Code editor](code-editor.md)__

    Completion, navigation, refactoring and display options.

-   :material-application-edit-outline: __[Window designer](window-designer.md)__

    Place controls, set properties and arrange a layout.

-   :material-lightning-bolt-outline: __[Event handlers](event-handlers.md)__

    Connect controls to methods with `@Handles`.

-   :material-folder-cog-outline: __[Projects and builds](projects.md)__

    Create projects, set their options and build an executable.

-   :material-bug-outline: __[Debugging](debugging.md)__

    Set breakpoints, step through a program and inspect variables.

-   :material-puzzle-outline: __[Component packages](component-packages.md)__

    Add your own controls to the designer.

-   :material-keyboard-outline: __[Keyboard shortcuts](keyboard-shortcuts.md)__

    The default shortcut of every command.

</div>
