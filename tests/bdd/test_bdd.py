"""BDD scenarios mirroring tests/bdd/json_parser.feature."""
import json

import pytest
from conftest import run_parser
from pytest_bdd import given, parsers, scenario, then, when


@pytest.fixture()
def state(binary):
    return {"binary": binary}


@scenario("json_parser.feature", "Valid JSON is pretty-printed")
def test_valid(): pass


@scenario("json_parser.feature", "Invalid JSON fails cleanly")
def test_invalid(): pass


@given(parsers.parse("the input {text}"))
def given_input(state, text):
    state["text"] = text


@when("I run the parser")
def when_run(state):
    state["result"] = run_parser(state["binary"], text=state["text"])


@then("the output parses to the same value")
def then_same(state):
    assert json.loads(state["result"].stdout) == json.loads(state["text"])


@then("the exit code is nonzero")
def then_nonzero(state):
    assert state["result"].returncode != 0
