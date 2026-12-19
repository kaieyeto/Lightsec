-- Regression coverage for MBA-transformed integer constants.
-- The LightSec preset applies the transform before VM compilation.
local values = {
    1, 2, 7, 15, 16, 127, 128, 255, 256, 257,
    65535, 65536, 1048575, 2147483647, 2147483648, 4294967295,
    -1, -7, -255, -256, -65535, -2147483647, -4294967295,
}
local expected = {
    1, 2, 7, 15, 16, 127, 128, 255, 256, 257,
    65535, 65536, 1048575, 2147483647, 2147483648, 4294967295,
    -1, -7, -255, -256, -65535, -2147483647, -4294967295,
}
for i, value in ipairs(values) do
    assert(value == expected[i])
end

-- Values outside the exact 32-bit integer domain must retain ordinary semantics.
local fraction = 12.5
local large = 4294967296
local negativeZero = -0.0
assert(fraction == 12.5 and large == 4294967296 and 1 / negativeZero == -math.huge)

print("mixed boolean arithmetic OK")
