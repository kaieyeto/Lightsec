# LightSec

LightSec is one unified Lua/Luau obfuscator with one public profile: **LightSec**. It merges LightSec AST transformations and wrapper protections with the bundled LightSec bytecode compiler/runtime. LightSec is no longer a separately selectable engine.

## Quick start

Requirements: Lua 5.1+ or LuaJIT for the host CLI.

```sh
# Roblox Luau (merged LightSec VM + LightSec protection stages)
lua ./lightsec.lua --LuaU ./input.luau

# Lua 5.1 compatibility route
lua ./lightsec.lua --Lua51 ./input.lua
```

The CLI selects the LightSec profile automatically. `--preset LightSec` is also accepted.

## What the single profile combines

- LightSec conservative AST optimization, dead-code injection, string splitting and polymorphic constants.
- Bounded mixed-Boolean-arithmetic (MBA) rewriting of selected exact 32-bit integer literals, adapted from AzureVM's portable hardening approach. A per-build transform cap controls expression growth.
- LightSec control-flow flattening before VM lowering.
- LightSec's register-bytecode compiler, per-prototype opcode maps, shuffled instruction layouts, lazy instruction blocks, LZ77 + adaptive range-coded compression, encrypted/masked payload and constants, integrity guards, dependency checks and two-layer VM shell for Roblox Luau.
- 197 compatible Lua/Luau and Roblox runtime semantic checks are included when anti-tamper is enabled (executor fingerprinting/capability probes from the supplied source are intentionally excluded).
- Exactly 100 independently generated integrity records per obfuscated build when anti-tamper is enabled. Each record has a distinct member/marker pair, packed-word validation and record checksum; record order and field layout are shuffled, and an aggregate dependency must pass before payload decoding.
- LightSec string/constant protection, number rewriting, identifier mutation and metatable wrappers around the generated runtime.
- One internally selected compatibility route: Lua 5.1 uses the LightSec register VM; Roblox Luau uses LightSec when its parser/compiler supports the input dialect. This is not a user-selectable profile or engine choice.

## Runtime compatibility

The LightSec runtime uses Roblox Luau facilities including `buffer`, `bit32`, `table.freeze`, `getfenv` and `setfenv`. It should be tested in the actual Roblox Luau environment. When the LightSec parser/compiler cannot accept a source dialect, LightSec logs the reason and uses the LightSec VM compatibility route instead of emitting a partial result.

The 100-record layer is tamper-evidence and diversification, not a cryptographic signature: an attacker controlling the client can ultimately patch client-side checks. Obfuscation increases reverse-engineering cost; it cannot make client-side code impossible to inspect or guarantee runtime compatibility. Run semantic regression tests and test generated output in the target environment before deployment.

## Project contents

- `lightsec.lua` — single-build launcher
- `src/lightsec_core/` — namespaced LightSec bytecode compiler/runtime integrated into LightSec
- `src/lightsec/` — LightSec parser, AST pipeline and compatibility VM
- `src/presets.lua` — the single public LightSec profile
- `tests/`, `doc/`, `scripts/` — regression suite and documentation

## Third-party notices

The LightSec-derived code retains its included license and attribution. The supplied LightSec source archive did not include a license file or explicit license metadata; confirm permission for commercial redistribution before distributing the merged source.
