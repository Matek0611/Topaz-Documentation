---
icon: material/application-brackets-outline
description: tvide, the graphical code editor, window designer and debugger written in Topaz.
tags:
    - Tools
    - GUI
    - Experimental
status: new
---

# Visual IDE

!!! note "Experimental"
    The Visual IDE is new and still changing. See [Limits](#limits).

Topaz Visual IDE (`tvide`) is a graphical source editor and form designer written in Topaz. It lives in `tools/tvide` in the [Topaz folder](index.md#the-topaz-folder). Start it with the interpreter, optionally with files to open:

```bash
topaz release/tools/tvide
```

Giving `topaz` a folder runs the `main.tpz` inside it. The IDE needs a desktop session.

![The window designer in Topaz Visual IDE: the component ribbon, the project tree, a window with a selected button, and the property grid](../assets/images/examples/tvide-designer.png){ .screenshot loading=lazy }

## Features

- Tabbed code editor with completion, navigation, rename and formatting.
- Ribbon with menus and a configurable quick access toolbar. The **Window design** and **Debugging** tabs appear only when they apply.
- Window designer. `Name.tpzw` holds the design and event bindings. `NameDesign.tpz` is generated from it and replaced on every save. `Name.tpz` is yours and holds the event handlers.
- Run, check, messages, and a debugger with breakpoints, stepping and a variables tree.
- English and Polish interface. The language follows the system unless you choose one in the **View** menu.
- Component packages, installed from the **Components** menu. A package gives a component its palette picture with a `<Component>Icon()` function that returns SVG, or with `icons/<Component>.svg`.

## Projects

A project is a `Name.tpzproj` file. Create console, GUI and package projects from the **Project** menu. Several projects can be open at once, next to files that belong to none. Project options set the main file, output, optimization, extra files and packages, run arguments, working folder, and the application's version, identifier, copyright and icon.

**Build executable** writes a [standalone executable](standalone-executables.md). A `package.tpk` file opens in the package editor, where you can add units and components, compile, install and export.

## Limits

- The debugger works on an instrumented copy of the program. It stops only in the main program file, **Step** goes to the next statement, and there are no watch expressions.
- Non-visual components and custom containers cannot be designed yet.
- Code generated for an installed component refers to it by an absolute path on your machine.
- In the dark theme some designer preview text is hard to read on a light form.

For the text-mode environment, see the [Terminal IDE](terminal-ide.md).
