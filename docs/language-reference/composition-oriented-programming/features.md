---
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
PrintLine(Greeting.Greet('Topaz'));
```

`ConsoleGreeter` supplies the `Prefix` required by `Greeter`. A different component can use the same feature and supply a different prefix without changing the method.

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

## Syntax

```bnf
<Required Field> ::= "use" <Identifier> ":" <Type Expression> ";"
<Feature Declaration> ::= "type" <Identifier> "=" "feature" {<Required Field> | <Method Declaration> | <Property Declaration> | <Generator Declaration>} "end" ";"
```
