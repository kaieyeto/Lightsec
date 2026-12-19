# Step: MixedBooleanArithmetic

The `MixedBooleanArithmetic` step rewrites a bounded number of exact, nonzero
32-bit integer literals into arithmetic/Boolean expressions.

## Settings

| Key | Type | Default | Range |
| --- | --- | --- | --- |
| `Threshold` | number | `0.5` | `0` to `1` |
| `MaxTransforms` | number | `64` | `0` to `256` |

The default LightSec profile uses `Threshold = 0.35` and
`MaxTransforms = 48`. The pass is applied before VM lowering.

## Scope and limitations

The transform uses `x XOR y = x + y - 2 * (x AND y)` expressed with Lua
arithmetic and Boolean operators, so it does not require `bit32`. It skips
zero, fractions, non-finite values, and magnitudes above `4294967295`.

MBA is an obfuscation transform, not encryption. It increases static-analysis
work but does not hide a value from a runtime observer.
