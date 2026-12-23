---
description: Start with a script that prints one line, then build a console program that accepts input and a desktop program that reacts to a button click.
title: Get started
hide:
    - navigation
    - tags
---

# Get started

Start with a script that prints one line, then build a console program that accepts input and a desktop program that reacts to a button click. Along the way, you will use variables, arrays, functions, methods, and components.

## 1. Set up Topaz

### Download and check the interpreter

Open the [Download page](download.md) and choose a release for your operating system and processor architecture. Unpack the archive and keep its folders together, because `topaz` looks for `packages` next to `bin`. Open a terminal in the `bin` folder and check that the interpreter starts.

=== "Windows PowerShell"

    ```powershell
    .\topaz.exe --version
    ```

=== "macOS or Linux"

    ```sh
    ./topaz --version
    ```

The interpreter prints its version and exits. If you already have Topaz on your `PATH`, you can use `topaz` instead of the relative executable path in the commands below.

### Choose where to edit

Any editor that saves plain text can create Topaz scripts. Save them with the `.tpz` extension, not `.txt`. You can also use the terminal IDE with `--tui` or configure a [Topaz editor extension](tools/extensions/index.md) for Visual Studio Code or IntelliJ IDEA.

The examples assume the script is in the current directory. If you keep your scripts elsewhere, pass a path to the script and quote paths that contain spaces.

## 2. Write and run a program

### Create `hello.tpz`

Save this program as `hello.tpz`:

```topaz
const Name := 'Jan Kowalski';
PrintLine('Hello, ', Name, '!');
```

### Run the script

=== "Windows PowerShell"

    ```powershell
    .\topaz.exe hello.tpz
    ```

=== "macOS or Linux"

    ```sh
    ./topaz hello.tpz
    ```

Expected output:

```text
Hello, Jan Kowalski!
```

### Understand each part

| Syntax | Meaning |
|---|---|
| `const Name := 'Jan Kowalski'` | Defines a name for a value that does not change. Use `var` for a value that your program needs to update. |
| `'Jan Kowalski'` | A `String` literal. Single quotes delimit the text and are not printed. |
| `PrintLine('Hello, ', Name, '!')` | Calls a global function. It writes the three arguments in order and ends the line. It does not insert spaces between arguments, so the first string contains the space after the comma. |
| `;` | Terminates the declaration or statement in this example. |

Change `Jan Kowalski` to your own name and run the file again. If the output does not change, save the file and check that the command is running the copy you edited.

## 3. Use a built-in module

### Declare and call a function

Create `greeting.tpz` next to your first program. Import `Trim` to remove leading and trailing spaces from a name:

```topaz
use Core.Text(Trim);

function Greeting(Name: String): String;
  Result := 'Hello, ' + Trim(Name) + '!';
end;

PrintLine(Greeting('  Zofia  '));
```

Run the same command as before, replacing `hello.tpz` with `greeting.tpz`. The program prints `Hello, Zofia!`.

### Read the function signature

| Part | Meaning |
|---|---|
| `use Core.Text(Trim)` | Makes the named function `Trim` available in this file. `Core.Text` is built into the interpreter and does not need `-p`. |
| `Name: String` | Declares a parameter named `Name` whose value is text. The argument in the call is `'  Zofia  '`. |
| `): String` | Declares a text return value. |
| `Trim(Name)` | Returns the text with surrounding whitespace removed. It does not remove spaces inside the name. |
| `Result := ...` | Sets the value returned to the caller. It does not print that value. The outer `PrintLine` call displays it. |

Try a name such as `'  Zofia Wiśniewska  '`. `Trim` preserves the space between the first and last names. See [Functions](language-reference/composition-oriented-programming/functions.md) for declaration syntax and [Text Operations](standard-library/core-library/text-and-encoding/text.md) for other text helpers.

## 4. Build an interactive console program

### Collect names until the user enters a blank line

Save this program as `names.tpz`. It reads one name per line, ignores surrounding whitespace, and prints the accepted names in sorted order.

