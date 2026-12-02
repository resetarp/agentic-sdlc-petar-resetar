"""Turn a Result into the kata's exact wording (Ch 3.3, TD-3).

The formatter is the only place that turns ranks into text. Face cards
are spelled out; every other rank displays as its integer value (Ten
as 10).
"""

from poker_hands.card import Rank
from poker_hands.comparator import Result
from poker_hands.ranker import HandCategory

_RANK_NAMES = {
    Rank.JACK: "Jack",
    Rank.QUEEN: "Queen",
    Rank.KING: "King",
    Rank.ACE: "Ace",
}

_CATEGORY_NAMES = {
    HandCategory.HIGH_CARD: "high card",
    HandCategory.PAIR: "pair",
}


def _rank_name(rank: Rank) -> str:
    return _RANK_NAMES.get(rank, str(int(rank)))


def format_result(result: Result) -> str:
    """Format a Result in the kata's exact wording."""
    if result.is_tie:
        return "Tie."

    category = _CATEGORY_NAMES[result.category]
    verdict = f"{result.winner} wins. - with {category}: {_rank_name(result.reason[0])}"
    if result.kicker is not None:
        verdict += f", high card: {_rank_name(result.kicker)}"
    return verdict
