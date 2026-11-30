from poker_hands.card import Card, Rank, Suit
from poker_hands.hand import Hand


def test_game_be_001_2_s1_a_valid_hand_is_built():
    """GAME-BE-001.2-S1: A valid hand is built"""
    # GIVEN the player name "Black" and five distinct cards
    cards = [
        Card(Rank.TWO, Suit.HEARTS),
        Card(Rank.THREE, Suit.DIAMONDS),
        Card(Rank.FIVE, Suit.SPADES),
        Card(Rank.NINE, Suit.CLUBS),
        Card(Rank.KING, Suit.DIAMONDS),
    ]

    # WHEN a Hand is constructed
    hand = Hand("Black", cards)

    # THEN the hand carries the player name and all five cards
    assert hand.player == "Black"
    assert len(hand.cards) == 5
