"""Compare two ranked hands and explain the verdict (Ch 5.3, ADR-002).

The comparator holds no poker rules of its own: it reads the number of
primary ranks that start each category's tiebreaker key from the
ranker's primary-rank table (Ch 4.4).
"""

from poker_hands.card import Rank
from poker_hands.model import RankedHand, Result
from poker_hands.ranker import primary_ranks


def compare(black: RankedHand, white: RankedHand) -> Result:
    """Return the Result naming the winner and the deciding rank(s)."""
    if black.category != white.category:
        winner = black if black.category > white.category else white
        return Result(
            winner.player,
            winner.category,
            _reason(winner, diff=0),
            None,
        )

    if black.tiebreaker_key == white.tiebreaker_key:
        return Result(None, black.category, (), None)

    winner = black if black.tiebreaker_key > white.tiebreaker_key else white
    diff = _first_difference(black.tiebreaker_key, white.tiebreaker_key)
    primary = primary_ranks[black.category]

    if primary > 0 and diff >= primary:
        # Decided by a kicker after the primary ranks.
        return Result(
            winner.player,
            winner.category,
            _reason(winner),
            Rank(winner.tiebreaker_key[diff]),
        )

    return Result(winner.player, winner.category, _reason(winner, diff), None)


def _reason(winner: RankedHand, diff: int | None = None) -> tuple[Rank, ...]:
    """The winner's primary ranks, or its rank at the first difference
    when the category has no primary ranks (High Card, Flush)."""
    primary = primary_ranks[winner.category]
    if primary > 0:
        return tuple(Rank(r) for r in winner.tiebreaker_key[:primary])
    return (Rank(winner.tiebreaker_key[diff]),)


def _first_difference(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    for i, (x, y) in enumerate(zip(a, b, strict=False)):
        if x != y:
            return i
    raise ValueError("keys are equal")
