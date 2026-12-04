"""Step definitions for tests/features/malformed_input.feature (INPUT-STORY-001).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the
INPUT-STORY-001 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/malformed_input.feature"


@scenario(FEATURE, "INPUT-STORY-001-S1 Too few cards (Ch 6.3)")
def test_input_story_001_s1_too_few_cards_ch_6_3():
    """INPUT-STORY-001-S1: Too few cards (Ch 6.3)"""


@scenario(FEATURE, "INPUT-STORY-001-S2 Too many cards")
def test_input_story_001_s2_too_many_cards():
    """INPUT-STORY-001-S2: Too many cards"""


@scenario(FEATURE, "INPUT-STORY-001-S3 Ten written as 10 instead of T")
def test_input_story_001_s3_ten_written_as_10_instead_of_t():
    """INPUT-STORY-001-S3: Ten written as 10 instead of T"""


@scenario(FEATURE, "INPUT-STORY-001-S4 Unknown suit")
def test_input_story_001_s4_unknown_suit():
    """INPUT-STORY-001-S4: Unknown suit"""


@scenario(FEATURE, "INPUT-STORY-001-S5 Duplicate card within one hand")
def test_input_story_001_s5_duplicate_card_within_one_hand():
    """INPUT-STORY-001-S5: Duplicate card within one hand"""


@scenario(FEATURE, "INPUT-STORY-001-S6 Same card in both hands")
def test_input_story_001_s6_same_card_in_both_hands():
    """INPUT-STORY-001-S6: Same card in both hands"""


@scenario(FEATURE, "INPUT-STORY-001-S7 Line with only one hand")
def test_input_story_001_s7_line_with_only_one_hand():
    """INPUT-STORY-001-S7: Line with only one hand"""


@scenario(FEATURE, "INPUT-STORY-001-S8 Both hands with the same player name")
def test_input_story_001_s8_both_hands_with_the_same_player_name():
    """INPUT-STORY-001-S8: Both hands with the same player name"""


@scenario(
    FEATURE, "INPUT-STORY-001-S9 Unreadable line is quoted without its line ending"
)
def test_input_story_001_s9_unreadable_line_is_quoted_without_its_line_ending():
    """INPUT-STORY-001-S9: Unreadable line is quoted without its line ending"""
