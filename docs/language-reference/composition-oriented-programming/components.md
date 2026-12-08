---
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

## Separate internal state from the public interface

Access members with dot syntax. `Self` refers to the current instance. Use a `private` field when callers should not be able to modify the stored value directly. Expose a read-only property for inspection and a method for any change that needs validation. See [Properties](properties.md) for an example that validates writes.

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

`Worker.Label` returns `worker`. The `Named` feature defines how to obtain the label, but `Service` supplies and owns the `Name` field. Callers do not need access to that field to read the label.

## Syntax

```bnf
<Component Features> ::= "(" <Identifier> ["," <Identifier>]* ")"
<Component Member> ::= <Field Declaration> | <Property Declaration> | <Method Declaration> | <Constructor Declaration> | <Destructor Declaration> | <Operator Declaration> | <Feature Selection>
<Feature Selection> ::= "via" <Identifier> "." <Identifier> ";"
<Component Declaration> ::= "type" <Identifier> "=" "component" [<Component Features>] {<Component Member>} "end" ";"
```
