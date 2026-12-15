import json

import pytest
from conftest import run_parser

VALID = [
    '{"a": 1, "b": [true, null, "x"], "c": {"d": 2.5}}',
    "[1, 2, 3]",
    '"just a string"',
    "42",
    "-17.5e3",
    '{"empty_obj": {}, "empty_arr": [], "empty_str": ""}',
    '{"unicode": "caf\u00e9"}',
    '[[[[1]]], {"deep": [true]}]',
]

INVALID = [
    '{"bad":}',
    "not json",
    '{"a": 1,}',          # trailing comma
    "[1,]",                # trailing comma in array
    "[1, 2",
    "{'single': 'quotes'}",
    '{"a": 01}',           # leading zero
    "",
    '{"a" 1}',             # missing colon
]


def _semantic_equal(a, b):
    if isinstance(a, float) and isinstance(b, (int, float)):
        return abs(a - float(b)) < 1e-9
    if isinstance(a, list): return len(a) == len(b) and all(_semantic_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, dict): return a.keys() == b.keys() and all(_semantic_equal(a[k], b[k]) for k in a)
    return a == b


@pytest.mark.parametrize("text", VALID)
def test_round_trip_matches_python_oracle(binary, text):
    r = run_parser(binary, text=text)
    assert r.returncode == 0, r.stderr
    assert _semantic_equal(json.loads(r.stdout), json.loads(text))


@pytest.mark.parametrize("text", INVALID)
def test_invalid_inputs_fail_cleanly(binary, text):
    r = run_parser(binary, text=text)
    assert r.returncode != 0
    assert r.returncode in (1, -1, 255)  # clean error exit, never a crash signal


def test_file_argument_and_stdin_agree(binary, tmp_path):
    doc = '{"via": "file"}'
    p = tmp_path / "doc.json"; p.write_text(doc)
    by_file = run_parser(binary, path=p)
    by_stdin = run_parser(binary, text=doc)
    assert by_file.returncode == by_stdin.returncode == 0
    assert json.loads(by_file.stdout) == json.loads(by_stdin.stdout)


def test_numbers_are_emitted_as_floats_documented_quirk(binary):
    # ds.h stores numbers as double; 1 -> 1.000000. Documented in AUDIT.md/README.
    r = run_parser(binary, text="1")
    assert json.loads(r.stdout) == 1.0


def test_deep_nesting_does_not_crash(binary):
    deep = "[" * 10000 + "]" * 10000
    r = run_parser(binary, text=deep)
    assert r.returncode in (0, 1)  # either parses or fails cleanly — never segfaults
