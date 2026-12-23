---
description: Properties expose a typed value with custom get and set accessors.
icon: material/tag-outline
tags:
    - COP
    - Language Reference
---

# Properties

Properties expose a typed value with custom `get` and `set` accessors. Declare them on a component to define its own interface, or on a feature to share that interface and its accessor logic across components.

## Component properties

```topaz
type Counter = component
  private var InternalValue: Integer;

  property Value: Integer
    get Self.InternalValue
    set Self.InternalValue := value;

  property Doubled: Integer get begin
    Result := Self.InternalValue * 2;
  end;
end;

var C := Counter();
C.Value := 21;
PrintLine(C.Doubled);
```

Reads call `get`, and assignments call `set`. A getter can return an expression or assign `Result` in a block. A setter receives the right-hand value in `value`. Omit `set` for a read-only property or `get` for a write-only property.

## Feature properties

A feature uses the same property declaration syntax as a component. An accessor runs against the concrete instance, so `Self` refers to that instance. Declare any backing field the feature needs with `use`. The feature does not allocate that field. Each composing component supplies storage of the required type and can keep it private.

```topaz
type of
  ScaledSize = feature
    use StoredSize: Integer;

    property Size: Integer
      get Self.StoredSize
      set Self.StoredSize := value;

    property DoubleSize: Integer get Self.StoredSize * 2;
  end;

  Card = component(ScaledSize)
    private var StoredSize: Integer;
  end;

  Tile = component(ScaledSize)
    private var StoredSize: Integer;
  end;
end;

var First := Card();
var Second := Tile();
First.Size := 4;
Second.Size := 10;

PrintLine(First.DoubleSize);
PrintLine(Second.DoubleSize);
```

The output is `8` followed by `20`. Both components use the same getter and setter implementations, but each instance has its own backing field. Callers use `First.Size`, not `First.StoredSize`.

### Select a property when features share a name

Use `via FeatureName.PropertyName` in the component declaration to select the feature's property. The selection applies to the whole property, including both its accessors. It does not combine a getter from one feature with a setter from another. A property declared directly by the component takes precedence over a property of the same name supplied by a feature.

See [Features](features.md#resolve-a-shared-property-name) for a runnable example in which selecting a property changes both the value read and the value stored.

## Validate input at the write boundary

A property can keep assignment syntax while protecting internal state. The setter below clamps every write to the supported range. `EffectivePercent` is read-only because it reports derived state rather than accepting changes independently.

```topaz
type Volume = component
  private var Stored: Integer;

  property Percent: Integer get Self.Stored set begin
    if value < 0 then
      Self.Stored := 0
    else if value > 100 then
      Self.Stored := 100
    else
      Self.Stored := value;
  end;

  property EffectivePercent: Double get Self.Stored / 100;
end;

var Audio := Volume();
Audio.Percent := 120;
PrintLine(Audio.Percent);
PrintLine(Audio.EffectivePercent);
```

The property stores `100`, so the derived value is `1`. Use a method instead of a property setter when updating the state requires several arguments or represents an action rather than setting a value.

## Syntax

```bnf
<Accessor Block> ::= "begin" {<Statement>} "end"
<Property Getter> ::= "get" (<Accessor Block> | <Expression>)
<Property Setter> ::= "set" (<Accessor Block> | <Expression>)
<Property Declaration> ::= "property" <Identifier> [":" <Type Expression>] (<Property Getter> [<Property Setter>] | <Property Setter>) ";"
```