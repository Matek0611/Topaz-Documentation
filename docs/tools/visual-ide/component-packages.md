---
icon: material/puzzle-outline
description: Write a control for the Topaz Visual IDE designer and install it as a package.
tags:
    - Tools
    - GUI
    - Packages
---

# Component packages

A component package adds controls to the [window designer](window-designer.md). Installed controls appear in the ribbon and can be edited in the **Properties** panel like the built-in ones.

!!! warning
    Installing a package runs its code inside the IDE. Install only packages you trust.

## Install a package

1. Choose **Run** > **Components** > **Install package**.
2. Choose the `package.tpk` file of the package.

To remove a package, choose **Remove** in the same menu.

The `examples/Badge` folder of the IDE contains a small package to start from.

## Requirements

The designer lists a component when it meets these conditions:

- It includes the `Designable` feature from `Crystal.Design`.
- Its constructor has no parameters.
- It has a public `Root` panel.

## Expose properties

Mark a property with `@Inspectable` to show it in the **Properties** panel:

```topaz
@Inspectable(Category := 'Appearance', DisplayName := #['default': 'en', 'en': 'Fill color'], Editor := 'color')
property FillColor: Color get Self.FFillColor set begin Self.FFillColor := value; Self.Invalidate(); end;
```

`DisplayName` maps language codes to names, so a property can be translated. `Editor` selects a special editor, such as the color picker.

## Add a palette icon

Use either of these methods:

- Add a function named after the component, such as `BadgeIcon()`, that returns SVG source.
- Add the file `icons/Badge.svg` to the package.

## See also

- [Crystal design features](../../standard-library/preinstalled-packages/crystal/design.md)
- [Create a package](../packages/index.md)
