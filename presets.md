# LightSec profile

LightSec exposes one profile: `LightSec`. There are no Fast/Balanced/Strong choices to configure. The profile combines LightSec AST optimization, string splitting, polymorphic constants, control-flow flattening, identifier mutation and wrapper transforms with the bundled LightSec block VM for Roblox Luau.

Run it with:

```sh
lua ./lightsec.lua --LuaU ./input.luau
```

The CLI selects LightSec automatically when no preset is supplied. `--preset LightSec` is accepted for explicitness. Lua 5.1 output uses the LightSec register-VM compatibility route; Roblox Luau uses the LightSec VM when the source is supported by its parser/compiler.
