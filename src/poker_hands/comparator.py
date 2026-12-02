"""Compare two ranked hands and explain the verdict (Ch 5.3, ADR-002).

Coverage note: only the equal-category (High Card) path exists today.
The category-difference path and the primary-rank/kicker machinery
are added by GAME-STORY-002 (GAME-BE-002.4), together with their tests.
"""

import dataclasses

from poker_hands.card import Rank
from poker_hands.ranker import HandCategory, RankedHand


@dataclasses.dataclass(frozen=True)
class Result:
    winner: str | None
    category: HandCategory
    reason: tuple[Rank, ...]
    kicker: Rank | None

    @property
    def is_tie(self) -> bool:
        return self.winner is None


def compare(black: RankedHand, white: RankedHand) -> Result:
    """Return the Result naming the winner and the deciding rank(s)."""
    if black.tiebreaker_key == white.tiebreaker_key:
        return Result(None, black.category, (), None)

    winner = black if black.tiebreaker_key > white.tiebreaker_key else white
    diff = next(
        i
        for i, (x, y) in enumerate(
            zip(black.tiebreaker_key, white.tiebreaker_key, strict=False)
        )
        if x != y
    )
    return Result(
        winner.player,
        winner.category,
        (Rank(winner.tiebreaker_key[diff]),),
        None,
    )
