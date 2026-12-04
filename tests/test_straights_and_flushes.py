"""Step definitions for tests/features/straights_and_flushes.feature (GAME-STORY-004).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the
GAME-STORY-004 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/straights_and_flushes.feature"


@scenario(FEATURE, "GAME-STORY-004-S1 Straight beats Three of a Kind")
def test_game_story_004_s1_straight_beats_three_of_a_kind():
    """GAME-STORY-004-S1: Straight beats Three of a Kind"""


@scenario(FEATURE, "GAME-STORY-004-S2 Flush beats Straight")
def test_game_story_004_s2_flush_beats_straight():
    """GAME-STORY-004-S2: Flush beats Straight"""


@scenario(FEATURE, "GAME-STORY-004-S3 Ace-low straight (wheel) beats a Pair")
def test_game_story_004_s3_ace_low_straight_wheel_beats_a_pair():
    """GAME-STORY-004-S3: Ace-low straight (wheel) beats a Pair"""


@scenario(
    FEATURE, "GAME-STORY-004-S4 Wheel loses to the lowest regular straight (ADR-006)"
)
def test_game_story_004_s4_wheel_loses_to_the_lowest_regular_straight_adr_006():
    """GAME-STORY-004-S4: Wheel loses to the lowest regular straight (ADR-006)"""


@scenario(FEATURE, "GAME-STORY-004-S5 Higher straight wins")
def test_game_story_004_s5_higher_straight_wins():
    """GAME-STORY-004-S5: Higher straight wins"""


@scenario(FEATURE, "GAME-STORY-004-S6 Flush decided by second card")
def test_game_story_004_s6_flush_decided_by_second_card():
    """GAME-STORY-004-S6: Flush decided by second card"""


@scenario(FEATURE, "GAME-STORY-004-S7 Two equal straights are a tie (QS-3)")
def test_game_story_004_s7_two_equal_straights_are_a_tie_qs_3():
    """GAME-STORY-004-S7: Two equal straights are a tie (QS-3)"""


@scenario(FEATURE, "GAME-STORY-004-S8 Wrap-around K-A-2-3-4 is not a straight")
def test_game_story_004_s8_wrap_around_k_a_2_3_4_is_not_a_straight():
    """GAME-STORY-004-S8: Wrap-around K-A-2-3-4 is not a straight"""


@scenario(FEATURE, "GAME-STORY-004-S9 Ace-high straight ranks Ace as the top card")
def test_game_story_004_s9_ace_high_straight_ranks_ace_as_the_top_card():
    """GAME-STORY-004-S9: Ace-high straight ranks Ace as the top card"""
