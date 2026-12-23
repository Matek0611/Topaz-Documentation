---
description: Components are concrete types. A component can compose features and declare fields, methods, properties, constructors, destructors, and operator overloads.
icon: material/tag-multiple-outline
tags:
    - COP
    - Language Reference
---

# Components

Components are concrete types. A component can compose features and declare fields, methods, properties, constructors, destructors, and operator overloads.

```topaz
type Counter = component
  public var Value: Integer;

  constructor New(Start: Integer);
    Self.Value := Start;
  end;

  method Increment();
    Self.Value += 1;
  end;
end;

var C := Counter.New(10);
C.Increment();
PrintLine(C.Value);
```

## Choose a construction form

| Form | Behavior |
|---|---|
| `Counter()` | Constructs an instance through the type itself. An unnamed `constructor(...)` defines custom initialization for this form. |
| `Counter.New(10)` | Calls the named constructor `New` and passes `10` as its argument. `New` is a name chosen by the declaration, not a required keyword. |

The counter example prints `11`. Creating another counter constructs a separate instance with its own `Value`.

An unnamed `constructor()` initializes instances created with the no-argument type form. It runs once for each constructed instance. `exit` inside a constructor ends that constructor immediately. It does not exit the caller or undo field assignments already made.

## Component member reference

| Member | Declare it to | How callers use it |
|---|---|---|
| Field | Keep state on an instance | Read a public field with dot syntax. Hide fields that enforce invariants behind properties or methods. |
| Method | Perform an operation on an instance | Call it as `Instance.Method(Arguments)`. The instance is available as `Self` in the body. |
| Property | Expose a value with controlled reads or writes | Use field-like syntax. The getter or setter runs when the property is accessed. |
| Constructor | Set up a new instance | Call the type or one of its named constructors. |
| Feature | Reuse behavior while supplying component-specific state | Compose the feature in the type declaration and provide the members it requires. |

## Separate internal state from the public interface

Access members with dot syntax. `Self` refers to the current instance. Use a `private` field when callers should not be able to modify the stored value directly. Expose a read-only property for inspection and a method for any change that needs validation. See [Properties](properties.md) for an example that validates writes.

Private instance and static fields are inaccessible from outside the component. An external read, write, or compound assignment raises a runtime exception. Component methods access their own fields through `Self`. A public property or method can expose only the operations intended for callers. A private static field can be accessed by a static method through `Self`, but not through an instance.

A component satisfies a [feature's requirements](features.md) by supplying the declared fields:

```topaz
type Named = feature
  use Name: String;
  property Label: String get Self.Name;
end;

type Service = component(Named)
  private var Name: String;

  constructor New();
    Self.Name := 'worker';
  end;
end;

var Worker := Service.New();
PrintLine(Worker.Label);
```

`Worker.Label` returns `worker`. The `Named` feature declares the property, and `Service` supplies and owns the `Name` field used by its getter. Callers do not need access to that field to read the label. See [Feature properties](properties.md#feature-properties) for a read-write example and the rules for choosing between properties with the same name.

## Syntax

```bnf
<Component Features> ::= "(" <Identifier> ["," <Identifier>]* ")"
<Component Member> ::= <Field Declaration> | <Property Declaration> | <Method Declaration> | <Constructor Declaration> | <Destructor Declaration> | <Operator Declaration> | <Feature Selection>
<Feature Selection> ::= "via" <Identifier> "." <Identifier> ";"
<Component Declaration> ::= "type" <Identifier> "=" "component" [<Component Features>] {<Component Member>} "end" ";"
```
