-- Luau floor-division parser regression tests
local a = 7 // 2
local b = -7 // 2
local c = 10 // 3 * 2
local d = 10 * 3 // 4
local e = 20 // 3 // 2
local f = (#"abcdef" * 3 // 4 + 3)
return a, b, c, d, e, f
