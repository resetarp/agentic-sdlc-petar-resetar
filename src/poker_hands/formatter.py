"""Turn a Result into the kata's exact wording (Ch 3.3, TD-3).

The formatter is the only place that turns ranks into text. Face cards
are spelled out; every other rank displays as its integer value (Ten
as 10).
"""

from poker_hands.card import Rank
from poker_hands.model import HandCategory, Result

_RANK_NAMES = {
    Rank.JACK: "Jack",
    Rank.QUEEN: "Queen",
    Rank.KING: "King",
    Rank.ACE: "Ace",
}

_CATEGORY_NAMES = {
    HandCategory.HIGH_CARD: "high card",
}


def _rank_name(rank: Rank) -> str:
    return _RANK_NAMES.get(rank, str(int(rank)))


def _format_ranks(ranks: tuple[Rank, ...]) -> str:
    return " and ".join(_rank_name(r) for r in ranks)


def format_result(result: Result) -> str:
    """Format a Result in the kata's exact wording."""
    if result.is_tie:
        return "Tie."

    category = _CATEGORY_NAMES[result.category]
    text = f"{result.winner} wins. - with {category}: {_format_ranks(result.reason)}"
    if result.kicker is not None:
        text += f", high card: {_rank_name(result.kicker)}"
    return text
