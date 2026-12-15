# Contributing

```bash
make -C json_parser            # build json-c
make -C json_parser san test   # ASan build + smoke
python -m pytest -q            # 22 tests (needs gcc/make)
python benchmarks/bench.py
./json_parser/json-c examples/sample.json
```

Rules: patch `ds.h` minimally with a `LOCAL FIX` comment + a regression test per fix; never commit binaries. GPL-3.0 for this repo's code (see AUDIT.md re vendored ds.h). 
