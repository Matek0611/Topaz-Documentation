---
description: Features define reusable behavior and the fields that behavior needs.
icon: material/tag-text-outline
tags:
    - COP
    - Language Reference
---

# Features

Features define reusable behavior and the fields that behavior needs. A `use` declaration inside a feature specifies a required field without allocating storage. The component supplies that field and can keep it private.

```topaz
type Greeter = feature
  use Prefix: String;

  method Greet(Name: String): String;
    Result := Self.Prefix + Name;
  end;
end;

type ConsoleGreeter = component(Greeter)
  private var Prefix: String;

  constructor New();
    Self.Prefix := 'Hello, ';
  end;
end;

var Greeting := ConsoleGreeter.New();
PrintLine(Greeting.Greet('Jan'));
```

`ConsoleGreeter` supplies the `Prefix` required by `Greeter`. A different component can use the same feature and supply a different prefix without changing the method.

## Define a reusable property

Features can declare read-only, write-only, and read-write [properties](properties.md#feature-properties). As with methods, the accessors run on the component instance. Use a feature property when several components share the same meaning and validation rules for a value. A `use` field declares a dependency of that behavior, not a public property or an allocation.

## Resolve a shared member name

If two features offer the same member, use a `via` declaration to choose which one the component exposes. Inside a component method, use `via` with a call to access a specific implementation.

```topaz
type Compact = feature
  method Describe(): String;
    exit 'compact';
  end;
end;

type Detailed = feature
  method Describe(): String;
    exit 'detailed';
  end;
end;

type Summary = component(Compact, Detailed)
  via Compact.Describe;

  method DescribeBoth(): String;
    exit via Compact.Describe() + ' / ' + via Detailed.Describe();
  end;
end;

var Report := Summary();
PrintLine(Report.Describe());
PrintLine(Report.DescribeBoth());
```

The public `Describe` call prints `compact`. The explicit calls in `DescribeBoth` print `compact / detailed`.

## Resolve a shared property name

```topaz
type of
  RawSize = feature
    use Stored: Integer;
    property Size: Integer get Self.Stored set Self.Stored := value;
    property Raw: Integer get Self.Stored;
  end;

  PaddedSize = feature
    use Stored: Integer;
    property Size: Integer get Self.Stored + 1 set Self.Stored := value - 1;
  end;

  Tile = component(RawSize, PaddedSize)
    private var Stored: Integer;
    via PaddedSize.Size;
  end;
end;

var Item := Tile();
Item.Size := 10;
PrintLine(Item.Size);
PrintLine(Item.Raw);
```

The output is `10` followed by `9`. `via PaddedSize.Size` selects the padded setter and getter as a pair. The read-only `Raw` property still comes from `RawSize` and reads the same backing field.

## Syntax

```bnf
<Required Field> ::= "use" <Identifier> ":" <Type Expression> ";"
<Feature Declaration> ::= "type" <Identifier> "=" "feature" {<Required Field> | <Method Declaration> | <Property Declaration> | <Generator Declaration>} "end" ";"
```
