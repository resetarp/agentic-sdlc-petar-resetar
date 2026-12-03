"""Classify a Hand and build its tiebreaker key (Ch 5.3, Ch 4.4)."""

import dataclasses
from enum import IntEnum

from poker_hands.hand import Hand


class HandCategory(IntEnum):
    HIGH_CARD = 1
    PAIR = 2
    TWO_PAIRS = 3
    THREE_OF_A_KIND = 4
    STRAIGHT = 5
    FLUSH = 6
    FULL_HOUSE = 7
    FOUR_OF_A_KIND = 8
    STRAIGHT_FLUSH = 9
    ROYAL_FLUSH = 10


#: How many primary ranks start each category's tiebreaker key (Ch 4.4).
#: The comparator reads this to tell a primary rank from a kicker;
#: higher categories are added by the stories that classify them.
PRIMARY_RANKS: dict[HandCategory, int] = {
    HandCategory.HIGH_CARD: 0,
    HandCategory.PAIR: 1,
    HandCategory.TWO_PAIRS: 2,
    HandCategory.THREE_OF_A_KIND: 1,
    HandCategory.FULL_HOUSE: 2,
    HandCategory.FLUSH: 0,
    HandCategory.STRAIGHT: 1,
    HandCategory.FOUR_OF_A_KIND: 1,
    HandCategory.STRAIGHT_FLUSH: 1,
    HandCategory.ROYAL_FLUSH: 0,
}


@dataclasses.dataclass(frozen=True)
class RankedHand:
    player: str
    category: HandCategory
    tiebreaker_key: tuple[int, ...]


def rank_hand(hand: Hand) -> RankedHand:
    """Return the hand's category and tiebreaker key.

    High Card: every card is a kicker, so the key is the five ranks in
    descending order.
    """
    ranks = sorted((int(card.rank) for card in hand.cards), reverse=True)
    quad_ranks = sorted(
        {rank for rank in ranks if ranks.count(rank) == 4}, reverse=True
    )
    triple_ranks = sorted(
        {rank for rank in ranks if ranks.count(rank) == 3}, reverse=True
    )
    pair_ranks = sorted(
        {rank for rank in ranks if ranks.count(rank) == 2}, reverse=True
    )
    if quad_ranks:
        quad = quad_ranks[0]
        return RankedHand(
            hand.player,
            HandCategory.FOUR_OF_A_KIND,
            (quad,),
        )
    if triple_ranks and pair_ranks:
        three = triple_ranks[0]
        pair = pair_ranks[0]
        return RankedHand(
            hand.player,
            HandCategory.FULL_HOUSE,
            (three, pair),
        )
    if triple_ranks:
        three = triple_ranks[0]
        return RankedHand(
            hand.player,
            HandCategory.THREE_OF_A_KIND,
            (three,),
        )
    if len(pair_ranks) == 1:
        pair = pair_ranks[0]
        kickers = [rank for rank in ranks if rank != pair]
        return RankedHand(
            hand.player,
            HandCategory.PAIR,
            (pair, *kickers),
        )
    if len(pair_ranks) == 2:
        high, low = pair_ranks
        kicker = next(rank for rank in ranks if rank != high and rank != low)
        return RankedHand(
            hand.player,
            HandCategory.TWO_PAIRS,
            (high, low, kicker),
        )
    suited = len({card.suit for card in hand.cards}) == 1
    if not pair_ranks and ranks == [14, 5, 4, 3, 2]:
        # The wheel: A-2-3-4-5, with the Ace counted as 1 (ADR-006);
        # of one suit it is the lowest Straight Flush.
        return RankedHand(
            hand.player,
            HandCategory.STRAIGHT_FLUSH if suited else HandCategory.STRAIGHT,
            (5, 4, 3, 2, 1),
        )
    if not pair_ranks and all(
        ranks[i] - ranks[i + 1] == 1 for i in range(len(ranks) - 1)
    ):
        if suited and ranks[0] == 14:
            # 10-J-Q-K-A of one suit: Royal Flush, checked before
            # Straight Flush; every Royal Flush ties, so the key is
            # empty (ADR-004).
            return RankedHand(hand.player, HandCategory.ROYAL_FLUSH, ())
        if suited:
            # Same-suit consecutive ranks: Straight Flush (Ch 8.1).
            return RankedHand(
                hand.player,
                HandCategory.STRAIGHT_FLUSH,
                tuple(ranks),
            )
        return RankedHand(
            hand.player,
            HandCategory.STRAIGHT,
            tuple(ranks),
        )
    if suited:
        # Flush: all five cards share a suit (Ch 8.1, FLUSH = 6); the
        # key is the five ranks descending, same structure as High Card.
        # A suited straight is caught by the straight checks above
        # (straight flush is GAME-STORY-005, not classified here).
        return RankedHand(hand.player, HandCategory.FLUSH, tuple(ranks))
    return RankedHand(hand.player, HandCategory.HIGH_CARD, tuple(ranks))
