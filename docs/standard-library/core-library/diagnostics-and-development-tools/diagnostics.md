---
description: Check assumptions, inspect values and measure how long code takes.
tags:
    - Standard Library
    - Core Library
---

# Assertions, Logs, and Reflection

Use `Core.Diagnostics.Assert`, `AssertTrue`, or `AssertFalse` to check an invariant. On failure, the assertion raises a catchable Topaz exception with the supplied message. For expected conditions such as a missing optional preference, use ordinary control flow.

## Assertion functions

| Function | Condition required for success |
|---|---|
| `Assert(Condition[, Message])` | `Condition` is true. |
| `AssertTrue(Condition[, Message])` | `Condition` is true. |
| `AssertFalse(Condition[, Message])` | `Condition` is false. |

An assertion does not return a status for the caller to check. The call completes normally on success or raises on failure. See [Exceptions and Cleanup](../../../language-reference/lexical-structure/exceptions.md) for typed handlers.

## Capture application logs

`Core.Logging.Logger` routes records to sinks. Configure `MinimumLevel` to suppress quieter records and add a sink before logging. Use `WithField` to attach context to a child logger, `LogFields` to add fields on one record, or `Redact` to configure redaction by field name. Avoid placing private values in free-form messages.

| Logger member | Role |
|---|---|
| `AddSink(Sink)` | Adds a destination for formatted log lines. |
| `MinimumLevel` | Sets the severity threshold. From lowest to highest, use `Trace`, `Debug`, `Info`, `Warn`, `Error`, or `Fatal`. |
| `Trace(Message)`, `Debug(Message)`, `Info(Message)`, `Warn(Message)`, `Error(Message)`, `Fatal(Message)` | Log at a fixed severity. Use `Log(Level, Message)` when the level is selected at runtime. |
| `LogFields(Level, Message, Fields)`, `InfoFields(Message, Fields)` | Attach structured fields to one record. |
| `WithField(Key, Value)` | Creates a child logger with an additional context field. The parent stays unchanged. |
| `Redact(Key)` | Omits the named field from formatted records. It does not redact the message. |
| `CaptureSystemMessages()` | Sends warnings that system libraries write to standard error to this logger, with a `[system]` prefix. Applies to macOS and Linux. |
| `SetFormatter(Formatter)`, `SetClock(Clock)` | Select how records are rendered and how their timestamps are obtained. |

| Supporting component | Behavior |
|---|---|
| `ConsoleSink.New()` | Writes formatted lines to the console. |
| `FileSink.New(Path)` | Appends formatted lines to a file as UTF-8. |
| `MemorySink.New()` | Stores formatted lines in memory. Read `Count` or `Line(Index)` with a zero-based index. An invalid index raises. `Clear()` empties the sink. |
| `TextFormatter.New()`, `JsonFormatter.New()` | Select human-readable text or structured JSON output. |
| `SystemClock.New()`, `FixedClock.New(Milliseconds)` | Use the current clock or a fixed millisecond value. Use the fixed clock for repeatable tests. |

```topaz
use Core.Logging(Logger, MemorySink);
use Core.Diagnostics(AssertTrue);

var Capture := MemorySink();
var Log := Logger();
Log.AddSink(Capture);
Log.MinimumLevel := 'Warn';
Log.Info('Not recorded');
Log.Warn('Retry required');

AssertTrue(Capture.Count = 1, 'Only warnings and above should be logged.');
PrintLine(Capture.Count);
```

The output is `1`. A memory sink is useful in tests because it lets you inspect records without writing a file. A JSON formatter is available when another tool needs to consume structured output.

### Verify structured fields without writing a log file

```topaz
use Core.Logging(Logger, MemorySink, JsonFormatter, FixedClock);
use Core.Json(Document);

var Capture := MemorySink();
var Log := Logger();
Log.AddSink(Capture);
Log.SetFormatter(JsonFormatter());
Log.SetClock(FixedClock.New(1234));

var Child := Log.WithField('service', 'worker');
Child.Redact('internal');
Child.LogFields('Warn', 'Retry scheduled', #['attempt': 3, 'internal': 'example']);

var Entry := Document.Parse(Capture.Line(0));
PrintLine(Entry.Root['timestamp'].AsInteger());
PrintLine(Entry.Root['fields']['attempt'].AsInteger());
PrintLine(Entry.Root['fields'].Contains('internal'));
```

The output is `1234`, `3`, and `false`. `WithField` adds context without modifying the parent. `Redact` removes matching structured fields from the formatted record. It does not search arbitrary message strings. `Capture.Clear()` removes records retained by the memory sink.

## Inspect declarations and values

`Core.Reflection` provides `TypeName` and `SameType` for types, `EnumNames` and `EnumParse` for enums, and `GetAttributes`, `AttributeCount`, and `AttributeValue` for custom metadata. Component APIs include `GetPropertyNames`, `GetPropertyType`, `GetPropertyValue`, `SetPropertyValue`, and `GetEventNames`. A property accessed through reflection still runs its getter or setter. Use direct member access when the property name is known in source.

