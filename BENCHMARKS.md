# Benchmarks — Json-parser

Reproduce: `python benchmarks/bench.py` (builds the C binary, generates a 1.73 MB / 20,000-item document).

| Implementation (parse + dump) | ms/run | Relative |
|---|---|---|
| Python stdlib `json` (C-accelerated) | **55.5** | 1× (baseline) |
| This C parser (`ds.h` lexer/parser + pretty dump) | **841.2** | **15.2× slower** |

Honest interpretation: the vendored `ds.h` implementation is correctness-first
(string-slice/hashmap-heavy) and is *not* competitive with CPython's C scanner
on throughput. What this pass improved is **correctness** (below), measured by
22 oracle tests — the benchmark exists so nobody has to guess the speed story.
Optimising `ds.h`'s dump path is the documented next step (AUDIT.md).

## Correctness improvements measured by tests (before → after)
| Input | Before | After |
|---|---|---|
| `1e3`, `-17.5e3` (exponents) | rejected (ILLEGAL token at `e`) | **parses** (lexer exponent support added) |
| `[]`, `{"a":[]}` (empty arrays) | rejected ("Expected end of file but found ]") | **parses** (peeked `]` now consumed) |
| `{"a":1,}` trailing comma | silently accepted | **rejected** (exit 1) |
| `{"a":01}`, `01` leading zeros | silently accepted as 1 | **rejected** (exit 1) |
| `[1,]` trailing comma | rejected (already) | still rejected |
| 10,000-deep nesting | clean error exit 1 (no crash) | unchanged, now regression-tested |
| ASan/UBSan build on valid+invalid docs | untested | runs clean (one vendored UBSan note at ds.h:1029, non-fatal) |
