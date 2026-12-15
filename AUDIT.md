# AUDIT — Json-parser (SKILL.md Phase 0; Module G: CLI/library)

Detected: **C CLI JSON parser** (evidence: `json_parser/main.c` + vendored single-header `ds.h`, Makefile). It already parsed/pretty-printed JSON from file or stdin with positioned errors — the most substantial pre-existing code of this batch. The pass below hardens it without rewriting the vendored library wholesale.

## Findings (all reproduced, then fixed or documented)
- **P1 Committed Windows binary** `main.exe` in git → removed (`git rm`), `*.exe` gitignored; builds are from source via Makefile/Docker.
- **P1 Spec deviations in vendored lexer/parser** (found by new oracle tests vs Python `json`): exponents unsupported, empty arrays rejected, trailing commas in objects silently accepted, leading zeros accepted. Fixed with four minimal, commented `LOCAL FIX` patches in `ds.h` (number lexer exponent+leading-zero, empty-array `]` consumption, map trailing-comma rejection) — each pinned by a test. Array trailing commas were already rejected.
- **P2 Numbers are doubles**: output `1.000000` (ds.h stores numbers as double). Documented quirk in README; round-trip tests compare semantically with float tolerance.
- **P2 Vendored warnings / UBSan note**: `-Wno-unused-variable -Wno-missing-braces` scoped to the vendored header in the Makefile (our code stays -Wall -Wextra); ASan/UBSan build runs clean on samples except one non-fatal vendored runtime note (ds.h:1029).
- **P2 Licence provenance**: `ds.h` header credits github.com/alexjercan/pdf-parser-c without an in-file licence notice. Kept attribution, did not re-grant rights over the vendored file; this repo's own glue/tests/Makefile are GPL-3.0. Review upstream licence before redistributing ds.h commercially.
- **Performance**: 15.2× slower than Python stdlib on 1.73 MB (BENCHMARKS.md) — correctness-first vendored impl; optimisation is future work, not claimed here.

Gates: gcc build ✓ | pytest 22 ✓ (round-trip oracle + invalid + deep-nesting + BDD) | ASan smoke ✓ | bench ✓
