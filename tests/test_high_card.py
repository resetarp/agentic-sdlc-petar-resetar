"""Step definitions for tests/features/high_card.feature (GAME-STORY-001)."""

import os
import subprocess
import sys
from pathlib import Path

from pytest_bdd import given, parsers, scenario, then, when

FEATURE = "features/high_card.feature"
SRC = Path(__file__).resolve().parent.parent / "src"


@scenario(FEATURE, "GAME-STORY-001-S1 Higher top card wins")
def test_game_story_001_s1_higher_top_card_wins():
    """GAME-STORY-001-S1: Higher top card wins (kata sample 1)"""


@scenario(FEATURE, "GAME-STORY-001-S2 Equal top card decided by the next card")
def test_game_story_001_s2_equal_top_card_decided_by_next_card():
    """GAME-STORY-001-S2: Equal top card, decided by the next card (kata sample 3)"""


@scenario(FEATURE, "GAME-STORY-001-S3 Same ranks in both hands is a tie")
def test_game_story_001_s3_same_ranks_in_both_hands_is_a_tie():
    """GAME-STORY-001-S3: Same ranks in both hands is a tie (kata sample 4)"""


@scenario(FEATURE, "GAME-STORY-001-S4 Decided by the lowest card")
def test_game_story_001_s4_decided_by_the_lowest_card():
    """GAME-STORY-001-S4: Decided by the lowest card"""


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