```topaz
use Core.Text(Trim);

var Names: array of String;

while true do begin
  Print('Name (blank to finish): ');
  var Name := Trim(ScanLine());
  if Name = '' then
    break;
  Names.Add(Name);
end;

if Names.Size() = 0 then begin
  PrintLine('No names entered.');
end else begin
  PrintLine('Names (', Names.Size(), '):');
  for var Name in Names.Sorted() do
    PrintLine('- ', Name);
end;
```

### Try both paths

Run `names.tpz`, type `Zofia` and `Jan` on separate lines, then press Enter on an empty line. An interactive transcript looks like this:

```text
Name (blank to finish): Zofia
Name (blank to finish): Jan
Name (blank to finish):
Names (2):
- Jan
- Zofia
```

On a second run, press Enter at the first prompt. The program prints `No names entered.`. A line containing only spaces also stops the loop because the check happens after `Trim`. Repeating a name keeps both entries because sorting does not remove duplicates.

### Types, functions, and methods used here

| Name | Kind | Input and behavior |
|---|---|---|
| [`String`](language-reference/inbuilt-types/strings.md) | Type | Represents text. `''` is an empty string. |
| [`Boolean`](language-reference/inbuilt-types/booleans.md) | Type | Represents `true` or `false`. Comparisons such as `Name = ''` produce a Boolean. |
| [`array of String`](language-reference/inbuilt-types/arrays.md) | Type | Holds a variable number of strings. The declared array starts empty and grows as names are added. |
| [`Print`](standard-library/core-library/files-streams-and-console/console.md#print) | Global function | Writes its arguments without a newline. This keeps the cursor on the prompt line. |
| [`ScanLine()`](standard-library/core-library/files-streams-and-console/console.md#scanline) | Global function | Reads a line from standard input and returns its text without the line break. |
| `Names.Add(Name)` | Array method | Appends one string to the existing array. |
| `Names.Size()` | Array method | Returns the number of entries. Use it to distinguish an empty array before indexing into it. |
| `Names.Sorted()` | Array method | Returns a sorted array without changing the order in `Names`. |

A method is called on a value, such as `Names.Add(Name)`. A global function is called by name, such as `ScanLine()`. The `for ... in` loop visits each element without needing an index.

## 5. Load a preinstalled package

### Import a package module

Unlike `Core` modules, preinstalled packages are loaded from source files. Create `events.tpz` to try the event helpers from `AppKit`:

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('document.saved'));
```

`AppKit` is the package, `Events` is a module in that package, and `SubscriberCount` is the imported function. It takes an event name as a string and returns the number of handlers currently registered for that name. It does not register a handler or publish an event. Run the script the same way as `hello.tpz`. It prints `0` because nothing has subscribed to `document.saved`.

### Set the package directory when discovery fails

Pass `-p` followed by the directory containing the package folders, not the `appkit` folder itself. The commands below assume a `packages` directory in the current working directory. Substitute its actual path if it is elsewhere. In the Topaz folder, it is `packages`.

=== "Windows PowerShell"

    ```powershell
    .\topaz.exe -p .\packages events.tpz
    ```

=== "macOS or Linux"

    ```sh
    ./topaz -p ./packages events.tpz
    ```

See [Preinstalled Packages](standard-library/preinstalled-packages/index.md) for Crystal desktop controls, application helpers, C bindings, and platform-specific APIs.

## 6. Build a desktop counter

This optional example requires a supported [desktop backend](standard-library/core-library/graphical-user-interface/index.md). Use a graphical session rather than a headless terminal. The program uses only `Core.GUI`, so it does not depend on a preinstalled package.

### Create the controls and wire the click handler

Save this program as `counter.tpz`:

```topaz
use Core.GUI(Window, Panel, TextLabel, Button, Application as App);

var Clicks: Integer := 0;
var MainWindow := Window();
MainWindow.Title := 'Click counter';

var Content := Panel();
Content.Update(#['Display': 'flex', 'FlexDirection': 'column',
  'Padding': 12, 'Gap': 8, 'Width': '100%', 'Height': '100%']);

