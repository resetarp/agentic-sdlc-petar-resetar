"""Shared pytest-bdd step definitions used by all acceptance feature files.

Placing steps here makes them available to every test module under tests/
without any explicit import (pytest loads conftest.py automatically).
"""

import os
import subprocess
import sys
from pathlib import Path

from pytest_bdd import given, parsers, then, when

SRC = Path(__file__).resolve().parent.parent / "src"


@given(
    parsers.parse('the program is started with "{command}"'),
    target_fixture="program",
)
def program(command):
    # GIVEN the CLI module, run with the interpreter that runs the tests
    return [sys.executable, *command.split()[1:]]


@when(parsers.parse('the line "{line}" is sent on stdin'), target_fixture="result")
def send_line(program, line):
    # WHEN the input line is piped to the program
    return subprocess.run(
        program,
        input=line + "\n",
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONPATH": str(SRC)},
        timeout=5,
        check=False,
    )


@then(parsers.parse('stdout contains exactly "{expected}"'))
def stdout_is(result, expected):
    # THEN the program prints exactly the expected verdict
    assert result.stdout.strip() == expected
