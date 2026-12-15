---
icon: material/check-decagram
tags:
    - Standard Library
    - Testing
status: new
---

# Matchers

`Expect(value)` requires the matcher to hold; `ExpectNot(value)` requires it not to. Both come from `UnitTest.Expect`. Matchers can be chained.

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
| `ToBeCloseTo(x, tolerance)` | Floating point comparison; the default tolerance is `0.000001` |
| `ToContain(x)` | Substring, array item, or map key |
| `ToHaveLength(n)`, `ToBeEmpty()` | Length of text, array, or map |
| `ToStartWith(s)`, `ToEndWith(s)` | Text prefix or suffix |
| `ToMatch(regex)` | Text matches the regular expression |
| `ToRaise(part)` | The function under test raises; `part` of the message is optional |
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

## Failing or skipping by hand

`UnitTest.Failures` provides `Fail(message)` and `SkipTest(reason)`.
