# Using LightSec as a Library

LightSec can be required directly from Lua.

## In this repository

```lua
local LightSec = require("src.lightsec")

local code = 'print("Hello")'
local pipeline = LightSec.Pipeline:fromConfig(LightSec.Presets.Medium)
local out = pipeline:apply(code, "inline-source.lua")
print(out)
```

## Integration in another project

Copy the `src/` tree and make sure `require` can resolve `src.lightsec` (or adapt your `package.path` to where `lightsec.lua` is located).

## Useful runtime controls

Disable noisy logs:

```lua
LightSec.Logger.logLevel = LightSec.Logger.LogLevel.Error
```

Enable syntax highlighting in unparser output:

```lua
local pipeline = LightSec.Pipeline:new({
  LuaVersion = "Lua51",
  PrettyPrint = false,
  Highlight = true,
})
```

## Notes

- `pipeline:apply` expects source code text.
- If `apply` is called with no filename, logs use `Anonymous Script`.
