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


@then("no verdict is printed")
def no_verdict(result):
    # THEN no line on stdout is a verdict
    assert not any(
        "wins." in line or "Tie." in line for line in result.stdout.splitlines()
    )


@then("stdout contains exactly one line")
def one_line(result):
    # THEN the program printed a single line
    assert len(result.stdout.splitlines()) == 1


@then(parsers.parse('it starts with "{prefix}"'))
def starts_with(result, prefix):
    # THEN that line begins with the expected text
    assert result.stdout.startswith(prefix)


@then(parsers.parse('it contains "{text}"'))
def contains(result, text):
    # THEN that line names the expected token, card or player
    assert text in result.stdout


@when(parsers.parse('the lines "{lines}" are sent on stdin'), target_fixture="result")
def send_lines(program, lines):
    # WHEN several input lines, separated by "|", are piped to the program
    return send_line(program, "\n".join(lines.split("|")))


@then(parsers.parse('stdout holds the lines "{lines}"'))
def stdout_lines(result, lines):
    # THEN stdout holds exactly these lines, separated by "|", in order
    assert result.stdout.splitlines() == lines.split("|")


@then(parsers.parse("stdout holds {count:d} lines"))
def line_count(result, count):
    # THEN stdout holds exactly this many lines
    assert len(result.stdout.splitlines()) == count


@then(parsers.parse('line {number:d} is "{text}"'))
def line_is(result, number, text):
    # THEN the numbered stdout line (1-based) is exactly the text
    assert result.stdout.splitlines()[number - 1] == text


@then(parsers.parse('line {number:d} starts with "{prefix}"'))
def line_starts_with(result, number, prefix):
    # THEN the numbered stdout line (1-based) begins with the prefix
    assert result.stdout.splitlines()[number - 1].startswith(prefix)


@then(parsers.parse('line {number:d} contains "{text}"'))
def line_contains(result, number, text):
    # THEN the numbered stdout line (1-based) contains the text
    assert text in result.stdout.splitlines()[number - 1]


@then("the program ends after reading all input")
def program_ended(result):
    # THEN the process finished on its own (it did not time out waiting)
    assert result.returncode is not None


@then(parsers.parse('neither stdout nor stderr contains "{text}"'))
def no_text_anywhere(result, text):
    # THEN the text appears in neither output stream
    assert text not in result.stdout
    assert text not in result.stderr


@then(parsers.parse("the process exits with status {status:d}"))
def exit_status(result, status):
    # THEN the process exit status is the expected one
    assert result.returncode == status
