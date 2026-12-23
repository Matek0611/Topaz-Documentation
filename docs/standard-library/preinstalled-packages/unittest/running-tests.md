---
description: Command-line options for running and filtering tests.
icon: material/play-circle
tags:
    - Standard Library
    - Testing
---

# Running Tests

Arguments follow the script name:

```sh
topaz -p packages tests.tpz --filter=math --junit=report.xml
```

## Command line

| Argument | Effect |
|---|---|
| `--filter=TEXT` | Run tests whose `Suite > name` contains TEXT, ignoring case |
| `--category=NAME`, `--exclude=NAME` | Select by category |
| `--fail-fast` | Stop after the first failure |
| `--shuffle`, `--seed=N` | Random order. Repeat it with the printed seed (1 to 65000) |
| `--repeat=N` | Run the selection N times to hunt flaky tests |
| `--list` | Print the selected tests without running them |
| `--tap`, `--json` | Print a TAP or JSON report |
| `--json=FILE`, `--junit=FILE` | Save a report |
| `--quiet`, `--no-color` | Print less, or print without color (`NO_COLOR` works too) |
| `--allow-empty` | Succeed when nothing is selected |
| `--help` | List the arguments |

## Sample output

```text
Math
  PASS adds numbers (0 ms)
  PASS positive [1] (0 ms)
  FAIL fails on purpose (1 ms)
       Expected 1 to equal 2 because demo
  SKIP later
       not written yet
```

## Run from code

`Run(options)` from `UnitTest.Runner` returns a `TestReport` with the counters `Passed`, `Failed`, `Errors`, `Skipped`, `Duration`, and `Seed`, the method `Succeeded()`, and one result per test in `Results`. Each result has `Suite`, `Name`, `Status`, `Text`, and `Duration`.

`ParseArguments(list)` turns command-line style arguments into options, and `Execute(options)` runs, prints, and returns the exit code.

## Replaced code is restored

The runner calls `RestoreAll()` after every test. Any function or method that a test replaced with `Stub`, `Replace`, `StubMethod` or a mock goes back to its real code before the next test starts. See [Spies, stubs and mocks](spies.md#replace-a-function).
