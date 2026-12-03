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


@scenario(FEATURE, "INPUT-STORY-002-S2 Several bad lines in a row")
def test_input_story_002_s2_several_bad_lines_in_a_row():
    """INPUT-STORY-002-S2: Several bad lines in a row"""


@scenario(FEATURE, "INPUT-STORY-002-S3 Bad last line")
def test_input_story_002_s3_bad_last_line():
    """INPUT-STORY-002-S3: Bad last line"""


@scenario(FEATURE, "INPUT-STORY-002-S4 No stack trace for bad input")
def test_input_story_002_s4_no_stack_trace_for_bad_input():
    """INPUT-STORY-002-S4: No stack trace for bad input"""


@scenario(FEATURE, "INPUT-STORY-002-S5 Blank lines are skipped")
def test_input_story_002_s5_blank_lines_are_skipped():
    """INPUT-STORY-002-S5: Blank lines are skipped"""


@scenario(FEATURE, "INPUT-STORY-002-S6 Exit status is 0 even when a line had an error")
def test_input_story_002_s6_exit_status_is_0_even_when_a_line_had_an_error():
    """INPUT-STORY-002-S6: Exit status is 0 even when a line had an error"""
