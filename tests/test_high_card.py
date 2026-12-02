"""Step definitions for tests/features/high_card.feature (GAME-STORY-001).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the four
GAME-STORY-001 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/high_card.feature"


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
