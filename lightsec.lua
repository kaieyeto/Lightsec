-- Single-build LightSec launcher. The only public profile is LightSec.
local source = debug.getinfo(1, "S").source
local script = source:sub(1, 1) == "@" and source:sub(2) or arg[0]
script = script:gsub("\\", "/")
local root = script:match("^(.*)/[^/]+$") or "."
package.path = root .. "/?.lua;" .. root .. "/?/init.lua;" .. root .. "/src/?.lua;" .. root .. "/src/?/init.lua;" .. package.path
for i = 1, #arg do
    if arg[i] == "--preset" or arg[i] == "--p" then
        assert(arg[i + 1] == "LightSec", "LightSec has one public profile: --preset LightSec")
    elseif arg[i]:match("^%-%-preset=") then
        assert(arg[i]:match("^%-%-preset=(.+)$") == "LightSec", "LightSec has one public profile: LightSec")
    end
end
arg[0] = root .. "/cli.lua"
dofile(root .. "/cli.lua")
