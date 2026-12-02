"""Classify a Hand and build its tiebreaker key (Ch 5.3, Ch 4.4)."""

from poker_hands.hand import Hand
from poker_hands.model import HandCategory, RankedHand


def rank_hand(hand: Hand) -> RankedHand:
    """Return the hand's category and tiebreaker key.

    High Card: every card is a kicker, so the key is the five ranks in
    descending order.
    """
    ranks = sorted((int(card.rank) for card in hand.cards), reverse=True)
    return RankedHand(hand.player, HandCategory.HIGH_CARD, tuple(ranks))
