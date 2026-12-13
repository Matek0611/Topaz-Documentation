---
icon: material/application-edit-outline
status: new
description: Edit, run, and debug Topaz source in a terminal using the built-in IDE.
tags:
    - Tools
    - Terminal IDE
---

# Terminal IDE

The terminal IDE is a text-mode development environment built into the `topaz` executable. It provides a tabbed source editor, a Messages panel, an Output window for running programs, and a bytecode-level debugger. It needs no editor extension or graphical session, so it works over SSH and in plain terminals.

```powershell
topaz --tui
```

![The Topaz terminal IDE with a source code editor showing rest-live.tpz and a Messages panel](../assets/images/examples/ide.png){ loading=lazy }

## Start the IDE

| Command | Result |
|---|---|
| `topaz --tui` | Opens an empty, untitled editor tab. |
| `topaz --tui --module=app.tpz` | Opens `app.tpz` in the initial tab. Reports an error in Messages if the file does not exist. |
| `topaz --tui --code="PrintLine(1);"` | Opens the given text in a new untitled tab. |
| `topaz --tui --language=pl` | Starts with Polish menus and messages. See [Localization](localization.md). |

The IDE also accepts the packages, verbosity, and optimization options described in [Command-line interpreter](command-line.md). Programs started from the IDE use them.

## Layout

| Area | Purpose |
|---|---|
| Menu bar | **File**, **Edit**, **Run**, **View**, **Window**, and **Help**. Open it with the mouse or the keyboard (see [Settings](#settings)). |
| Source Code Editor | One tab per module. The **+** button on the tab strip adds an untitled module. Tabs show line numbers, syntax highlighting, and a status bar with `Line N, Column M` unless you disable them. |
| Messages | Docked at the bottom. Shows errors, warnings, and notifications. Use **Clear** and **Copy all** in its toolbar. Toggle it from **View**. |
| Output | Opens when you run a program. Shows the program's console output and accepts input when the program reads from the console. |
| Debugger | Opens for **Debug** and **Run to cursor**. See [Debug a program](#debug-a-program). |

Windows can be moved, resized, minimized, and cascaded from the **Window** menu. A modified tab shows a confirmation when you close it or exit unless you turn that off.

## Commands and shortcuts

On macOS, **Cmd** replaces **Ctrl**.

| Menu | Command | Shortcut |
|---|---|---|
| File | New Module | ++ctrl+n++ |
| File | Open | ++ctrl+o++ |
| File | Save | ++ctrl+s++ |
| File | Save As | ++ctrl+shift+s++ |
| File | Save All | ++ctrl+alt+s++ |
| File | Settings | none |
| File | Exit | ++ctrl+q++ |
| Edit | Copy, Cut, Paste | ++ctrl+c++, ++ctrl+x++, ++ctrl+v++ |
| Edit | Delete | none |
| Edit | Select All | ++ctrl+a++ |
| Edit | Find | ++ctrl+f++ |
| Edit | Find Next | ++ctrl+g++ |
| Edit | Replace | ++ctrl+h++ |
| Edit | Indent, Outdent | none |
| Run | Run | ++ctrl+r++ |
| Run | Run to cursor, Debug, Pause or Resume, Stop | none |
| View | Messages panel | none |
| Window | Cascade, Minimize, Maximize or Restore, Next, Previous, Restore minimized | none |
| Help | About | none |

Commands that need an open editor, a selection, or a running program are disabled when they do not apply. The editor's context menu offers Cut, Copy, Paste, Find, Replace, Indent, and Outdent.

## Run a program

**Run** (++ctrl+r++) compiles and runs the active tab in a background thread and opens the Output window. When a program waits for console input, such as `ScanLine()`, a `>` prompt appears in the Output window; type a line and press Enter. Compile and runtime errors appear in Messages. **Pause** suspends the run, **Stop** cancels it, and starting a second run while one is active reports a warning instead.

An untitled tab can be run without saving. A tab that has a file name is run using its current editor text, not the version on disk.

## Debug a program

**Debug** starts the program paused at its first bytecode instruction. **Run to cursor** pauses at the editor's current line. While paused, the Debugger window shows four tabs:

| Tab | Contents |
|---|---|
| Bytecode | The compiled instructions, the current instruction, and breakpoint markers. |
| Variables | Locals and parameters of each stack frame, with type and value. |
| Call Stack | Active frames with their state and source position. |
| Runtime | The argument stack and loaded modules. |

Select **Continue** to run on, or **Step** to execute one instruction and pause again. The debugger works on emitted bytecode, so a source line can span several steps, and [optimization levels](../language-reference/runtime/optimization.md) change what you see.

!!! note "Experimental"
    The debugger is a bytecode inspector, not a source-level debugger. It has no user-set source breakpoints, watch expressions, or expression evaluation. For source-level debugging, use an editor that supports it; the [editor extensions](../extensions/index.md) currently do not include a debugger either.

## Settings

Open **File > Settings**, change values, and select **Apply**. The IDE saves preferences to `topazx.ini` in the per-user application configuration directory and loads them at the next start.

| Tab | Setting | Notes |
|---|---|---|
| Language | English, Polski, System default | `--language` overrides it for one run. |
| Themes | Light (default), Dark, Dracula, Nord, Solarized Light/Dark, Monokai, Gruvbox Light/Dark, Tokyo Night, Catppuccin Mocha, GitHub Light/Dark, Ocean, Forest, One Dark/Light, Cobalt, Ayu Dark/Light, Material, Everforest, Synthwave, Night Owl, High Contrast | Applies to the whole IDE. |
| Editor | Show line numbers, Syntax highlighting, Show editor status bar | On by default. |
| Appearance | Show window border buttons, Enable keyboard menu access | Keyboard menu access lets you open menus without the mouse. |
| Behavior | Confirm closing modified tabs, Enable autosave | Autosave writes 2 seconds after you stop editing a tab that has a file name. |

Autosave has two modes. **Overwrite source file** saves over the file itself. **Write a recovery copy** writes `<file>.autosave` next to it and leaves the original untouched. Untitled tabs are never autosaved.

## Limits

- Interactive terminal capabilities determine mouse, color, and clipboard support. Use `--virtual-terminal` if formatting escape codes appear as plain text.
- There are no undo or redo commands in the menus.
- The IDE edits single modules. It does not manage projects or package manifests.
- The IDE is not a language server. For completion, hover, and diagnostics as you type, use an [editor extension](../extensions/index.md).
