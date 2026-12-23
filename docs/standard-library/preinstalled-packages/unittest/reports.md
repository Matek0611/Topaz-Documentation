---
description: Write test results to the console or to TAP, JSON and JUnit XML.
icon: material/file-chart
tags:
    - Standard Library
    - Testing
---

# Reports and Options

A run can print to the console, write TAP or JSON to standard output, and save JSON or JUnit XML files. This page shows each format and the options that control a run, whether you pass them on the command line or set them in code.

The examples use this suite, which has one passing test, one failing test and one skipped test:

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest, AddSkippedTest);
use UnitTest.Runner(RunTests);

function Adds();
  Expect(2 + 2).ToEqual(4);
end;

function Breaks();
  Expect(1).Because('demo').ToEqual(2);
end;

function Later();
end;

AddSuite('Math');
AddTest('adds', Adds);
AddTest('breaks', Breaks);
AddSkippedTest('later', Later, 'not written yet');
exit RunTests();
```

## Console report

The default. Times vary from run to run.

```text
Math
  PASS adds (0 ms)
  FAIL breaks (0 ms)
       Expected 1 to equal 2 because demo
  SKIP later
       not written yet

Failures:
  Math > breaks
    Expected 1 to equal 2 because demo

FAILED  3 tests, 1 passed, 1 failed, 0 errors, 1 skipped in 1 ms
```

`--quiet` hides passing tests and skips but keeps failures and the summary. `--no-color` removes color codes. Setting the `NO_COLOR` environment variable does the same.

## TAP

`--tap` prints the [Test Anything Protocol](https://testanything.org/), version 13. A failure message follows its line as a comment, and a skipped test carries `# SKIP`.

```text
TAP version 13
1..3
ok 1 - Math > adds
not ok 2 - Math > breaks
# Expected 1 to equal 2 because demo
ok 3 - Math > later # SKIP not written yet
```

## JSON

`--json` prints the report to standard output. `--json=FILE` saves it to a file instead.

```json
{
  "total": 3, "passed": 1, "failed": 1, "errors": 0, "skipped": 1,
  "durationMs": 0, "seed": 0,
  "tests": [
    { "suite": "Math", "name": "adds", "status": "passed", "message": "", "durationMs": 0 },
    { "suite": "Math", "name": "breaks", "status": "failed",
      "message": "Expected 1 to equal 2 because demo", "durationMs": 0 },
    { "suite": "Math", "name": "later", "status": "skipped",
      "message": "not written yet", "durationMs": 0 }
  ]
}
```

The real output is a single line. The status is one of `passed`, `failed`, `error` or `skipped`.

## JUnit XML

`--junit=FILE` writes the format that most build servers display natively.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<testsuites tests="3" failures="1" errors="0" skipped="1" time="0.000">
  <testsuite name="Math" tests="3" failures="1" errors="0" skipped="1" time="0.000">
    <testcase classname="Math" name="adds" time="0.000"/>
    <testcase classname="Math" name="breaks" time="0.000">
      <failure message="Expected 1 to equal 2 because demo"/>
    </testcase>
    <testcase classname="Math" name="later" time="0.000">
      <skipped message="not written yet"/>
    </testcase>
  </testsuite>
</testsuites>
```

## List without running

`--list` prints the selected tests and exits with `0`:

```text
Math > adds
Math > breaks
Math > later
```

Use it together with `--filter`, `--category` and `--exclude` to check what a selection picks.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Everything selected passed (skips do not fail a run) |
| `1` | A test failed or raised, or nothing was selected |
| `2` | A wrong argument, or a report file could not be written |

Pass `--allow-empty` when an empty selection should succeed, for example a filter that matches nothing in one job of a matrix.

## Options in code

`RunOptions` from `UnitTest.Runner` holds the same settings as the command line. Create it with `RunOptions.New()`, change what you need and pass it to `Run`.

| Field | Default | Command-line equivalent |
|---|---|---|
| `Filter` | `''` | `--filter=TEXT` |
| `OnlyCategory` | `''` | `--category=NAME` |
| `ExcludedCategory` | `''` | `--exclude=NAME` |
| `FailFast` | `False` | `--fail-fast` |
| `Shuffle` | `False` | `--shuffle` |
| `Seed` | `0` | `--seed=N` |
| `Repeats` | `1` | `--repeat=N` |
| `Format` | `'console'` | `--tap`, `--json` |
| `JsonFile` | `''` | `--json=FILE` |
| `JUnitFile` | `''` | `--junit=FILE` |
| `Color` | `True` | `--no-color` sets it to `False` |
| `Quiet` | `False` | `--quiet` |
| `ListOnly` | `False` | `--list` |
| `AllowEmpty` | `False` | `--allow-empty` |

```topaz
use UnitTest.Expect(Expect);
use UnitTest.Registry(AddSuite, AddTest);
use UnitTest.Runner(Run, RunOptions);

function Adds();
  Expect(2 + 2).ToEqual(4);
end;

AddSuite('Math');
AddTest('adds', Adds);

var Options := RunOptions.New();
Options.Quiet := True;
Options.Color := False;
Options.Filter := 'add';
var Report := Run(Options);
PrintLine(Report.Passed);
PrintLine(Report.Succeeded());
```

```text
1
true
```

`ParseArguments(list)` converts command-line style arguments to a `RunOptions`, and `Execute(options)` runs, prints the report and returns the exit code.

## Find flaky tests

Run in random order with a printed seed, then repeat the failing order:

```sh
topaz -p packages tests.tpz --shuffle
topaz -p packages tests.tpz --shuffle --seed=4242
topaz -p packages tests.tpz --repeat=20 --fail-fast
```

The seed is a number from 1 to 65000. A test that only fails in some orders usually depends on a global variable that an earlier test changed.

## See also

- [Running tests](running-tests.md)
- [Matchers](matchers.md)
