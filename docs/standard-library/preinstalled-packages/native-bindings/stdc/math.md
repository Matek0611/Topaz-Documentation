---
tags:
    - Standard Library
    - Native Bindings
---

# StdC.Math

The C `math.h` functions. Most come in a `Double` form (`sin`) and a `Single` form with an `f` suffix (`sinf`).

```topaz
use StdC.Math(...);
```

Requires a 64-bit target.

The signatures below are copied from the package source. See [StdC](index.md) for conventions that apply to every module.

## Example: Square roots, powers and rounding

```topaz
use StdC.Math(sqrt, pow, floor, ceil, fabs, fmod);

PrintLine(sqrt(81.0));
PrintLine(pow(2.0, 10.0));
PrintLine(floor(2.7), ' ', ceil(2.1));
PrintLine(fabs(-3.5));
PrintLine(fmod(7.5, 2.0));
```

```text
9
1024
2 3
3.5
1.5
```

## Functions

### `acos`

```topaz
function acos(x: Double): Double;
```

### `acosf`

```topaz
function acosf(x: Single): Single;
```

### `asin`

```topaz
function asin(x: Double): Double;
```

### `asinf`

```topaz
function asinf(x: Single): Single;
```

### `atan`

```topaz
function atan(x: Double): Double;
```

### `atanf`

```topaz
function atanf(x: Single): Single;
```

### `cos`

```topaz
function cos(x: Double): Double;
```

### `cosf`

```topaz
function cosf(x: Single): Single;
```

### `sin`

```topaz
function sin(x: Double): Double;
```

### `sinf`

```topaz
function sinf(x: Single): Single;
```

### `tan`

```topaz
function tan(x: Double): Double;
```

### `tanf`

```topaz
function tanf(x: Single): Single;
```

### `acosh`

```topaz
function acosh(x: Double): Double;
```

### `acoshf`

```topaz
function acoshf(x: Single): Single;
```

### `asinh`

```topaz
function asinh(x: Double): Double;
```

### `asinhf`

```topaz
function asinhf(x: Single): Single;
```

### `atanh`

```topaz
function atanh(x: Double): Double;
```

### `atanhf`

```topaz
function atanhf(x: Single): Single;
```

### `cosh`

```topaz
function cosh(x: Double): Double;
```

### `coshf`

```topaz
function coshf(x: Single): Single;
```

### `sinh`

```topaz
function sinh(x: Double): Double;
```

### `sinhf`

```topaz
function sinhf(x: Single): Single;
```

### `tanh`

```topaz
function tanh(x: Double): Double;
```

### `tanhf`

```topaz
function tanhf(x: Single): Single;
```

### `exp`

```topaz
function exp(x: Double): Double;
```

### `expf`

```topaz
function expf(x: Single): Single;
```

### `exp2`

```topaz
function exp2(x: Double): Double;
```

### `exp2f`

```topaz
function exp2f(x: Single): Single;
```

### `expm1`

```topaz
function expm1(x: Double): Double;
```

### `expm1f`

```topaz
function expm1f(x: Single): Single;
```

### `log`

```topaz
function log(x: Double): Double;
```

### `logf`

```topaz
function logf(x: Single): Single;
```

### `log10`

```topaz
function log10(x: Double): Double;
```

### `log10f`

```topaz
function log10f(x: Single): Single;
```

### `log1p`

```topaz
function log1p(x: Double): Double;
```

### `log1pf`

```topaz
function log1pf(x: Single): Single;
```

### `log2`

```topaz
function log2(x: Double): Double;
```

### `log2f`

```topaz
function log2f(x: Single): Single;
```

### `logb`

```topaz
function logb(x: Double): Double;
```

### `logbf`

```topaz
function logbf(x: Single): Single;
```

### `sqrt`

```topaz
function sqrt(x: Double): Double;
```

### `sqrtf`

```topaz
function sqrtf(x: Single): Single;
```

### `cbrt`

```topaz
function cbrt(x: Double): Double;
```

### `cbrtf`

