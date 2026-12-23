---
description: Download the Topaz interpreter for Windows, Linux or macOS, and read about its license and languages.
title: Download
hide:
  - toc
  - navigation
tags:
    - Releases
---

# Download Topaz

## Releases

Get the Topaz interpreter for your operating system and CPU architecture. The supported architectures are x64 and ARM64 (AArch64). See [CPU architecture and portability](language-reference/how-topaz-works.md#cpu-architecture-and-portability) for how the interpreter build affects native execution.

[Latest release :material-arrow-top-right:](https://github.com/Matek0611/Topaz-Interpreter/releases){ .md-button }

## Install

1. Download the archive for your system. It is a `.zip` file for Windows and a `.tar.gz` file for Linux and macOS.
2. Unpack it. Keep the folders together, because `topaz` looks for `packages` next to `bin`.
3. Add the `bin` folder to your `PATH`.
4. Check the installation:

    ```powershell
    topaz --version
    ```

The [Topaz folder](tools/index.md#the-topaz-folder) page describes what each folder of the archive holds. Continue with [Get started](get-started.md).

## Build from source

You need the current stable [Lazarus](https://www.lazarus-ide.org/). Clone the [repository](https://github.com/Matek0611/Topaz-Interpreter), then run these commands from its folder:

```powershell
lazbuild --add-package-link package/topazpkg.lpk
```

```powershell
lazbuild -B package/topazpkg.lpk
```

```powershell
lazbuild -B interpreter/tpzx/topazx.lpi
```

```powershell
lazbuild -B interpreter/tpzlsp/topazlsp.lpi
```

On macOS, add `--ws=cocoa` to each command. The programs are written to `release/bin`.

## License

Topaz is open source under the **Apache License 2.0**, except the logo and icons, which are [all rights reserved](https://github.com/Matek0611/Topaz-Interpreter/blob/main/ARTWORK.md). Copyright 2022-2026 Marcin Stefanowicz.

- If you distribute Topaz or a modified version, including the runtime inside your application, include a copy of the license and the contents of [NOTICE](https://github.com/Matek0611/Topaz-Interpreter/blob/main/NOTICE), and mark any files you changed.
- A "Made with Topaz" line in your application's About box is appreciated. It is a request, not a condition of the license.
- The name and logo are covered by the [trademark note](https://github.com/Matek0611/Topaz-Interpreter/blob/main/TRADEMARKS.md).
- Versions published before this change remain available under BSD-3-Clause.

[See full content :material-arrow-top-right:](https://github.com/Matek0611/Topaz-Interpreter/blob/main/LICENSE){ .md-button }

## Translations

The interpreter messages and texts are available in the following natural languages:

- <img src="https://flagcdn.com/w20/us.png" width="28" alt="EN" class="mini-flag"> English (US)

    ??? quote "Additional info"
        The base accent is American English by default. Currently, there are no plans to implement other versions.

- <img src="https://flagcdn.com/w20/pl.png" width="28" alt="PL" class="mini-flag"> Polski (Polska) <span class="text-muted"> / _Polish (Poland)_ </span>

    ??? quote "Dodatkowe informacje"
        - Język polski w interpreterze został zaimplementowany z góry, jako jeden z głównych języków (jest automatycznie wykrywany). [Zobacz źródło :material-arrow-top-right:](https://github.com/Matek0611/Topaz-Interpreter/blob/main/modules/topaz.errorcodes.pas){ :target="blank" }
        - Obecnie dokumentacja jest dostępna wyłącznie w języku angielskim, ale w przyszłości planowane jest jej przetłumaczenie.
        - W systemie macOS pakiety (`*.app`) domyślnie mają ustawiony jęz. angielski (może to ulec zmianie).
