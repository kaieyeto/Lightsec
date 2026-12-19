# Source project review

This review compared the supplied AzureVM, AZT-Obfuscator-Soucre, and
Eatfuscator archives with the existing LightSec tree.

## Adopted

- **AzureVM:** bounded, portable mixed-Boolean-arithmetic rewriting for exact
  32-bit integer literals. The LightSec port has a strict transform cap and
  skips zero, fractional/non-finite values, and values outside the supported
  magnitude range. Attribution and the MIT notice are included in
  `THIRD_PARTY_NOTICES_AZUREVM.txt`.

## Already present in LightSec

- Per-prototype opcode maps and shuffled instruction layouts.
- Deferred/lazy instruction blocks and lazy constant decoding.
- Encoded and masked VM payloads, block integrity digests, and runtime
  validation before instruction dispatch.
- Serialized-IR validation, prototype relationship checks, and bounded loader
  allocation/count limits.
- Control-flow flattening, opaque VM predicates, and dead-code injection.
- Runtime primitive/capability checks and the 100-record integrity layer.

These features overlap with useful patterns in the supplied AZT and
Eatfuscator projects; duplicating them would add complexity without a clear
security gain.

## Deliberately not imported

- **AZT RC4 layers:** RC4 is obsolete and should not be treated as modern
  authenticated encryption. A checksum whose verifier and key ship in the
  same client payload is not a cryptographic signature.
- **Eatfuscator loader traps and bulk decoys:** these add size, startup work,
  and false-positive/compatibility risk without providing a reliable trust
  boundary. Its instruction-flow ideas overlap with LightSec's existing
  block layout and dispatch protections.
- **Azure whole-payload retries:** replaying user code after runtime errors can
  repeat external side effects. LightSec keeps user-code replay out of the
  default protection path.

## Security boundary

No client-side obfuscator can guarantee secrecy or prevent a determined
runtime owner from inspecting executing code. Keep credentials and sensitive
authorization decisions server-side. Validate output in the target Luau
runtime and run the full regression suite before production use.
