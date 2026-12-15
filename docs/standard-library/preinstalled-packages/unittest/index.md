---
icon: material/test-tube
tags:
    - Standard Library
    - Testing
status: new
---

# UnitTest

`UnitTest` is the unit testing package shipped with the interpreter. It offers attribute fixtures or plain functions, fluent assertions, spies, parameterized tests, filtering, and console, TAP, JSON, and JUnit reports.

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
topaz -p release/packages/ math-tests.tpz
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

## Function style reference

All functions below come from `UnitTest.Registry`. Pass plain functions, not methods.

| Function | Effect |
|---|---|
| `AddSuite(name)` | Starts a suite; later tests belong to it |
| `AddTest(name, fn)` | Adds a test |
| `AddTestCases(name, fn, values)` | Adds one test per value |
| `AddSkippedTest(name, fn, reason)` | Reports the test as skipped |
| `BeforeAll(fn)`, `AfterAll(fn)` | Run once around the suite |
| `BeforeEach(fn)`, `AfterEach(fn)` | Run around every test |
| `AddFixture(component)` | Adds an attribute fixture |
| `AddModule(name)` | Adds every fixture and test function of an imported module |
| `TestCount()`, `Clear()` | Count or remove the registered tests |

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
