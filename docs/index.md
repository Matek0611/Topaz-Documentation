---
title: Home
description: Topaz is an interpreted programming language with readable syntax, components, native code and a built-in GUI library for Windows, Linux and macOS.
hide:
  - footer
  - navigation
  - toc
  - tags
template: home_page.html
---

<div class="home-hero" markdown>
<div class="home-hero__text" markdown>

# <span class="gradient-text">Topaz</span><br>Programming Language

An interpreted language for scripts, services and desktop applications. It has a readable syntax, components in place of classes, and a standard library that includes a GUI toolkit. The same source runs on Windows, Linux and macOS.

[Get started](get-started.md){ .md-button .md-button--primary }
[Language reference](language-reference/index.md){ .md-button }

</div>
<div class="home-hero__code" markdown>

```topaz title="orders.tpz"
type Order = component
  public var Item: String;
  public var Price: Double;

  constructor New(Item: String, Price: Double);
    Self.Item := Item;
    Self.Price := Price;
  end;
end;

var Orders := [Order.New('Notebook', 12.5),
  Order.New('Pencil', 1.75)];
var Total := 0.0;

for var Entry in Orders do
  Total += Entry.Price;

PrintLine("Total: ${Total}");
```

```text
Total: 14.25
```

</div>
</div>

## Why Topaz?

<div class="home-cards" markdown>

-   :material-laptop:{ .home-icon }

    **Cross-platform**

    Write scripts, terminal programs and desktop applications once. The same source runs on Windows, Linux and macOS.

-   :material-code-tags:{ .home-icon }

    **Readable syntax**

    Code reads close to plain English, with full words for blocks and few symbols to remember.

-   :material-shape-outline:{ .home-icon }

    **Components and features**

    Components hold state, features add shared behavior. You combine them instead of building class hierarchies.

-   :material-button-cursor:{ .home-icon }

    **Built-in GUI library**

    `Core.GUI` creates windows with native controls. There is nothing else to install.

-   :material-flash-outline:{ .home-icon }

    **Native and GPU code**

    Compile a function to machine code with one attribute, run it on the GPU, or call an external library.

-   :material-sync:{ .home-icon }

    **Asynchronous tasks**

    Mark a function as asynchronous and it runs on a built-in thread pool.

-   :material-shield-check-outline:{ .home-icon }

    **Managed memory**

    A garbage collector manages your objects. Only pointers to external memory need your attention.

-   :material-file-cog-outline:{ .home-icon }

    **Preprocessor**

    Choose code for each platform and compute values before the program is compiled.

</div>

## What the language looks like

=== "Components and features"

    A component holds state. A feature adds behavior that several components can share.

    ```topaz
    type of
      Priced = feature
        use Price: Double;

        public method WithTax(Rate: Double): Double;
          Result := Self.Price * (1 + Rate);
        end;
      end;

      Book = component(Priced)
        private var Price: Double;

        constructor New(Price: Double);
          Self.Price := Price;
        end;
      end;
    end;

    var Guide := Book.New(40);
    PrintLine(Guide.WithTax(0.25));
    ```

    ```text
    50
    ```

    [Composition-oriented programming](language-reference/composition-oriented-programming/index.md)

=== "Native code"

    Add `@Native` to compile a function to machine code. The rest of the program stays the same.

    ```topaz
    @Native
    function Average(Numbers: array of Double): Double;
      Result := 0;
      for var Number in Numbers do
        Result += Number;
      Result /= Numbers.Size();
    end;

    PrintLine(Average([4, 5.5, 2.5]));
    ```

    ```text
    4
    ```

    [Functions](language-reference/composition-oriented-programming/functions.md)

=== "Asynchronous tasks"

    A call to an `@Async` function returns a task at once and runs on a thread pool.

    ```topaz
    @Async
    function Square(Value: Integer): Integer;
      Result := Value * Value;
    end;

    var First := Square(12);
    var Second := Square(5);
    PrintLine(First.Wait() + Second.Wait());
    ```

    ```text
    169
    ```

    [Async functions](language-reference/concurrency/async-functions.md)

=== "External libraries"

    Call a function from a shared library by declaring it.

    ```topaz
    @External('user32')
    function MessageBoxW(Owner: LongNatural, (Text, Caption): CWideString,
      Kind: Natural): Integer;

    MessageBoxW(0, 'Hello!', 'Topaz', $40);
    ```

    [Extending and embedding](language-reference/extending-and-embedding.md)

## Desktop applications

`Core.GUI` creates windows with native controls, and needs no separate installation. This program shows one label and one button.

<div class="home-split" markdown>

```topaz
use Core.GUI(Window, Panel, TextLabel, Button,
  Application as App);

var Main := Window();
Main.Title := 'Test';
Main.Color := $E3D8F7FF;

var Content := Panel();
Content.Update(#['Display': 'flex',
  'FlexDirection': 'column', 'Padding': 16,
  'Gap': 8, 'Width': '100%', 'Height': '100%']);

var Hello := TextLabel();
Hello.Text := 'Hello from Topaz!';
var Greet := Button();
Greet.Text := 'Click me';

Content.AddChild(Hello);
Content.AddChild(Greet);
Main.AddElement(Content);

Main.Resize(360, 200);
Main.Center();
Main.Show();
App.Run();
```

![A window with a lavender background, a label that says Hello from Topaz, and a Click me button](assets/images/examples/home-gui.png){ .screenshot loading=lazy width=360 }

</div>

To design windows visually, use the [Visual IDE](tools/visual-ide/index.md). It is written in Topaz.

![Topaz Visual IDE with a window open in the designer and the properties of its button](assets/images/examples/tvide-windows.png){ .screenshot loading=lazy }

## Run a program

| Command | Result |
|---|---|
| `topaz hello.tpz` | Runs a file. |
| `topaz -c "PrintLine(6 * 7);"` | Runs code from the command line. |
| `topaz` | Starts an interactive session. |
| `topaz --tui` | Opens the [terminal IDE](tools/terminal-ide.md). |
| `topaz --build=hello.tpz` | Builds a [standalone executable](tools/standalone-executables.md). |

The [command-line reference](tools/command-line.md) lists every option.

## Explore the documentation

<div class="home-cards home-cards--links" markdown>

-   :material-rocket-launch-outline:{ .home-icon }

    **[Get started](get-started.md)**

    Install Topaz, write a console program and then a program with a window.

-   :material-book-open-variant:{ .home-icon }

    **[Language reference](language-reference/index.md)**

    Syntax, types, components, concurrency, native code and assembly.

-   :material-library-outline:{ .home-icon }

    **[Standard library](standard-library/index.md)**

    Text, files, networking, data formats, graphics and preinstalled packages.

-   :material-tools:{ .home-icon }

    **[Tools](tools/index.md)**

    The command line, two development environments, packages and editor extensions.

</div>

## Latest posts
