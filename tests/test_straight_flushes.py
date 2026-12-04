"""Step definitions for tests/features/straight_flushes.feature (GAME-STORY-005).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the
GAME-STORY-005 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/straight_flushes.feature"


@scenario(FEATURE, "GAME-STORY-005-S1 Straight Flush beats Flush")
def test_game_story_005_s1_straight_flush_beats_flush():
    """GAME-STORY-005-S1: Straight Flush beats Flush"""


@scenario(FEATURE, "GAME-STORY-005-S2 Royal Flush beats Straight Flush (QS-2)")
def test_game_story_005_s2_royal_flush_beats_straight_flush_qs_2():
    """GAME-STORY-005-S2: Royal Flush beats Straight Flush (QS-2)"""


@scenario(FEATURE, "GAME-STORY-005-S3 Higher Straight Flush wins")
def test_game_story_005_s3_higher_straight_flush_wins():
    """GAME-STORY-005-S3: Higher Straight Flush wins"""


@scenario(FEATURE, "GAME-STORY-005-S4 Two Royal Flushes are a tie (QS-3)")
def test_game_story_005_s4_two_royal_flushes_are_a_tie_qs_3():
    """GAME-STORY-005-S4: Two Royal Flushes are a tie (QS-3)"""


@scenario(FEATURE, "GAME-STORY-005-S5 Two equal Straight Flushes are a tie (QS-3)")
def test_game_story_005_s5_two_equal_straight_flushes_are_a_tie_qs_3():
    """GAME-STORY-005-S5: Two equal Straight Flushes are a tie (QS-3)"""


@scenario(FEATURE, "GAME-STORY-005-S6 Suited wheel beats Four of a Kind")
def test_game_story_005_s6_suited_wheel_beats_four_of_a_kind():
    """GAME-STORY-005-S6: Suited wheel beats Four of a Kind"""


@scenario(FEATURE, "GAME-STORY-005-S7 Suited wheel is the lowest Straight Flush")
def test_game_story_005_s7_suited_wheel_is_the_lowest_straight_flush():
    """GAME-STORY-005-S7: Suited wheel is the lowest Straight Flush"""
