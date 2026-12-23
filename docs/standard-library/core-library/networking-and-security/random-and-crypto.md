---
description: Use Core.Random.RandomGenerator for repeatable simulations or tests.
tags:
    - Standard Library
    - Core Library
---

# Random Generators and Hashes

Use `Core.Random.RandomGenerator` for repeatable simulations or tests. `New(Seed)` initializes a pseudorandom sequence. `Clone()` copies its current state without sharing future updates. `NextInt(Min, Max)` includes both endpoints, and `NextFloat()` produces a value in `[0, 1)`. The generator also provides `NextUInt64`, `FloatBetween`, `Fill`, `Shuffle`, and `Choice`.

## Generator methods

| Method | Contract |
|---|---|
| `NextUInt64()` | Advances the generator and returns an unsigned 64-bit value. |
| `NextInt(Min, Max)` | Returns an integer in the closed interval. A lower bound greater than the upper bound raises. |
| `NextFloat()` | Returns a floating-point value from zero up to but not including one. |
| `FloatBetween(Min, Max)` | Returns a value in a half-open interval. The lower bound must be strictly less than the upper bound. |
| `Fill(Buffer)` | Writes pseudorandom bytes into the already sized buffer without resizing it. |
| `Shuffle(Items)` | Returns a shuffled copy. The input array retains its order. |
| `Choice(Items)` | Returns one element. An empty array raises. |
| `Clone()` | Copies the current state. Later draws from either generator do not advance the other. |

```topaz
use Core.Random(RandomGenerator);

var Original := RandomGenerator.New(17);
var Copy := Original.Clone();
PrintLine(Original.NextInt(1, 6) = Copy.NextInt(1, 6));
```

The comparison prints `true`. This is deterministic randomness, not a source for secrets. Use `Core.Crypto.RandomBytes(Count)` for operating-system entropy.

## Random data and digest functions

| `Core.Crypto` function | Purpose |
|---|---|
| `RandomBytes(Count): Bytes` | Returns bytes from the operating system's entropy provider. Use this function for secrets. A zero count returns an empty buffer. An invalid count or unavailable provider raises. |
| `RandomHex(Bytes): String` | Returns two lowercase hexadecimal digits per requested pseudorandom byte. The byte count is clamped to `0` through `4096`. This function does not use the same entropy provider as `RandomBytes()`. Do not use it for secrets. |
| `SHA256(Text)` | Computes a SHA-256 digest of UTF-8 text. A plain digest does not authenticate whoever supplied the input. |
| `HashFile(Path, Algorithm)` | Hashes file bytes. `md5` and `sha1` select those algorithms. Any other name selects SHA-256, so validate an algorithm name before passing it on. Returns `''` when reading fails. |
| `HMACSHA256(Key, Text)` | Compute a keyed authentication code. |
| `UUID()` | Returns a lowercase UUID string with hyphens and no braces. Use it as an identifier, not as a credential. |
| `MD5(Text)`, `SHA1(Text)` | Interoperate with formats that require older digests. Do not choose them for new security-sensitive uses. |

None of these digest functions encrypts text or replaces a password hashing scheme.
