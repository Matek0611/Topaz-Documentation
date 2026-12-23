---
icon: material/bug-outline
description: Set breakpoints, step through a program and inspect its variables in Topaz Visual IDE.
tags:
    - Tools
---

# Debugging

The debugger pauses a program at a breakpoint and shows the values of its variables.

![A console program paused at a breakpoint on line 27, with the values of three variables in the Variables panel](../../assets/images/examples/tvide-debugger.png){ .screenshot loading=lazy }

## Debug a program

1. Place the caret on a line and press ++f9++ to set a breakpoint.
2. Press ++ctrl+d++ to start the program. In the window designer, switch to the **Code** view first, because ++ctrl+d++ duplicates controls there.
3. When the program pauses, read the values in the **Variables** panel. Expand arrays and objects to see their contents.
4. Continue with one of the commands on the **Debugging** page of the ribbon.

| Command | Shortcut | Result |
|---|---|---|
| Resume | ++ctrl+d++ | Runs to the next breakpoint. |
| Step | ++ctrl+shift+i++ | Runs one statement and pauses again. |
| Stop | | Ends the program. |
| Breakpoint | ++f9++ | Adds or removes a breakpoint at the caret. |

A breakpoint on a line that can't pause, such as a blank line or a comment, moves to the next line that can.

## Limitations

- The program pauses only in its main file, not in other modules.
- **Step** goes to the next statement. There are no separate commands to step into or out of a function.
- Watch expressions aren't available.

To inspect bytecode, use the debugger of the [Terminal IDE](../terminal-ide.md).