| Task | Additional reflection members |
|---|---|
| Inspect the value's type | `IsEnum(Value)` tests for an enum. `TypeDisplayName(Value)` obtains a descriptive type label. |
| Inspect component metadata | `GetPropertyAttributes` returns metadata for a named property. `HasHandler` checks whether a named event has a handler. |
| Read a public field | `GetFieldValue(Value, Name)` raises if the component has no public field with that name. |
| Work with methods | `GetMethodNames(Value)`, `GetMethodAttributes(Value, Name)` and `CallMethod(Value, Name, Argument)`. `CallMethod` works with methods that take one argument. |
| Connect an event | `SetEventHandler(Value, Event, Handler)` replaces the handlers of an event. Pass `nil` to remove them. A handler with an unsuitable signature raises. |
| Create a component | `CreateInstance(Type)` calls the constructor without arguments. |
| Find a module member | `GetFunction(Module, Name)` and `GetModuleType(Module, Name)` return the function or type itself. |
| Read declaration hints | `HasHint(Function, Name)` and `HintMessage(Function, Name)` read attributes such as `@Deprecated`. `HintMessage` raises if the hint is absent. |
| Read compiled code | `GetFunctionCode(Function)` returns the bytecode listing of a function, or the generated code of a native function or kernel. |
| Inspect a loaded module | `GetModuleMembers(Module)` returns strings in the form `kind\|name\|detail`. Overloaded functions can produce multiple entries, with a signature in the detail field. |
| List names by category | `GetModuleFunctions`, `GetModuleVariables`, `GetModuleConstants`, and `GetModuleTypes` take a module name and return names rather than detailed records. |

```topaz
use Core.Reflection(GetModuleMembers);

PrintLine(GetModuleMembers('Core.Encoding').Size() > 0);
PrintLine(GetModuleMembers('Core.Collections').Size());
```

The output is `true` followed by `0`. The first module exports functions, while [Core.Collections](../index.md#corecollections) is registered without public members.

### Example: call a method by name

```topaz
use Core.Reflection(CreateInstance, GetFieldValue, CallMethod, HintMessage);

type Greeter = component
  public var Greeting: String;

  constructor();
    Self.Greeting := 'Hello';
  end;

  public method Greet(Name: String): String;
    Result := Self.Greeting + ', ' + Name;
  end;
end;

@Deprecated('Use Greeter')
function OldGreet();
end;

var Instance := CreateInstance(Greeter);
PrintLine(GetFieldValue(Instance, 'Greeting'));
PrintLine(CallMethod(Instance, 'Greet', 'Ada'));
PrintLine(HintMessage(OldGreet, 'deprecated'));
```

```text
Hello
Hello, Ada
Use Greeter
```

## Intercept a function or method

`Core.Reflection` can replace a function or a public method while the program runs. The [UnitTest](../../preinstalled-packages/unittest/spies.md) package builds its stubs and mocks on this. Use it for tracing and testing, not for ordinary control flow.

| Function | Effect |
|---|---|
| `SetFunctionHook(Function, Hook)` | Every call of the function runs `Hook(Arguments)` instead. |
| `ClearFunctionHook(Function)` | Puts the original function back. |
| `SetMethodHook(Target, Name, Hook)` | Every call of the method runs `Hook(Instance, Arguments)`. `Target` is a component type or an instance. |
| `ClearMethodHook(Target, Name)` | Puts the original method back. |
| `CallOriginalFunction(Function, Arguments)` | Runs the real function from inside a hook. |
| `CallOriginalMethod(Instance, Name, Arguments)` | Runs the real method from inside a hook. |
| `SameInstance(A, B)` | `true` when both values are the same object. `=` compares contents. |

A hook receives the arguments as one array. Only functions and methods written in Topaz can be hooked.

```topaz
use Core.Reflection(SetFunctionHook, ClearFunctionHook, CallOriginalFunction);

function Twice(X: Integer): Integer;
  Result := X * 2;
end;

function Logged(Arguments: array of auto): auto;
  PrintLine('called with ', Arguments[0]);
  Result := CallOriginalFunction(Twice, Arguments) + 1;
end;

SetFunctionHook(Twice, Logged);
PrintLine(Twice(5));
ClearFunctionHook(Twice);
PrintLine(Twice(5));
```

```text
called with 5
11
10
```

A method hook works the same way. The hook gets the instance first:

```topaz
use Core.Reflection(SetMethodHook, ClearMethodHook, CallOriginalMethod);

type Gauge = component
  public var Base: Integer;

  public method Add(A: Integer, B: Integer): Integer;
    Result := A + B + Self.Base;
  end;
end;

function Scaled(Target: auto, Arguments: array of auto): auto;
  Result := CallOriginalMethod(Target, 'Add', Arguments) * 100;
end;

var Meter := Gauge();
Meter.Base := 10;
SetMethodHook(Gauge, 'Add', Scaled);
PrintLine(Meter.Add(1, 2));
ClearMethodHook(Gauge, 'Add');
PrintLine(Meter.Add(1, 2));
```

```text
1300
13
```

Always clear a hook when you are done. A hook stays active for the whole run.

