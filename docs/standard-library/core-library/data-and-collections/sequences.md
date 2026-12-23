---
description: Process values one at a time with lazy sequences.
icon: material/view-list-outline
tags:
    - Standard Library
    - Core Library
---

# Arrays and Lazy Sequences

An [array](../../../language-reference/inbuilt-types/arrays.md) holds values you can index, modify, and traverse repeatedly. A **lazy sequence** describes a traversal. It pulls values from a source as an operation requests them and can be consumed only once.

## Choose between an array and a lazy sequence

| What you need | Use | When work happens |
|---|---|---|
| Index or edit existing values | `Items[Index]`, `Items.Add(Value)` | The operation accesses or modifies the array immediately. |
| Produce another array now | `Items.Filter(Predicate)`, `Items.Sorted()` | The call computes and returns a new array before the next statement runs. |
| Compose several transformations without creating an array for each stage | `Items.Stream().Filter(Predicate).Take(5)` | The intermediate calls link stages. A terminal operation starts traversal. |
| Read values on demand without an initial array | `Range()`, `Generate()`, `Iterate()`, `Reader.Lines()` | The source produces values only when downstream operations ask for them. |

Array transformations leave the original array structure intact. This is not a deep copy: if an output element is the same component as an input element, both arrays refer to that component. Terminal methods such as `Count()` and `AnyMatch()` do not consume an array.

### Example: transform an array immediately

```topaz
var Cities: array of String := ['Siedlce', 'Lublin', 'Siedlce', 'Łuków'];
var Unique := Cities.Distinct();

PrintLine(Cities.Size(), ' entries, ', Unique.Size(), ' unique cities');
for var City in Unique do
  PrintLine(City);
```

```text
4 entries, 3 unique cities
Siedlce
Lublin
Łuków
```

`Distinct()` keeps the first occurrence of each value. It does not sort the array.

## Create a lazy source

| Source | Result and behavior |
|---|---|
| `Items.Stream()` | Traverses the original array in index order instead of taking a snapshot. Do not change the array while a sequence uses it. Traversal can raise if the array's size differs from its size at stream creation. |
| `Core.Streams.Range(Start, EndExclusive[, Step])` | Yields `LongInteger` values from `Start` up to but not including `EndExclusive`. The default step is `1`. A negative step traverses downwards. Zero raises. A step pointing away from the boundary produces no values. |
| `Core.Streams.Generate(Supplier)` | Calls a zero-argument function for each requested value. The function's return type determines the element type. Apply a bound if the consumer must finish. |
| `Core.Streams.Iterate(Seed, Next)` | Yields the seed first, then calls `Next(Previous)` for each subsequent value. The seed must be compatible with the callback's element type. |
| `Reader.Lines([LeaveOpen])` | Yields text lines from the reader's current position, including blank lines and a final line without a newline. By default, closing or consuming the sequence leaves the reader open. Pass `false` to close the reader's stream when traversal ends or the sequence is explicitly closed. |

