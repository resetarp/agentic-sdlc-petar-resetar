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
