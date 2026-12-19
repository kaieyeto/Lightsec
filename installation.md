# Installation

## Linux and macOS (recommended)

Install latest release:

```bash
curl -fsSL https://raw.githubusercontent.com/LightSec/LightSec/master/install.sh | sh
```

Verify installation:

```bash
LightSec --version
```

Update later:

```bash
LightSec update
```

The release bundle includes a Lua runtime (`runtime/lua`), so you do not need a separate Lua install for packaged CLI usage.

## From source

```bash
git clone https://github.com/LightSec/LightSec.git
cd LightSec
lua ./cli.lua --version
```

Then run obfuscation:

```bash
lua ./cli.lua --preset Medium ./your_file.lua
```

For source usage, LightSec expects a Lua runtime (LuaJIT, `lua5.1`, or `lua`).
