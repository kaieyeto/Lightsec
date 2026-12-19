-- This Script is Part of LightSec
--
-- nil.lua
--
-- This Script contains the expression handler for the NilExpression.

local Ast = require("lightsec.ast");

return function(self, expression, funcDepth, numReturns)
    local regs = {};
    for i = 1, numReturns do
        regs[i] = self:allocRegister();
        self:addStatement(self:setRegister(regs[i], Ast.NilExpression()), {regs[i]}, {}, false);
    end
    return regs;
end;

