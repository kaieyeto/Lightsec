# Step: AntiTamper

Constructor key: `AntiTamper`

The legacy AST step injects anti-tamper and anti-hook checks. The commercial LightSec VM profile additionally runs 197 compatible Lua/Luau and Roblox semantic checks and generates exactly 100 independent member/marker integrity records per build. The semantic checks cover primitive and metatable behavior, Luau multi-return/table semantics, Roblox services and Instances, datatypes, signals, enums, RunService/Studio behavior, buffers and optional EncodingService functionality. Checks are gated to actual Roblox/Luau environments; unavailable optional APIs are handled according to the supplied checks. Every record is validated before payload decoding; a missing, malformed, mismatched or corrupted record fails closed. BindableEvent probes validate signal/connection semantics without assuming callbacks execute synchronously or yielding through a protected call, avoiding scheduler-dependent false positives. Failed semantic checks identify their check label; successful checks remain silent.

## Settings

| Key | Type | Default |
| --- | --- | --- |
| `UseDebug` | boolean | `true` |

## Behavior notes

- If pipeline `PrettyPrint` is enabled, this step logs a warning and is skipped.
- With `UseDebug = true`, generated code uses debug-library-based checks.
- The LightSec VM integrity layer independently validates packed record words, record checksums, aggregate dependencies, payload length/digests, constants and decoded instruction structures.
- Validation order and record field layouts are randomized per build.
- The supplied executor API/environment fingerprinting section is not integrated; it is intentionally excluded from this runtime semantic suite.
- The client-side checks increase tamper-detection cost; they are not a cryptographic signature and cannot be made impossible to patch on a fully controlled client.

## Example

```lua
{ Name = "AntiTamper", Settings = { UseDebug = false } }
```
