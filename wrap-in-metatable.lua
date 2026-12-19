-- Regression fixture for WrapInMetatable.
local function make(seed)
    local value = seed
    return function(delta, ...)
        value = value + delta
        return value, select("#", ...), ...
    end
end

local fn = make(10)
local a, count, extra = fn(5, "x", "y")
assert(a == 15 and count == 2 and extra == "x")
