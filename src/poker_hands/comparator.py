"""Compare two ranked hands and explain the verdict (Ch 5.3, ADR-002).

The reason is the winner's primary ranks (from the ranker's
PRIMARY_RANKS table); when the first difference falls after them, the
deciding rank there is carried as the kicker. The
category-difference path is added by the remaining
GAME-BE-002.4 scenarios.
"""

import dataclasses

from poker_hands.card import Rank
from poker_hands.ranker import PRIMARY_RANKS, HandCategory, RankedHand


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
    primary = PRIMARY_RANKS[winner.category]
    kicker = None
    if primary:
        # Categories with primary ranks: the reason is always the
        # winner's primary ranks; when the first difference falls
        # after them, the deciding rank there is the kicker.
        reason = tuple(Rank(value) for value in winner.tiebreaker_key[:primary])
        if diff >= primary:
            kicker = Rank(winner.tiebreaker_key[diff])
    else:
        # Categories with 0 primary ranks (High Card): every card is
        # a kicker, so the deciding rank at the first difference is
        # the reason itself.
        reason = (Rank(winner.tiebreaker_key[diff]),)
    return Result(
        winner.player,
        winner.category,
        reason,
        kicker,
    )
