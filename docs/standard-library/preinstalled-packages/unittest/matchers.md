---
description: Matchers that compare a value with what a test expects.
icon: material/check-decagram
tags:
    - Standard Library
    - Testing
---

# Matchers

`Expect(value)` requires the matcher to hold. `ExpectNot(value)` requires it not to. Both come from `UnitTest.Expect`. Matchers can be chained.

## Syntax

```topaz
Expect(actual).ToEqual(expected);
ExpectNot(actual).Because('reason').ToContain(item);
```

`.Because(text)` adds an explanation to the failure message. Put it before the matcher.

## Reference

| Matcher | Passes when |
|---|---|
| `ToEqual(x)` | Deep equality of numbers, text, arrays, maps, and components |
| `ToBeTrue()`, `ToBeFalse()`, `ToBeNil()` | The value is exactly that |
| `ToBeOfType(name)` | The runtime type name matches, ignoring case |
| `ToBeGreaterThan(x)`, `ToBeAtLeast(x)` | `>` and `>=` |
| `ToBeLessThan(x)`, `ToBeAtMost(x)` | `<` and `<=` |
| `ToBeBetween(low, high)` | Inside the bounds |
| `ToBeCloseTo(x, tolerance)` | Floating point comparison, with a default tolerance of `0.000001` |
| `ToContain(x)` | Substring, array item, or map key |
| `ToHaveLength(n)`, `ToBeEmpty()` | Length of text, array, or map |
| `ToStartWith(s)`, `ToEndWith(s)` | Text prefix or suffix |
| `ToMatch(regex)` | Text matches the regular expression |
| `ToRaise(part)` | The function under test raises, optionally with `part` in its message |
| `ToRaiseType(name)` | The raised exception has this type |

## Testing exceptions

Pass the function itself, without calling it:

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Failures(Fail);

function Explode();
    Fail('kaboom');
end;

Expect(Explode).ToRaise('kab').ToRaiseType('TestFailure');
```

## Examples

### Compare floating point numbers

Never compare floating point results with `ToEqual`. Use `ToBeCloseTo` with a tolerance.

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function OneThird();
  Expect(1.0 / 3.0).ToBeCloseTo(0.333333, 0.00001);
end;

AddSuite('Float');
AddTest('one third', OneThird);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
PrintLine(Run(Options).Succeeded());
```

```text
true
```

### Check that code raises

Pass the function itself, without calling it. `ToRaise` takes an optional part of the message, and `ToRaiseType` checks the exception type.

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Failures(Fail);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function Explode();
  Fail('kaboom');
end;

function Raises();
  Expect(Explode).ToRaise('kab');
end;

AddSuite('Errors');
AddTest('raises', Raises);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
PrintLine(Run(Options).Succeeded());
```

```text
true
```

### Assert the opposite

`ExpectNot` inverts any matcher. A failing run reports what was unexpectedly true.

```topaz
use UnitTest.Expect(ExpectNot);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function Different();
  ExpectNot(3).ToEqual(4);
end;

AddSuite('Not');
AddTest('different', Different);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
PrintLine(Run(Options).Succeeded());
```

```text
true
```

### Explain a failure

`Because` adds your reason to the message. Put it before the matcher.

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function Breaks();
  Expect(1).Because('the totals must match').ToEqual(2);
end;

AddSuite('Demo');
AddTest('breaks', Breaks);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
var Report := Run(Options);
PrintLine(Report.Results[0].Text);
```

The run prints the failure with its duration, which changes between runs, and then your line:

```text
Expected 1 to equal 2 because the totals must match
```

## Failing or skipping by hand

`UnitTest.Failures` provides `Fail(message)` and `SkipTest(reason)`.
