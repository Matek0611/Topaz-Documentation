---
description: Group tests that share setup and cleanup in a component.
icon: material/puzzle
tags:
    - Standard Library
    - Testing
---

# Fixtures and Attributes

A **fixture** is a component whose methods are tests. Register it with `AddFixture`.

## Example

```topaz
use UnitTest.Attributes(TestFixture, Test, TestCase, TestCases, SetUp);
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddFixture);
use UnitTest.Runner(RunTests);

@TestFixture(Name := 'Calculator')
type CalculatorTests = component
    private var Total: Integer;

    @SetUp
    public method Reset();
        Self.Total := 0;
    end;

    @Test(Name := 'adds numbers')
    public method Adds();
        Self.Total += 2;
        Expect(Self.Total).ToEqual(2);
    end;

    @TestCase(2)
    @TestCase(4)
    public method Even(AValue: auto);
        Expect(AValue mod 2).ToEqual(0);
    end;

    @TestCases('Rows')
    public method Sums(ARow: auto);
        Expect(ARow[0] + ARow[1]).ToEqual(ARow[2]);
    end;

    public method Rows(): array of auto;
        Result := [[1, 2, 3], [2, 2, 4]];
    end;
end;

AddFixture(CalculatorTests);
exit RunTests();
```

## Attributes

Import them from `UnitTest.Attributes`.

| Attribute | On | Effect |
|---|---|---|
| `@TestFixture(Name)` | component | Marks a fixture for `AddModule` and names it |
| `@Test(Name)` | method, function | A test |
| `@TestCase(Value, Name)` | method or function, repeatable | One run per value, passed as the only argument |
| `@TestCases(Source)` | method | One run per item of the array returned by the method `Source` |
| `@SetUp`, `@TearDown` | method, function | Around every test |
| `@SetUpAll`, `@TearDownAll` | method, function | Once around the fixture |
| `@Skip(Reason)` | method, function, component | Reported as skipped |
| `@Category(Name)` | method, function or component, repeatable | Selected with `--category` and `--exclude` |
| `@MaxDuration(Milliseconds)` | method, function | A slower test fails |

`@TestCase` takes constants such as numbers, text, and booleans. Use `@TestCases` for arrays and other values.
