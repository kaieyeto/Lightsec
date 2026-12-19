---
description: LightSec is a Lua obfuscator written in pure Lua.
---

# LightSec Documentation

LightSec obfuscates Lua source code using AST transforms and a configurable pipeline.

Use the [LightSec Playground](https://lightsec-lua.github.io/LightSec/) to quickly try out settings and test small snippets. For larger scripts and advanced workflows, use the CLI (`lightsec-lua` or `cli.lua`).

This documentation covers:

- CLI usage (`lightsec-lua` and `cli.lua`)
- configuration and presets
- all built-in obfuscation steps
- embedding LightSec as a library
- [AST binding and transform guidance](advanced/ast-bindings.md)

## Who this is for

- Lua developers shipping scripts where source readability is a concern
- users integrating LightSec in build pipelines
- developers embedding LightSec into another Lua application

## Supported language targets

- Lua 5.1 (`Lua51`)
- LuaU (`LuaU`)

## Read in this order

1. Installation
2. Quickstart
3. CLI Usage
4. Presets
5. Custom Config
6. Step Reference
