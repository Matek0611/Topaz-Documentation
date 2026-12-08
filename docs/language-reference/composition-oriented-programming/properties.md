---
icon: material/tag-outline
tags:
    - COP
    - Language Reference
---

# Properties

Properties expose a typed value with custom `get` and `set` accessors:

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