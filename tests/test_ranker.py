from poker_hands.card import Card, Rank, Suit
from poker_hands.hand import Hand
from poker_hands.model import HandCategory
from poker_hands.ranker import rank_hand


def _hand(cards):
    return Hand("Black", cards)


def _full_ranks():
    return rank_hand(
        _hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.THREE, Suit.DIAMONDS),
                Card(Rank.FIVE, Suit.SPADES),
                Card(Rank.NINE, Suit.CLUBS),
                Card(Rank.KING, Suit.DIAMONDS),
            ]
        )
    )


def test_game_be_001_4_s1_key_is_sorted_descending():
    """GAME-BE-001.4-S1: Key is sorted descending"""
    # GIVEN a Hand built directly (no parser) with 2H 3D 5S 9C KD
    hand = _hand(
        [
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.THREE, Suit.DIAMONDS),
            Card(Rank.FIVE, Suit.SPADES),
            Card(Rank.NINE, Suit.CLUBS),
            Card(Rank.KING, Suit.DIAMONDS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is HIGH_CARD and the tiebreaker key is
    # (13, 9, 5, 3, 2)
    assert ranked.category == HandCategory.HIGH_CARD
    assert ranked.tiebreaker_key == (13, 9, 5, 3, 2)


def test_game_be_001_4_s2_card_order_in_the_input_does_not_matter():
    """GAME-BE-001.4-S2: Card order in the input does not matter"""
    # GIVEN the same five cards as S1 in the order KD 2H 9C 5S 3D
    hand = _hand(
        [
            Card(Rank.KING, Suit.DIAMONDS),
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.NINE, Suit.CLUBS),
            Card(Rank.FIVE, Suit.SPADES),
            Card(Rank.THREE, Suit.DIAMONDS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the result equals the result of GAME-BE-001.4-S1
    # (same category and same tiebreaker key; card order in the hand
    # is irrelevant to the ranking)
    reference = _full_ranks()
    assert ranked.category == reference.category
    assert ranked.tiebreaker_key == reference.tiebreaker_key
