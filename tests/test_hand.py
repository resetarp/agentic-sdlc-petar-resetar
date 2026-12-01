import pytest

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


def test_game_be_001_2_s2_wrong_card_count_is_rejected():
    """GAME-BE-001.2-S2: Wrong card count is rejected"""
    # GIVEN the player name "Black" and four cards
    cards = [
        Card(Rank.TWO, Suit.HEARTS),
        Card(Rank.THREE, Suit.DIAMONDS),
        Card(Rank.FIVE, Suit.SPADES),
        Card(Rank.NINE, Suit.CLUBS),
    ]

    # WHEN a Hand is constructed
    # THEN a ValueError is raised
    with pytest.raises(ValueError):
        Hand("Black", cards)
