---
description: Topaz composes behavior through concrete components and reusable features instead of relying on class inheritance.
icon: material/puzzle-outline
tags:
    - Language Reference
    - Composition-Oriented Programming
---

# Composition-Oriented Programming

Topaz composes behavior through concrete components and reusable features instead of relying on class inheritance. Components own instance state. Features describe reusable methods and required fields.

| Task | Reference |
|---|---|
| Declare functions, methods, constructors, operators, and generators | [Functions](functions.md) |
| Define a concrete type and its members | [Components](components.md) |
| Share behavior and state requirements across types | [Features](features.md) |
| Expose validated or computed values | [Properties](properties.md) |
| Define callback values | [Events](events.md) |
| Attach and inspect declaration metadata | [Attributes](attributes.md) |

Use a property for field-like access with controlled reads or writes. Use a method for an operation. Use a feature when multiple components share the behavior and can satisfy its declared requirements.
