import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "json_parser" / "json-c"


@pytest.fixture(scope="session")
def binary():
    subprocess.run(["make", "-C", str(ROOT / "json_parser"), "json-c"], check=True, capture_output=True)
    assert BIN.exists()
    return BIN


def run_parser(binary, text=None, path=None):
    if path:
        return subprocess.run([str(binary), str(path)], capture_output=True, text=True, timeout=30, check=False)
    return subprocess.run([str(binary)], input=text, capture_output=True, text=True, timeout=30, check=False)
