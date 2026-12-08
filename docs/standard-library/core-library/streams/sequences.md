---
tags:
    - Standard Library
    - Core Library
---

# Arrays and Lazy Sequences

Use eager array methods when you need a collection now. For example, `Sorted()` and `Distinct()` return arrays. Use `Stream()` when you want to compose transformations before traversing the input. `Core.Streams.Range`, `Generate`, and `Iterate` construct additional sequence sources.

| Stage | Examples | When work happens |
|---|---|---|
| Source | `Array.Stream()`, `Range`, `Generate`, `Iterate`, `TextReader.Lines()` | Supplies values as the sequence is consumed. |
| Intermediate | `&Map`, `Filter`, `Skip`, `Take`, `Limit` | Configures traversal without pulling elements. |
| Terminal | `ToArray()`, `Count()`, `Sum()` | Traverses the pipeline and consumes it. |

```topaz
use Core.Streams(Range);

var Selected := Range(0, 100).Filter(^function(Value: LongInteger): Boolean;
  exit Value mod 3 = 0;
end).Limit(4).ToArray();

for var Value in Selected do
  PrintLine(Value);
```

The output is `0`, `3`, `6`, and `9`. `Limit` bounds downstream work without materializing the entire range. Apply a finite limit before an operation that needs all elements from a potentially unbounded source.

A linked sequence is not an independent copy of its upstream source. After a terminal operation, build a fresh pipeline to run it again or reuse the materialized array. Close a sequence or its owning reader when it owns a resource you still need to release. `Core.Collections` is registered as a namespace, but the array and sequence APIs above are methods on values rather than functions imported from that namespace.
