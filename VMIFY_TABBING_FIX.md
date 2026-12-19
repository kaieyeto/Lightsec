# LightSec VMify tabbing fix

`Unparser:unparseExpression` now normalizes an omitted `tabbing` argument to `0`.
Some VM-generated AST expression paths call the expression unparser without an
indentation level. Table constructors then evaluate `tabbing + 1`, which caused
the reported nil arithmetic error. The default is applied at the public method
boundary so recursive expression calls inherit a numeric indentation level.

This is a targeted source-level fix. Run the project's Lua test suite and the
same large input to verify end-to-end behavior in the target environment.
