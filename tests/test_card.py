import dataclasses

from poker_hands.card import Card, Rank, Suit


def test_game_be_001_1_s1_ace_ranks_above_king():
    """GAME-BE-001.1-S1: Ranks compare by value"""
    # GIVEN Rank.ACE and Rank.KING
    ace, king = Rank.ACE, Rank.KING

    # WHEN they are compared
    ace_beats_king = ace > king

    # THEN Ace is higher, and ranks map to the values 2 to 14
    assert ace_beats_king
    assert int(Rank.TWO) == 2
    assert int(Rank.ACE) == 14


def test_game_be_001_1_s2_cards_are_immutable_and_hashable():
    """GAME-BE-001.1-S2: Cards are immutable and hashable"""
    # GIVEN Card(Rank.KING, Suit.DIAMONDS)
    card = Card(Rank.KING, Suit.DIAMONDS)
    equal_card = Card(Rank.KING, Suit.DIAMONDS)

    # WHEN code tries to assign to its rank, and the card is put into a set
    # THEN the assignment raises FrozenInstanceError
    try:
        card.rank = Rank.ACE
        raise AssertionError("Expected FrozenInstanceError")
    except dataclasses.FrozenInstanceError:
        pass

    # THEN the set contains one element
    card_set = {card, equal_card}
    assert len(card_set) == 1