var Status := TextLabel();
Status.Text := 'Clicks: 0';
var Increment := Button();
Increment.Text := 'Add one';

Increment.Events['Click'] := ^@VarArgs function(): Boolean;
  Clicks += 1;
  Status.Text := 'Clicks: ' + String(Clicks);
  Result := true;
end;

Content.AddChild(Status);
Content.AddChild(Increment);
MainWindow.AddElement(Content);
MainWindow.Show();
App.Run();
```

### Run it and check the result

Run `counter.tpz` the same way as the other scripts. A window titled **Click counter** displays **Clicks: 0**. Select **Add one** twice and the label should show **Clicks: 2**. The click handler updates the existing label rather than creating a new one. Restarting the program resets the counter because the value is stored only in memory.

<div class="screenshot-row" markdown>
![The Click counter window before any clicks, showing "Clicks: 0" above an "Add one" button](assets/images/examples/counter-initial.png){ .screenshot loading=lazy width=360 }
![The Click counter window after two clicks, showing "Clicks: 2"](assets/images/examples/counter-clicked.png){ .screenshot loading=lazy width=360 }
</div>
*The counter on launch (left) and after selecting **Add one** twice (right).*


### Components and lifecycle

| Name | Role |
|---|---|
| [`Window()`](standard-library/core-library/graphical-user-interface/window.md) | Creates the top-level window. `Title` sets its caption and `Show()` makes it visible. |
| [`Panel()`](standard-library/core-library/graphical-user-interface/components.md) | Groups the controls and manages their layout. `Update` applies the property map. `AddChild` attaches each control to the panel. |
| `TextLabel()` | Creates a display-only control. Assign `Status.Text` whenever the displayed count changes. |
| `Button()` | Creates a control the user can activate. Assign the visible label through `Text` and the behavior through the `Click` entry in `Events`. |
| [`Events['Click']`](standard-library/core-library/graphical-user-interface/events.md) | Stores the callback. The `^` introduces an anonymous function and `@VarArgs` lets it accept arguments supplied by the event source. This callback does not need to read them. |
| [`App.Run()`](standard-library/core-library/graphical-user-interface/application.md) | Starts the application event loop. Finish constructing the window and installing handlers before calling it. Code after it runs only when the loop returns. |

## If a command fails

| What you see | What to check |
|---|---|
| The terminal cannot find `topaz` | Use the relative executable path shown for your shell, or add the executable's directory to `PATH`. |
| The interpreter cannot open the script | Check the working directory and the full file extension. Some editors save plain-text files as `hello.tpz.txt`. |
| A source error points to a line and column | Start with the first reported error. Check the indicated line and the preceding line for an unmatched quote, missing punctuation, or a misspelled name. |
| An import cannot be resolved | Check the module and imported name. For a preinstalled package, check that the directory supplied to `-p` contains the package folder. |
| The console program appears to pause after a prompt | `ScanLine()` is waiting for input. Press Enter to submit the current line. |
| The window does not appear or respond | Check the desktop backend first. Verify that the program attaches the controls, calls `Show()`, and then starts the event loop with `App.Run()`. |

## Next steps

- Read [How Topaz Works](language-reference/how-topaz-works.md) to understand the interpreter, JIT compilation, and CPU architectures.
- Set up [Topaz extensions](tools/extensions/index.md) for Visual Studio Code or IntelliJ IDEA.
- Use `topaz --tui` to open the [terminal IDE](tools/terminal-ide.md). Run the active file from the **Run** menu or with **Ctrl+R**.
- See the [command-line reference](tools/command-line.md) for options such as `-c`, `-i`, `-O`, and `--friendly-errors`.
- Browse the [Language Reference](language-reference/index.md) for syntax, types, runtime behavior, and functions.
- Browse the [Standard Library](standard-library/index.md) for APIs grouped by task.
- Continue with [GUI components](standard-library/core-library/graphical-user-interface/components.md) or inspect the [Crystal toolkit](standard-library/preinstalled-packages/crystal/index.md) for higher-level controls.