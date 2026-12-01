"""Classify a Hand and build its tiebreaker key (Ch 5.3, Ch 4.4)."""

from poker_hands.hand import Hand
from poker_hands.model import HandCategory, RankedHand

# Number of primary ranks at the start of each category's tiebreaker
# key (Ch 4.4). Higher categories are added by the stories that
# classify them.
primary_ranks: dict[HandCategory, int] = {
    HandCategory.HIGH_CARD: 0,
}


def rank_hand(hand: Hand) -> RankedHand:
    """Return the hand's category and tiebreaker key.

    High Card: every card is a kicker, so the key is the five ranks in
    descending order.
    """
    ranks = sorted((int(card.rank) for card in hand.cards), reverse=True)
    return RankedHand(hand.player, HandCategory.HIGH_CARD, tuple(ranks))
