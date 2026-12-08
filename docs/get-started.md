---
title: Get started
hide:
    - navigation
    - tags
---

# Get started

Run your first Topaz program from a terminal, then learn how to load a built-in module and a package that ships with the interpreter.

## 1. Get the interpreter

Open the [Download page](download.md) and choose a release for your operating system and processor architecture. Extract the release if it is an archive. Open a terminal in the directory containing the executable and check that it starts.

=== "Windows PowerShell"

    ```powershell
    .\topaz.exe --version
    ```

=== "macOS or Linux"

    ```sh
    ./topaz --version
    ```

The interpreter prints its version and exits. If you already have Topaz on your `PATH`, you can use `topaz` instead of the relative executable path in the commands below.

## 2. Write and run a program

Create a plain-text file named `hello.tpz` in the same directory. Add the following code:

```topaz
const Name := 'Topaz';
PrintLine('Hello, ', Name, '!');
```

`const` declares a named value that cannot change. `PrintLine` writes its arguments on one line and is available without an import. Topaz strings use single quotes, and statements in these examples end with a semicolon.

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
Hello, Topaz!
```

## 3. Use a built-in module

Create `greeting.tpz` next to your first program. Import `Trim` to remove leading and trailing spaces from a name:

```topaz
use Core.Text(Trim);

function Greeting(Name: String): String;
  Result := 'Hello, ' + Trim(Name) + '!';
end;

PrintLine(Greeting('  Ada  '));
```

Run the same command as before, replacing `hello.tpz` with `greeting.tpz`. The program prints `Hello, Ada!` without the extra spaces. `Greeting` takes a `String` argument and returns a `String` by assigning to `Result`. Browse the [Standard Library](standard-library/index.md) to find more built-in modules.

## 4. Load a preinstalled package

Unlike `Core` modules, preinstalled packages are loaded from source files. Create `events.tpz` to try the event helpers from `AppKit`:

```topaz
use AppKit.Events(SubscriberCount);

PrintLine(SubscriberCount('document.saved'));
```

Run the script the same way as `hello.tpz`. It prints `0` because no handlers have subscribed to that event. If the interpreter cannot locate the package, pass `-p` followed by the directory containing **all** package folders, not the `appkit` folder itself. For example, if `packages` is next to the executable:

=== "Windows PowerShell"

    ```powershell
    .\topaz.exe -p .\packages events.tpz
    ```

=== "macOS or Linux"

    ```sh
    ./topaz -p ./packages events.tpz
    ```

See [Preinstalled Packages](standard-library/preinstalled-packages/index.md) for Crystal desktop controls, application helpers, C bindings, and platform-specific APIs.

## If a command fails

| What you see | What to check |
|---|---|
| The terminal cannot find `topaz` | Use the relative executable path shown for your shell, or add the executable's directory to `PATH`. |
| The interpreter cannot open the script | Check the working directory and the full file extension. Some editors save plain-text files as `hello.tpz.txt`. |
| A source error points to a line and column | Start with the first reported error. Check the indicated line and the preceding line for an unmatched quote, missing punctuation, or a misspelled name. |
| An import cannot be resolved | Check the module and imported name. For a preinstalled package, also check the directory supplied to `-p`. |

## Next steps

- Set up [Topaz extensions](extensions/index.md) for Visual Studio Code or IntelliJ IDEA.
- Use `topaz --tui` to open the terminal IDE. Run the active file from the **Code** menu or with **Ctrl+R**.
- Read the [Language Reference](language-reference/introduction.md) for syntax, types, and functions.
- Explore [console input and output](standard-library/core-library/standard-input-and-output/stdin-and-stdout.md) to make your program respond to user input.