from poker_hands.card import Card, Rank, Suit
from poker_hands.hand import Hand
from poker_hands.model import HandCategory
from poker_hands.ranker import rank_hand


def test_game_be_001_4_s1_key_is_sorted_descending():
    """GAME-BE-001.4-S1: Key is sorted descending"""
    # GIVEN a Hand built directly (no parser) with 2H 3D 5S 9C KD
    hand = Hand(
        "Black",
        [
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.THREE, Suit.DIAMONDS),
            Card(Rank.FIVE, Suit.SPADES),
            Card(Rank.NINE, Suit.CLUBS),
            Card(Rank.KING, Suit.DIAMONDS),
        ],
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is HIGH_CARD and the tiebreaker key is
    # (13, 9, 5, 3, 2)
    assert ranked.category == HandCategory.HIGH_CARD
    assert ranked.tiebreaker_key == (13, 9, 5, 3, 2)
