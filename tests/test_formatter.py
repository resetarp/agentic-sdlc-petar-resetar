from poker_hands.card import Rank
from poker_hands.formatter import format_result
from poker_hands.model import HandCategory, Result


def _high_card_result(winner, reason, kicker=None):
    return Result(winner, HandCategory.HIGH_CARD, reason, kicker)


def test_game_fe_001_1_s1_face_card_is_spelled_out():
    """GAME-FE-001.1-S1: Face card is spelled out"""
    # GIVEN a Result with winner "White", category HIGH_CARD and reason
    # (Rank.ACE,)
    result = _high_card_result("White", (Rank.ACE,))

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "White wins. - with high card: Ace"
    assert output == "White wins. - with high card: Ace"
