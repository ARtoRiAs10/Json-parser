# Changelog

## 1.1.0
- Fixed four JSON-spec deviations in the vendored parser (exponents, empty arrays, object trailing commas, leading zeros) — each with a minimal commented patch in `json_parser/ds.h` and a regression test.
- Removed committed `main.exe`; Makefile gains `san` (ASan/UBSan) target; Dockerfile (gcc build → slim runtime, non-root).
- Tests: 22 (oracle round-trips vs Python `json`, invalid-input clean failures, deep-nesting, file/stdin parity, BDD CLI scenarios). Bench vs Python stdlib: 841.2 vs 55.5 ms on 1.73 MB (honest: vendored impl is throughput-losing, correctness-first).

## 1.0.0
- Pre-existing C parser + vendored `ds.h` (parse/pretty-print from file or stdin, positioned errors).
