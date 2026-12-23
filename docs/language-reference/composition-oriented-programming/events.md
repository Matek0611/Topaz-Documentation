---
description: Declare event types and assign anonymous functions to them.
icon: material/lightning-bolt-outline
tags:
    - COP
    - Language Reference
---

# Events

An event is a callable value. Define a named event type with a `function` or `method` prototype and assign a matching anonymous event to it:

```topaz
type ChangedEvent = event function (Value: Integer): Integer;

var OnChanged: ChangedEvent := ^function(Value: Integer): Integer;
  exit Value + 1;
end;

PrintLine(OnChanged(41));
```

Calling the event returns `42`. Assigning it to `OnChanged` only stores the callable. The body does not run until the call.

## Write a single-expression body

A shorter body uses `=>` followed by a single expression. Assign `Result` explicitly if the event returns a value. A bare arithmetic expression does not set the return value.

```topaz
var Increment := ^function(Value: Integer): Integer => Result := Value + 1;
PrintLine(Increment(41));
```

Use a named alias for a typed event variable. Subscription or dispatch conventions, where provided, belong to the API exposing the event.

An event prototype may carry `@Async`. Calling a value with that prototype returns a task. The callback body runs asynchronously. It cannot declare `ref` parameters. See [Asynchronous Functions](../concurrency/async-functions.md) for waiting on results, handling failures, and synchronization.

## Capture context in a callback

An anonymous event can refer to a parameter of its enclosing function. Here each call to `MakeFormatter` creates a callback with its own prefix. Calling the two callbacks with the same input prints `Info: Saved` and `Error: Saved`.

```topaz
type Formatter = event function(Text: String): String;

function MakeFormatter(Prefix: String): Formatter;
  Result := ^function(Text: String): String;
    exit Prefix + Text;
  end;
end;

var Info := MakeFormatter('Info: ');
var Failure := MakeFormatter('Error: ');
PrintLine(Info('Saved'));
PrintLine(Failure('Saved'));
```

## Syntax

```bnf
<Event Attributes> ::= "@Async" | "@VarArgs" | "@MapArgs"
<Event Kind> ::= "function" | "method"
<Event Prototype> ::= {<Event Attributes>} <Event Kind> <Function Parameters> [":" <Type Expression>]
<Event Declaration> ::= "type" <Identifier> "=" "event" <Event Prototype> ";"
<Event Expression> ::= "^" <Event Prototype> (";" <Function Body> "end" | "=>" <Expression>)
```

