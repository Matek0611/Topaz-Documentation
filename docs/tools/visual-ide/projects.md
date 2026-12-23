---
icon: material/folder-cog-outline
description: Create console, GUI and package projects in Topaz Visual IDE, set their options and build executables.
tags:
    - Tools
    - Packages
---

# Projects and builds

A project groups the files of one program with the settings used to run and build it. The settings are stored in a `.tpzproj` file. You can open several projects at once, together with files that belong to none.

## Create a project

Choose **Project** > **New project**, then the kind of project.

| Kind | Creates | Use it for |
|---|---|---|
| Console application | `main.tpz` | Programs that run in a terminal. |
| GUI application | `MainForm.tpzw` and `MainForm.tpz` | Programs with windows. |
| Package | `package.tpk` and a module | Code or controls shared between programs. |

Open an existing project with ++ctrl+shift+o++.

## Run

++ctrl+r++ runs the main file of the active project. ++ctrl+shift+r++ runs the file in the active tab. The text a program prints appears in the **Output** panel.

## Project options

**Project options** edits the `.tpzproj` file. The [project file reference](../standalone-executables.md#project-files) lists every key.

| Section | Settings |
|---|---|
| General | Name, kind and main file. |
| Build | Output, target system, optimization, and extra files and packages. |
| Run | Command-line arguments and working folder. |
| Application | Version, identifier, company, copyright and icon. |
| Windows, macOS, Linux | Settings for one system, such as version information, signing and menu entries. |

## Build an executable

++ctrl+b++ builds the active project into a [standalone executable](../standalone-executables.md). The result holds the interpreter, the program and the packages it uses. To build for another system, see [Build for another system](../standalone-executables.md#build-for-another-system).

## Packages

A `package.tpk` file opens in the package editor. Use it to add modules and components, compile the package, install it into the IDE and export it. See [Component packages](component-packages.md) for controls, and [Packages](../packages/index.md) for packages in general.
