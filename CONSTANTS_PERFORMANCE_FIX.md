# PolyMorphicConstants performance fix

- Numeric morphing is limited to one generated expression layer; nested operands remain literals.
- Numeric form selection no longer allocates and shuffles a new table for every constant.
- Inline string mutation is capped at 24 bytes per literal.
- Default mutation thresholds are reduced for large inputs.
- Shadow-junk insertion is opt-in by default, avoiding a second full AST rewrite.

These changes target predictable AST growth on large Lua/Luau inputs. Settings explicitly supplied by a caller can still raise the mutation thresholds, but the numeric depth and string-size hard caps remain.
