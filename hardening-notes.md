# Hardening notes

## Imported and retained techniques

LightSec's hardened VM already uses per-prototype opcode maps, shuffled instruction
layouts, deferred instruction blocks, lazy constant decoding, payload/block
integrity checks, bounded loader limits, and validation of the serialized IR
before runtime generation. These overlap with the useful architecture in
AZT-Obfuscator and Eatfuscator, so their RC4/checksum wrappers and duplicate
instruction shuffling were not layered on top: RC4 is not modern authenticated
encryption, and a checksum whose verifier and key ship with the payload is not
a signature.

The LightSec profile additionally applies a bounded Mixed Boolean Arithmetic
(MBA) transform, adapted from the portable integer-constant technique in
AzureVM. It rewrites a limited number of exact, nonzero 32-bit integer literals
using the identity `x XOR y = x + y - 2 * (x AND y)`, expressed with ordinary
Lua arithmetic and Boolean operators. It does not require `bit32`, and it
skips fractions, zero, non-finite values, and integers outside the 32-bit
magnitude bound.

## Security boundary

All client-side protection is executed on a host controlled by the person
inspecting it. Runtime checks, encoded constants, and VM instructions can
ultimately be observed or patched while executing. MBA and obfuscation increase
analysis cost; they do not encrypt secrets against the runtime owner, create a
trusted execution environment, or guarantee that tampering is impossible.
Do not embed passwords, API credentials, signing keys, or other secrets in
client-distributed scripts. Keep sensitive authorization decisions server-side.

## Compatibility

The MBA pass is deliberately bounded (48 transforms maximum in the default
profile, with a 0.35 per-literal selection probability). This limits output
growth. It should still be validated with the full Lua/Luau regression suite
and in the actual Roblox Luau runtime before release.
