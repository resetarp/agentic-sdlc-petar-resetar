"""Compare two ranked hands and explain the verdict (Ch 5.3, ADR-002).

Coverage note: only the equal-category (High Card) path exists today.
The category-difference path and the primary-rank/kicker machinery
are added by GAME-STORY-002 (GAME-BE-002.4), together with their tests.
"""

from poker_hands.card import Rank
from poker_hands.model import RankedHand, Result


def compare(black: RankedHand, white: RankedHand) -> Result:
    """Return the Result naming the winner and the deciding rank(s)."""
    if black.tiebreaker_key == white.tiebreaker_key:
        return Result(None, black.category, (), None)

    winner = black if black.tiebreaker_key > white.tiebreaker_key else white
    diff = _first_difference(black.tiebreaker_key, white.tiebreaker_key)
    return Result(
        winner.player,
        winner.category,
        (Rank(winner.tiebreaker_key[diff]),),
        None,
    )


def _first_difference(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    for i, (x, y) in enumerate(zip(a, b, strict=False)):
        if x != y:
            return i
    raise ValueError("keys are equal")
