# Security & OWASP checklist

Report via GitHub Security Advisories.

| OWASP 2021 | Control |
|---|---|
| A03 Injection / parser attacks | Input is data-only (no eval anywhere). Malformed JSON exits 1 with positioned errors; 10k-deep nesting fails cleanly (regression-tested) instead of segfaulting. Treat input size as untrusted: the CLI reads whole files/stdin into memory — put OS/container limits around it for hostile input. |
| A05 Misconfiguration | No config/secrets/network. Docker image runs as non-root `app` user. |
| A06 Components | C code is vendored & now locally patched (see AUDIT.md) — review `git log -p json_parser/ds.h` for exactly what changed vs upstream. Python harness deps are current + Dependabot. |
| A08 Integrity (supply chain) | Removed committed `.exe` (opaque binary in git is a classic supply-chain smell); everything builds from source in CI. |
| Memory safety | ASan+UBSan CI smoke on valid/invalid docs; one known non-fatal UBSan note in vendored code documented in AUDIT.md. |
