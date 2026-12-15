"""Benchmarks — C parser (parse + pretty-dump) vs Python stdlib json (load + dump).
Run: python benchmarks/bench.py   (builds json_parser/json-c first if needed)."""
import json
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "json_parser" / "json-c"
if not BIN.exists():
    subprocess.run(["make", "-C", str(ROOT / "json_parser"), "json-c"], check=True, capture_output=True)

doc = {"items": [{"id": i, "name": f"item-{i}", "price": i * 1.25, "tags": ["a", "b"], "ok": i % 2 == 0} for i in range(20000)]}
text = json.dumps(doc)
print(f"document: {len(text)/1e6:.2f} MB, {len(doc['items'])} items")
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
    fh.write(text); path = fh.name

for label, fn in [
    ("C parser (parse+dump)", lambda: subprocess.run([str(BIN), path], capture_output=True, check=True)),
    ("Python json (load+dump)", lambda: json.dumps(json.loads(Path(path).read_text()))),
]:
    runs = 5
    t0 = time.perf_counter()
    for _ in range(runs): fn()
    dt = (time.perf_counter() - t0) / runs
    print(f"{label}: {dt*1000:.1f} ms/run")
