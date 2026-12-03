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
    HandCategory.TWO_PAIRS: "two pairs",
    HandCategory.THREE_OF_A_KIND: "three of a kind",
    HandCategory.FULL_HOUSE: "full house",
    HandCategory.FOUR_OF_A_KIND: "four of a kind",
    HandCategory.STRAIGHT: "straight",
    HandCategory.FLUSH: "flush",
    HandCategory.STRAIGHT_FLUSH: "straight flush",
    HandCategory.ROYAL_FLUSH: "royal flush",
}

_CATEGORY_REASON_JOINERS = {
    HandCategory.TWO_PAIRS: " and ",
    HandCategory.FULL_HOUSE: " over ",
}


def _rank_name(rank: Rank) -> str:
    return _RANK_NAMES.get(rank, str(int(rank)))


def format_result(result: Result) -> str:
    """Format a Result in the kata's exact wording."""
    if result.is_tie:
        return "Tie."

    category = _CATEGORY_NAMES[result.category]
    if not result.reason:
        # Royal Flush: no reason, so no colon after the category
        # (ADR-004).
        return f"{result.winner} wins. - with {category}"
    joiner = _CATEGORY_REASON_JOINERS.get(result.category)
    if joiner is not None:
        reason_text = joiner.join(_rank_name(r) for r in result.reason)
    else:
        reason_text = _rank_name(result.reason[0])
    verdict = f"{result.winner} wins. - with {category}: {reason_text}"
    if result.kicker is not None:
        verdict += f", high card: {_rank_name(result.kicker)}"
    return verdict
