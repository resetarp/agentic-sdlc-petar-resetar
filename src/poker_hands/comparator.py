"""Compare two ranked hands and explain the verdict (Ch 5.3, ADR-002).

The reason is the winner's primary ranks (from the ranker's
PRIMARY_RANKS table); when the first difference falls after them, the
deciding rank there is carried as the kicker. When the categories
differ, the higher category wins and the reason is the winner's
primary ranks (or highest card for a 0-primary category).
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


def _primary_reason(winner: RankedHand, diff: int, primary: int) -> tuple[Rank, ...]:
    """Build the reason: primary ranks, or the rank at diff for
    categories with 0 primary ranks (every card is a kicker)."""
    if primary:
        return tuple(Rank(value) for value in winner.tiebreaker_key[:primary])
    if not winner.tiebreaker_key:
        # Royal Flush: an empty key, so there is no reason (ADR-004).
        return ()
    return (Rank(winner.tiebreaker_key[diff]),)


def compare(black: RankedHand, white: RankedHand) -> Result:
    """Return the Result naming the winner and the deciding rank(s)."""
    if black.category != white.category:
        # Categories differ: the higher category wins on category
        # alone; the reason is the winner's primary ranks (or the
        # winner's highest card for a 0-primary category).
        winner = black if black.category > white.category else white
        primary = PRIMARY_RANKS[winner.category]
        reason = _primary_reason(winner, 0, primary)
        return Result(winner.player, winner.category, reason, None)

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
    reason = _primary_reason(winner, diff, primary)
    kicker = None
    if primary and diff >= primary:
        # The first difference falls after the primary ranks: the
        # deciding rank there is the kicker.
        kicker = Rank(winner.tiebreaker_key[diff])
    return Result(
        winner.player,
        winner.category,
        reason,
        kicker,
    )
