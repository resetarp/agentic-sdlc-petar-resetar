"""Step definitions for tests/features/error_recovery.feature (INPUT-STORY-002).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the
INPUT-STORY-002 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/error_recovery.feature"


@scenario(FEATURE, "INPUT-STORY-002-S1 Bad line between two good lines")
def test_input_story_002_s1_bad_line_between_two_good_lines():
    """INPUT-STORY-002-S1: Bad line between two good lines"""