`Range(2, 8, 2)` yields `2`, `4`, and `6`. `Range(8, 2, -2)` yields `8`, `6`, and `4`. Unlike `Range()`, the [counted-loop syntax](../../../language-reference/inbuilt-types/ranges.md#counted-loops) can include its final bound. A [range type](../../../language-reference/inbuilt-types/ranges.md#range-types) such as `2..8` constrains assignments to a variable instead of yielding values.

### Start a stream from an existing array

Call `Stream()` on any regular `array of T`. No import is needed. The stream retains the array's element type, so use `String` callback parameters for an `array of String` and `Integer` parameters for an `array of Integer`.

This example finds the first two destinations other than Siedlce. `Stream()` defers the filter, `Take(2)` stops after the second match, and `ToArray()` returns a regular array you can index or traverse again.

```topaz
var Cities: array of String := ['Siedlce', 'Lublin', 'Warszawa', 'Łuków'];

var Selected := Cities.Stream().Filter(^function(City: String): Boolean;
  Result := City <> 'Siedlce';
end).Take(2).ToArray();

PrintLine(Selected[0]);
PrintLine(Selected[1]);
PrintLine(Cities.Size());
```

```text
Lublin
Warszawa
4
```

`Łuków` never reaches the predicate because the stream already found two matches. Consuming the stream does not consume `Cities`. For another pass, call `Cities.Stream()` again. If you only need a summary, end the pipeline with a method such as `Count()` or `AnyMatch()` instead of `ToArray()`.

## Transform, select, and order values

These methods return an array when called directly on an array and a linked sequence when called on a lazy source.

| Method | Contract |
|---|---|
| `&Map(Mapper)` | Replaces each element with one value. The mapper's declared return type determines the output element type. |
| `FlatMap(Mapper)` | Calls the mapper per element and emits the contents of each returned array in order. The mapper must declare an array return type. An empty returned array emits nothing. |
| `Filter(Predicate)` | Keeps values for which the callback returns `true`. |
| `Skip(Count)` | Discards that many initial values. Skipping past the end produces an empty result. |
| `Take(Count)`, `Limit(Count)` | Keep at most that many initial values. `Take(0)` and `Limit(0)` produce no values and do not pull from the source. |
| `TakeWhile(Predicate)` | Emits the initial run of matching elements and stops at the first nonmatch, excluding it. |
| `DropWhile(Predicate)` | Drops the initial run of matching elements. Emits the first nonmatch and the rest without testing them again. |
| `Peek(Action)` | Calls an action for each value that reaches the stage, then forwards the original value. Downstream short-circuiting can prevent some values from reaching the action. |
| `Concat(Other)` | Emits this input, then the other array or sequence. Both must have the same element type. A lazy sequence cannot concatenate itself. |
| `Distinct([MaxKeys])` | Retains the first of each equal value. Tracks unique keys incrementally and raises if an explicit `MaxKeys` would be exceeded. |
| `Sorted([MaxElements])` | Produces a stable sort. Even on a lazy sequence it buffers the entire upstream input before emitting its first value. Raises if an explicit `MaxElements` would be exceeded. |

Counts and explicit buffer caps must be nonnegative. Put a limit **before** `Sorted()` to bound its input. A limit after sorting restricts the output, not how much input the sort must read. Similarly, `Filter(Predicate).Take(5)` requests five **matches** and may pull more than five source values. On an unbounded source it might never find enough matches.

### Callback signatures

Use one synchronous, unbound function. Element parameters must match the source element type or be explicitly `Auto` where accepted. Callback parameters cannot be `ref`. A predicate returns `Boolean`, an action has no return value, and a reducer takes two elements and returns one element of the same type. Use the escaped names `&Map` and `&ForEach` in Topaz code.

### Example: see how much of a sequence is evaluated

```topaz
use Core.Streams(Range);

var Checked := 0;
var Departures := Range(1, 25).Filter(^function(Hour: LongInteger): Boolean;
  Checked += 1;
  Result := Hour mod 3 = 0;
end).Take(2);

PrintLine('Before traversal: ', Checked);
for var Hour in Departures.ToArray() do
  PrintLine('Warszawa departure hour: ', Hour);
PrintLine('After traversal: ', Checked);
```

```text
Before traversal: 0
Warszawa departure hour: 3
Warszawa departure hour: 6
After traversal: 6
```

`Filter()` and `Take()` do not call the predicate when the sequence is built. `ToArray()` stops pulling after the second match.

## Consume a sequence or summarize an array

| Terminal method | Result |
|---|---|
| `ToArray()` | Materializes the output in encounter order as a typed array. |
| `Count()` | Returns the number of output values as `LongInteger`. A lazy chain must be traversed to count its output. |
| `&ForEach(Action)` | Calls the action once per output value, in order, and returns no value. |
| `AnyMatch(Predicate)` | Stops at the first matching value. Returns `false` for empty input. |
| `AllMatch(Predicate)` | Stops at the first nonmatching value. Returns `true` for empty input. |
| `NoneMatch(Predicate)` | Stops at the first matching value. Returns `true` for empty input. |
| `Reduce(Identity, Reducer)` | Folds left to right, starting with `Identity`. Returns `Identity` for empty input. |
| `TryFirst(ref Value)` | Stops after the first value and assigns it to `Value`. |
| `TryMin(ref Value)`, `TryMax(ref Value)` | Traverse the input and assign the smallest or largest value. |
| `TryReduce(Reducer, ref Value)` | Folds without an explicit identity. The first element is the initial accumulator. |
| `Sum()` | Returns zero for empty numeric input. Signed integer sums return `LongInteger`, unsigned sums return `QWord`, floating-point sums return `Double`, and `Currency` sums retain `Currency`. Integer overflow raises. |
| `TryAverage(ref Value)` | Computes the mean of numeric input and writes it to a `Double` variable. |

The `Try` methods return `true` and assign the output on success. They return `false` and leave it unchanged when the input is empty. The output variable must have the sequence element type, except for `TryAverage()`, which requires `Double`.

### Example: handle an empty result without a sentinel

```topaz
use Core.Streams(Range);

var FirstHour: LongInteger;
if Range(8, 8).TryFirst(ref FirstHour) then
  PrintLine('First departure from Łuków: ', FirstHour)
else
  PrintLine('No departures from Łuków.');
```

The two bounds are equal, so the sequence is empty and the example prints `No departures from Łuków.`.

## Reuse values and release resources

Linking an intermediate stage passes traversal ownership to the new stage. Do not branch from an already linked source or call a terminal on it separately. After a terminal runs, the sequence is closed, including when a short-circuit terminal stops early or a callback raises. To traverse again, build a fresh sequence or keep the array returned by `ToArray()`.

Call `Close()` on the final stage if you abandon a pipeline before running a terminal. For line sources, see [`TextReader`](../files-streams-and-console/streams.md#textreader-component) for reader and stream ownership. These sequence sources are registered in `Core.Streams`, not in `Core.Collections`.
