---
tags:
    - Standard Library
    - Core Library
---

# Random Generators and Hashes

Use `Core.Random.RandomGenerator` for repeatable simulations or tests. `New(Seed)` initializes a pseudorandom sequence. `Clone()` copies its current state without sharing future updates. `NextInt(Min, Max)` includes both endpoints, and `NextFloat()` produces a value in `[0, 1)`. The generator also provides `NextUInt64`, `FloatBetween`, `Fill`, `Shuffle`, and `Choice`.

```topaz
use Core.Random(RandomGenerator);

var Original := RandomGenerator.New(17);
var Copy := Original.Clone();
PrintLine(Original.NextInt(1, 6) = Copy.NextInt(1, 6));
```

The comparison prints `true`. This is deterministic randomness, not a source for secrets. Use `Core.Crypto.RandomBytes(Count)` for operating-system entropy.

| `Core.Crypto` function | Purpose |
|---|---|
| `RandomBytes(Count)`, `RandomHex(Bytes)` | Produce random data or its hexadecimal representation. |
| `SHA256(Text)`, `HashFile(Path, Algorithm)` | Compute a digest. A plain digest does not authenticate whoever supplied the input. |
| `HMACSHA256(Key, Text)` | Compute a keyed authentication code. |
| `UUID()` | Generate a unique identifier. |
| `MD5(Text)`, `SHA1(Text)` | Interoperate with formats that require older digests. Do not choose them for new security-sensitive uses. |

None of these digest functions encrypts text or replaces a password hashing scheme.
