from poker_hands.card import Rank


def test_ranks_compare_by_value():
    """GAME-BE-001.1-S1"""
    # GIVEN
    ace, king = Rank.ACE, Rank.KING

    # WHEN
    ace_beats_king = ace > king

    # THEN
    assert ace_beats_king
    assert int(Rank.TWO) == 2
    assert int(Rank.ACE) == 14
