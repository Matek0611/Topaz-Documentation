---
description: Replace real code during a test and check how it was called.
icon: material/account-eye
tags:
    - Standard Library
    - Testing
---

# Spies, stubs and mocks

A **test double** stands in for real code during a test. It records how it was called and answers from rules you prepare. Everything is in `UnitTest.Doubles`.

| Double | Use it to |
|---|---|
| [`Spy`](#spies) | Stand in for a callback or a dependency that you pass in. |
| [`Watch`, `Stub`, `Replace`](#replace-a-function) | Observe or swap a function written in Topaz. |
| [`WatchMethod`, `StubMethod`, `ReplaceMethod`](#replace-a-method) | Observe or swap a method of a component. |
| [`MockOf`](#mock-objects) | Get an instance of a component whose methods are all spies. |

Arguments always travel as an array, so a call can have any number of them. Native functions cannot be replaced, only functions and methods written in Topaz.

## Spies

`Spy.New(Name)` creates a spy. The name is optional and appears in failure messages and in [call order](#check-the-call-order) checks. `Call(Arguments)` records a call and returns the prepared answer, or `nil` when no rule applies.

```topaz
use UnitTest.Doubles(Spy, AnyValue);

var Saved := Spy.New('saved');
Saved.ReturnsInOrder([True, False]);
Saved.WhenCalledWith([1, AnyValue()]).Returns(100);

PrintLine(Saved.Call(['first', 'second']));
PrintLine(Saved.Call([1, 'x']));
PrintLine(Saved.Call(['third']));
Saved.VerifyCalledWith(['first', AnyValue()]);
Saved.VerifyNeverCalledWith([9, 9]);
PrintLine(Saved.CallCount);
```

```text
true
100
false
3
```

The default answers come in order and the last one repeats. The call with `1` as its first argument matches the rule made by `WhenCalledWith`, so it does not use up a default answer.

### Answers

| Member | Effect |
|---|---|
| `Returns(Value)` | Every call returns `Value`. |
| `ReturnsInOrder(Values)` | The calls return the values in order, then repeat the last one. |
| `Raises(Message)` | Every call raises a `StubException` with that message. |
| `Invokes(Function)` | Every call runs the function with the call arguments and returns its result. |
| `WhenCalledWith(Pattern)` | Starts a rule for the calls that match. It has the same four members. The newest matching rule wins. |

### Match arguments

A pattern compares plain values deeply. Use a matcher where the exact value does not matter.

| Matcher | Accepts |
|---|---|
| `AnyValue()` | Any value. |
| `OfType(Name)` | A value of that runtime type, ignoring case. `'string'` covers every text type and `'number'` covers every number type. |
| `Matching(Predicate)` | A value for which `Predicate(value)` returns `true`. |

```topaz
use UnitTest.Doubles(Spy, AnyValue, OfType, Matching);

var Log := Spy.New();
Log.Call(['first', 1]);
Log.Call([2, 'second']);
Log.Call([3, 'third']);

PrintLine(Log.CountWith([OfType('string'), AnyValue()]));
PrintLine(Log.CountWith([Matching(^function(V: auto): Boolean; Result := Integer(V) > 2; end), AnyValue()]));
```

```text
1
1
```

### Inspect and verify

| Member | Effect |
|---|---|
| `CallCount`, `Calls` | Number of calls and the recorded argument arrays. |
| `CalledWith(Pattern)`, `CountWith(Pattern)` | Whether and how often a call matched. |
| `VerifyCalled(Times)` | Fails the test unless called exactly that often. |
| `VerifyNotCalled()` | Fails the test when there was any call. |
| `VerifyCalledAtLeast(Times)` | Fails the test when called fewer times. |
| `VerifyCalledWith(Pattern)` | Fails the test unless a call matched. |
| `VerifyNeverCalledWith(Pattern)` | Fails the test when a call matched. |
| `VerifyCalledBefore(Other)` | Fails the test unless the first call came before the first call of the other spy. |
| `Reset()` | Forgets calls, rules and forwarding. |

A failed check names the spy and shows the real calls:

```topaz
use UnitTest.Doubles(Spy);

var Saved := Spy.New('saved');
Saved.Call([1]);
try
  Saved.VerifyCalled(5);
except
  PrintLine(exception.&Message);
end;
```

```text
Expected "saved" to be called 5 time(s) but it was called 1 time(s)
```

## Replace a function

`Watch`, `Stub` and `Replace` swap a function written in Topaz while a test runs. Each returns the spy that records the calls. The optional last argument names the spy for call order checks.

| Function | Effect |
|---|---|
| `Watch(Function)` | Runs the real code and records the calls. |
| `Stub(Function)` | Answers from rules and returns `nil` otherwise. |
| `Replace(Function, Body)` | Runs `Body` with the same arguments. |

```topaz
use UnitTest.Doubles(Watch, Stub, Replace, RestoreAll);

function Twice(X: Integer): Integer;
  Result := X * 2;
end;

function UsesTwice(X: Integer): Integer;
  Result := Twice(X) + 1;
end;

function PlusOne(X: Integer): Integer;
  Result := X + 1;
end;

var Probe := Watch(Twice, 'twice');
PrintLine(UsesTwice(5));
Probe.VerifyCalledWith([5]);

Stub(Twice).Returns(1000);
PrintLine(UsesTwice(5));

Replace(Twice, PlusOne);
PrintLine(UsesTwice(5));

RestoreAll();
PrintLine(UsesTwice(5));
```

```text
11
1001
7
11
```

`RestoreAll()` puts every replaced function and method back and forgets mocks and the call log. The runner calls it after every test, so a replacement never leaks into the next test. Call it yourself when you use doubles outside the runner.

## Replace a method

`WatchMethod`, `StubMethod` and `ReplaceMethod` work the same way on a method. The target is an instance, which affects only that instance, or a component type, which affects every instance.

```topaz
use UnitTest.Doubles(WatchMethod, StubMethod, RestoreAll);

type Gauge = component
  public var Base: Integer;

  public method Add(A: Integer, B: Integer): Integer;
    Result := A + B + Self.Base;
  end;
end;

var Counter := Gauge();
Counter.Base := 10;

var Watched := WatchMethod(Counter, 'Add');
PrintLine(Counter.Add(1, 2));
PrintLine(Gauge().Add(1, 2));
PrintLine(Watched.CallCount);

StubMethod(Gauge, 'Add').Returns(-1);
PrintLine(Counter.Add(1, 2));
RestoreAll();
```

```text
13
3
1
-1
```

The watched instance records one call. A new `Gauge` is not affected by the instance watch, and the type-wide stub covers every instance.

## Mock objects

`MockOf(Type)` creates an instance of a component without running its constructor. Every public method goes to a spy. Methods answer `nil` until you stub them. Read the instance from `Instance`, and reach a method's spy with `Member(Name)`.

```topaz
use UnitTest.Doubles(MockOf);

type Gauge = component
  public var Base: Integer;

  public method Add(A: Integer, B: Integer): Integer;
    Result := A + B + Self.Base;
  end;

  public method Close();
    Self.Base := 0;
  end;
end;

var Fake := MockOf(Gauge);
var Dummy: Gauge := Fake.Instance;
Fake.Member('Add').Returns(42);
Fake.Member('Add').WhenCalledWith([1, 1]).Returns(2);

PrintLine(Dummy.Add(5, 5), ' ', Dummy.Add(1, 1));
Dummy.Close();
Fake.Member('Add').VerifyCalled(2);
Fake.Member('Close').VerifyCalled(1);
```

```text
42 2
```

`Member` fails the test when the type has no public method of that name. `CallsOriginal(Name)` makes one method run its real code instead of a stub.

## Check the call order

Named spies, mock methods (labelled `Type.Method`) and watched functions share one call log. `VerifyCallOrder(Labels)` passes when the labels appear in that order. Other calls may lie between them.

```topaz
use UnitTest.Doubles(MockOf, VerifyCallOrder);

type Gauge = component
  public method Add(A: Integer, B: Integer): Integer;
    Result := A + B;
  end;

  public method Close();
  end;
end;

var Fake := MockOf(Gauge);
var Dummy: Gauge := Fake.Instance;
Dummy.Add(1, 2);
Dummy.Close();

VerifyCallOrder(['Gauge.Add', 'Gauge.Close']);
try
  VerifyCallOrder(['Gauge.Close', 'Gauge.Add']);
except
  PrintLine(exception.&Message);
end;
```

```text
Expected the calls ["Gauge.Close", "Gauge.Add"] in this order but the calls were [GAUGE.ADD, GAUGE.CLOSE]
```

To compare two spies directly, use `First.VerifyCalledBefore(Second)`.

## Example: replace a dependency in a test

```topaz
use UnitTest.Doubles(Spy);
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

var Mailer := Spy.New('mailer');

function Notify(Address: String);
  Mailer.Call([Address]);
end;

function SendsOneMail();
  Notify('ann@example.test');
  Mailer.VerifyCalled(1);
  Mailer.VerifyCalledWith(['ann@example.test']);
end;

AddSuite('Notifications');
AddTest('sends one mail', SendsOneMail);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
PrintLine(Run(Options).Succeeded());
```

```text
true
```

## See also

- [Matchers](matchers.md) for assertions on values.
- [Running tests](running-tests.md), where the runner restores every replaced function and method after each test.
