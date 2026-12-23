---
description: UnitTest is the unit testing package shipped with the interpreter.
icon: material/test-tube
tags:
    - Standard Library
    - Testing
---

# UnitTest

`UnitTest` is the unit testing package shipped with the interpreter. It offers attribute fixtures or plain functions, fluent assertions, spies, stubs, mocks, parameterized tests, filtering, and console, TAP, JSON, and JUnit reports.

## Quick start

Save this as `math-tests.tpz`:

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest, AddTestCases);
use UnitTest.Runner(RunTests);

function Adds();
    Expect(2 + 2).ToEqual(4);
end;

function IsPositive(AValue: auto);
    Expect(AValue).ToBeGreaterThan(0);
end;

AddSuite('Math');
AddTest('adds numbers', Adds);
AddTestCases('positive', IsPositive, [1, 5, 9]);
exit RunTests();
```

Run it, pointing `-p` at the folder that holds the packages:

```sh
topaz -p packages math-tests.tpz
```

`exit RunTests();` gives the script an exit code that a build server can use:

| Exit code | Meaning |
|---|---|
| `0` | Everything passed |
| `1` | A test failed, or none was selected |
| `2` | Wrong argument, or a report could not be written |

## Choose a style

| Style | Use it when | Read |
|---|---|---|
| Plain functions | You want the least ceremony | This page |
| `@TestFixture` components | Tests share state and set-up code | [Fixtures and attributes](fixtures.md) |

## Where to go next

| Page | Read it to |
|---|---|
| [Fixtures and attributes](fixtures.md) | Group tests in a component with shared set-up |
| [Matchers](matchers.md) | See every assertion |
| [Spies, stubs and mocks](spies.md) | Replace dependencies, functions and methods |
| [Running tests](running-tests.md) | Filter, shuffle and repeat |
| [Reports and options](reports.md) | Produce TAP, JSON and JUnit output for a build server |

## Function style reference

All functions below come from `UnitTest.Registry`. Pass plain functions, not methods.

| Function | Effect |
|---|---|
| `AddSuite(name)` | Starts a suite that the following tests belong to |
| `AddTest(name, fn)` | Adds a test |
| `AddTestCases(name, fn, values)` | Adds one test per value |
| `AddSkippedTest(name, fn, reason)` | Reports the test as skipped |
| `BeforeAll(fn)`, `AfterAll(fn)` | Run once around the suite |
| `BeforeEach(fn)`, `AfterEach(fn)` | Run around every test |
| `AddFixture(component)` | Adds an attribute fixture |
| `AddModule(name)` | Adds every fixture and test function of an imported module |
| `TestCount()`, `Clear()` | Count or remove the registered tests |

## Examples

### Test a pure function

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function Clamp(Value: Integer, Low: Integer, High: Integer): Integer;
  if Value < Low then exit Low;
  if Value > High then exit High;
  exit Value;
end;

function ClampsHigh(); Expect(Clamp(15, 0, 10)).ToEqual(10); end;
function ClampsLow(); Expect(Clamp(-3, 0, 10)).ToEqual(0); end;
function KeepsInside(); Expect(Clamp(5, 0, 10)).ToEqual(5); end;

AddSuite('Clamp');
AddTest('clamps high', ClampsHigh);
AddTest('clamps low', ClampsLow);
AddTest('keeps inside', KeepsInside);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
var Report := Run(Options);
PrintLine(Report.Passed, ' passed, ', Report.Failed, ' failed');
```

```text
3 passed, 0 failed
```

A test is a plain function with no parameters. If it returns normally, it passes. This example runs the suite with `Run` and reads the counters, where a real project would end with `exit RunTests();`.

### One test, many inputs

`AddTestCases` runs the same function once for every value and reports each run as its own test.

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTestCases);
use UnitTest.Runner(Run, RunOptions);

function IsEven(Value: auto);
  Expect(Value mod 2).ToEqual(0);
end;

AddSuite('Even numbers');
AddTestCases('even', IsEven, [2, 4, 6, 8]);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
var Report := Run(Options);
PrintLine(Report.Passed);
for var Item in Report.Results do
  PrintLine(Item.Name);
```

```text
4
even [2]
even [4]
even [6]
even [8]
```

### Set up before each test

`BeforeEach` runs before every test in the suite so tests cannot leak state into each other.

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest, BeforeEach);
use UnitTest.Runner(Run, RunOptions);

var Items: array of Integer := [];

function Reset();
  Items := [];
end;

function StartsEmpty();
  Expect(Items).ToBeEmpty();
end;

function AddsOne();
  Items.Add(5);
  Expect(Items).ToHaveLength(1);
  Expect(Items).ToContain(5);
end;

AddSuite('List');
BeforeEach(Reset);
AddTest('adds one', AddsOne);
AddTest('starts empty', StartsEmpty);   // runs after 'adds one' but still sees an empty list

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
PrintLine(Run(Options).Succeeded());
```

```text
true
```

Global variables keep their value between tests. Resetting them in a hook is the only reliable isolation.

### Skip a test with a reason

```topaz
use UnitTest.Registry(AddSuite, AddSkippedTest);
use UnitTest.Runner(Run, RunOptions);

function Later();
end;

AddSuite('Pending');
AddSkippedTest('later', Later, 'not written yet');

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
var Report := Run(Options);
PrintLine(Report.Skipped, ' skipped, succeeded: ', Report.Succeeded());
```

```text
1 skipped, succeeded: true
```

## Tests in modules

Keep tests next to the code and register a whole module at once. Import the module with `use` first.

```topaz
use MyApp.MathTests(VectorTests);
use UnitTest.Registry(AddModule);
use UnitTest.Runner(RunTests);

AddModule('MyApp.MathTests');
exit RunTests();
```

`AddModule` picks up every `@TestFixture` component and every function with `@Test` or `@TestCase`.

## Failed versus error

A test is **failed** when an expectation or `Fail` stopped it, and an **error** when any other exception did. `AssertTrue` from `Core.Diagnostics` raises a runtime exception, so it is reported as an error.

## Limitations

- Needs an interpreter built from the current sources. Older builds crash with an access violation when a fixture method returns nothing.
- Tests run one after another in the same interpreter. Global variables keep their values between tests, so reset them in a set-up hook.
- Asynchronous tests are not awaited. Call `Wait` inside a synchronous test. A fixture method marked `@Async` fails, but an `@Async` plain function cannot be detected and passes without being awaited.
- `@MaxDuration` is checked after the test finishes, so it does not stop a test that hangs.
- A fixture has one instance for all its tests.
- Reflection reports method and function names without their original case. Set `Name` for readable reports.
- Failure messages do not include source lines.
