"""Step definitions for tests/features/pairs.feature (GAME-STORY-002).

Shared step definitions (given/when/then) live in conftest.py and are
loaded automatically by pytest. This file only binds the nine
GAME-STORY-002 scenarios to test functions.
"""

from pytest_bdd import scenario

FEATURE = "features/pairs.feature"


@scenario(FEATURE, "GAME-STORY-002-S1 Pair beats High Card")
def test_game_story_002_s1_pair_beats_high_card():
    """GAME-STORY-002-S1: Pair beats High Card"""


@scenario(FEATURE, "GAME-STORY-002-S2 Two Pairs beats Pair")
def test_game_story_002_s2_two_pairs_beats_pair():
    """GAME-STORY-002-S2: Two Pairs beats Pair"""


@scenario(FEATURE, "GAME-STORY-002-S3 Higher pair wins")
def test_game_story_002_s3_higher_pair_wins():
    """GAME-STORY-002-S3: Higher pair wins"""


@scenario(FEATURE, "GAME-STORY-002-S4 Same pair winner decided by kicker")
def test_game_story_002_s4_same_pair_winner_decided_by_kicker():
    """GAME-STORY-002-S4: Same pair, winner decided by kicker"""


@scenario(FEATURE, "GAME-STORY-002-S5 Higher top pair wins in Two Pairs")
def test_game_story_002_s5_higher_top_pair_wins_in_two_pairs():
    """GAME-STORY-002-S5: Higher top pair wins in Two Pairs"""


@scenario(FEATURE, "GAME-STORY-002-S6 Same two pairs winner decided by kicker")
def test_game_story_002_s6_same_two_pairs_winner_decided_by_kicker():
    """GAME-STORY-002-S6: Same two pairs, winner decided by kicker"""


@scenario(FEATURE, "GAME-STORY-002-S7 Identical Two Pairs hands are a tie")
def test_game_story_002_s7_identical_two_pairs_hands_are_a_tie():
    """GAME-STORY-002-S7: Identical Two Pairs hands are a tie"""


@scenario(FEATURE, "GAME-STORY-002-S8 Same top pair decided by the lower pair")
def test_game_story_002_s8_same_top_pair_decided_by_the_lower_pair():
    """GAME-STORY-002-S8: Same top pair decided by the lower pair"""


@scenario(FEATURE, "GAME-STORY-002-S9 Same pair decided by the last kicker")
def test_game_story_002_s9_same_pair_decided_by_the_last_kicker():
    """GAME-STORY-002-S9: Same pair decided by the last kicker"""
