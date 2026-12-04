"""Step definitions for tests/features/sets_of_ranks.feature (GAME-STORY-003).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the
GAME-STORY-003 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/sets_of_ranks.feature"


@scenario(FEATURE, "GAME-STORY-003-S1 Full House beats Flush")
def test_game_story_003_s1_full_house_beats_flush():
    """GAME-STORY-003-S1: Full House beats Flush (kata sample 2)"""


@scenario(FEATURE, "GAME-STORY-003-S2 Three of a Kind beats Two Pairs")
def test_game_story_003_s2_three_of_a_kind_beats_two_pairs():
    """GAME-STORY-003-S2: Three of a Kind beats Two Pairs"""


@scenario(FEATURE, "GAME-STORY-003-S3 Four of a Kind beats Full House")
def test_game_story_003_s3_four_of_a_kind_beats_full_house():
    """GAME-STORY-003-S3: Four of a Kind beats Full House"""


@scenario(FEATURE, "GAME-STORY-003-S4 Higher three-rank decides between Full Houses")
def test_game_story_003_s4_higher_three_rank_decides_between_full_houses():
    """GAME-STORY-003-S4: Higher three-rank decides between Full Houses"""


@scenario(
    FEATURE, "GAME-STORY-003-S5 Higher three-rank decides between Three of a Kind hands"
)
def test_game_story_003_s5_higher_three_rank_decides_between_three_of_a_kind_hands():
    """GAME-STORY-003-S5: Higher three-rank decides between Three of a Kind hands"""


@scenario(
    FEATURE,
    "GAME-STORY-003-S6 Higher quad rank decides between Four of a Kind hands",
)
def test_game_story_003_s6_higher_quad_rank_decides_between_four_of_a_kind_hands():
    """GAME-STORY-003-S6: Higher quad rank decides between Four of a Kind hands"""