```topaz
function cbrtf(x: Single): Single;
```

### `ceil`

```topaz
function ceil(x: Double): Double;
```

### `ceilf`

```topaz
function ceilf(x: Single): Single;
```

### `floor`

```topaz
function floor(x: Double): Double;
```

### `floorf`

```topaz
function floorf(x: Single): Single;
```

### `trunc`

```topaz
function trunc(x: Double): Double;
```

### `truncf`

```topaz
function truncf(x: Single): Single;
```

### `round`

```topaz
function round(x: Double): Double;
```

### `roundf`

```topaz
function roundf(x: Single): Single;
```

### `rint`

```topaz
function rint(x: Double): Double;
```

### `rintf`

```topaz
function rintf(x: Single): Single;
```

### `nearbyint`

```topaz
function nearbyint(x: Double): Double;
```

### `nearbyintf`

```topaz
function nearbyintf(x: Single): Single;
```

### `fabs`

```topaz
function fabs(x: Double): Double;
```

### `fabsf`

```topaz
function fabsf(x: Single): Single;
```

### `erf`

```topaz
function erf(x: Double): Double;
```

### `erff`

```topaz
function erff(x: Single): Single;
```

### `erfc`

```topaz
function erfc(x: Double): Double;
```

### `erfcf`

```topaz
function erfcf(x: Single): Single;
```

### `lgamma`

```topaz
function lgamma(x: Double): Double;
```

### `lgammaf`

```topaz
function lgammaf(x: Single): Single;
```

### `tgamma`

```topaz
function tgamma(x: Double): Double;
```

### `tgammaf`

```topaz
function tgammaf(x: Single): Single;
```

### `atan2`

```topaz
function atan2(x: Double, y: Double): Double;
```

### `atan2f`

```topaz
function atan2f(x: Single, y: Single): Single;
```

### `pow`

```topaz
function pow(x: Double, y: Double): Double;
```

### `powf`

```topaz
function powf(x: Single, y: Single): Single;
```

### `hypot`

```topaz
function hypot(x: Double, y: Double): Double;
```

### `hypotf`

```topaz
function hypotf(x: Single, y: Single): Single;
```

### `fmod`

```topaz
function fmod(x: Double, y: Double): Double;
```

### `fmodf`

```topaz
function fmodf(x: Single, y: Single): Single;
```

### `remainder`

```topaz
function remainder(x: Double, y: Double): Double;
```

### `remainderf`

```topaz
function remainderf(x: Single, y: Single): Single;
```

### `copysign`

```topaz
function copysign(x: Double, y: Double): Double;
```

### `copysignf`

```topaz
function copysignf(x: Single, y: Single): Single;
```

### `nextafter`

```topaz
function nextafter(x: Double, y: Double): Double;
```

### `nextafterf`

```topaz
function nextafterf(x: Single, y: Single): Single;
```

### `fdim`

```topaz
function fdim(x: Double, y: Double): Double;
```

### `fdimf`

```topaz
function fdimf(x: Single, y: Single): Single;
```

### `fmax`

```topaz
function fmax(x: Double, y: Double): Double;
```

### `fmaxf`

```topaz
function fmaxf(x: Single, y: Single): Single;
```

### `fmin`

```topaz
function fmin(x: Double, y: Double): Double;
```

### `fminf`

```topaz
function fminf(x: Single, y: Single): Single;
```

### `fma`

```topaz
function fma(x: Double, y: Double, z: Double): Double;
```

### `frexp`

```topaz
function frexp(x: Double, ref exponent: Integer): Double;
```

### `ldexp`

```topaz
function ldexp(x: Double, exponent: Integer): Double;
```

### `modf`

```topaz
function modf(x: Double, ref integral: Double): Double;
```

### `ilogb`

```topaz
function ilogb(x: Double): Integer;
```

### `scalbn`

```topaz
function scalbn(x: Double, n: Integer): Double;
```

### `llround`

```topaz
function llround(x: Double): LongInteger;
```

### `llrint`

```topaz
function llrint(x: Double): LongInteger;
```
