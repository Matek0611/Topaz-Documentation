---
icon: material/account-eye
tags:
    - Standard Library
    - Testing
status: new
---

# Spies

A **spy** records the calls made to it and returns prepared answers. Use it to replace a dependency in a test.

`Spy` comes from `UnitTest.Doubles`. It takes one argument per call; forward a callback to it from a plain function.

## Example

```topaz
use UnitTest.Doubles(Spy);

var Saved := Spy.New();

function Save(AValue: auto): auto;
    Result := Saved.Call(AValue);
end;

Saved.ReturnsInOrder([True, False]);
Save('first');
Saved.VerifyCalled(1);
Saved.VerifyCalledWith('first');
PrintLine(Saved.CallCount);
```

```text
1
```

## Members

| Member | Effect |
|---|---|
| `Spy.New()` | Creates a spy |
| `Call(value)` | Records `value` and returns the prepared answer, or `nil` |
| `Returns(value)` | Every following call returns `value` |
| `ReturnsInOrder(values)` | Returns the items in order; the last one repeats |
| `CallCount` | Number of recorded calls |
| `Calls` | The recorded arguments |
| `CalledWith(value)` | `True` when some call had an equal argument |
| `VerifyCalled(times)` | Fails the test unless called exactly that often |
| `VerifyCalledWith(value)` | Fails the test unless some call had that argument |
| `Reset()` | Forgets calls and prepared answers |
