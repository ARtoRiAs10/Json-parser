# Json-parser — C JSON parser CLI (file or stdin → pretty-printed JSON)

A small C JSON parser (lexer + recursive-descent parser over the vendored single-header `ds.h`) that reads JSON from a file argument or stdin, pretty-prints it, and exits nonzero with a positioned error (`file:line:col`-style) on malformed input.

## Quick start
```bash
make -C json_parser                                   # builds json_parser/json-c
./json_parser/json-c examples/sample.json
echo '{"a":[1,2.5,true,null]}' | ./json_parser/json-c
./json_parser/json-c examples/invalid.json; echo "exit=$?"   # 1, with error location
```

## Tests & benchmarks
```bash
python -m pytest -q        # 22 tests (needs gcc + make)
python benchmarks/bench.py
make -C json_parser san && ./json_parser/json-c-san examples/sample.json
```

## Benchmark results (measured, honest — [BENCHMARKS.md](BENCHMARKS.md))
| Implementation (1.73 MB doc, parse+dump) | Time |
|---|---|
| Python stdlib `json` | 55.5 ms |
| This C parser | 841.2 ms (**15.2× slower** — correctness-first vendored impl, documented not hidden) |

Correctness fixes shipped this pass (each test-pinned): **exponents** (`1e3`, `-17.5e3`) now parse · **empty arrays** (`[]`, `{"a":[]}`) now parse · **trailing commas** in objects now rejected · **leading zeros** (`01`) now rejected.

## What improved — X improved Y by doing Z
| X (before) | Improved Y (after) | By doing Z |
|---|---|---|
| Committed Windows `main.exe`, ad-hoc Makefile | Reproducible source builds | Removed binary, real Makefile (`all/san/test/clean`), Docker build, CI |
| Exponents/empty-arrays rejected; trailing commas + leading zeros silently accepted | Spec-correct acceptance/rejection | Four minimal commented patches in the number lexer + array/map parsers, each regression-tested against Python's `json` oracle |
| No tests | **22 tests** (oracle round-trips, invalid-input clean exits, 10k-deep nesting, BDD) + ASan/UBSan smoke |
| Unknown performance | Measured + owned | Bench script in repo: 841.2 vs 55.5 ms — documented optimisation debt instead of a claim |

Known quirk: numbers are stored as doubles and printed `1.000000` (vendored `ds.h` behaviour, documented).

## Architecture
```mermaid
flowchart LR
  CLI["main.c<br/>args · file/stdin · dump · exit codes"] --> DS["ds.h (vendored + LOCAL FIX patches)<br/>lexer → parser → json_object tree"]
  TEST["pytest oracle suite"] --> CLI
```
**Provenance:** `ds.h` is a vendored single-header library (credited in its header to github.com/alexjercan/pdf-parser-c); local patches are marked `LOCAL FIX`. See [AUDIT.md](AUDIT.md) before redistributing it.

## Deployment
Containerised CLI: `docker build -t json-parser .` → `docker run -i json-parser < file.json` (non-root, slim runtime). Otherwise `make` + drop the binary anywhere. No server, no config, no secrets.

## Docs & license
[AUDIT.md](AUDIT.md) · [BENCHMARKS.md](BENCHMARKS.md) · [SECURITY.md](SECURITY.md) (OWASP + parser hardening) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CHANGELOG.md](CHANGELOG.md)
License: **GPL-3.0-or-later** for this repo's code (see [LICENSE](LICENSE); vendored `ds.h` provenance in AUDIT.md).
