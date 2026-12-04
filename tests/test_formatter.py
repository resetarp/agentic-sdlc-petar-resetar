from poker_hands.card import Rank
from poker_hands.comparator import Result
from poker_hands.formatter import format_result
from poker_hands.ranker import HandCategory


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


def test_game_fe_001_1_s2_number_card_is_shown_as_a_digit():
    """GAME-FE-001.1-S2: Number card is shown as a digit"""
    # GIVEN a Result with winner "Black", category HIGH_CARD and reason
    # (Rank.NINE,)
    result = _high_card_result("Black", (Rank.NINE,))

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with high card: 9"
    assert output == "Black wins. - with high card: 9"


def test_game_fe_001_1_s3_tie():
    """GAME-FE-001.1-S3: Tie"""
    # GIVEN a tie Result
    result = Result(None, HandCategory.HIGH_CARD, (), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Tie."
    assert output == "Tie."


def test_game_fe_001_1_s4_ten_is_shown_as_10():
    """GAME-FE-001.1-S4: Ten is shown as 10"""
    # GIVEN a Result with winner "Black", category HIGH_CARD and reason
    # (Rank.TEN,)
    result = _high_card_result("Black", (Rank.TEN,))

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with high card: 10"
    assert output == "Black wins. - with high card: 10"


def test_game_fe_002_1_s1_pair_win_decided_by_the_pair():
    """GAME-FE-002.1-S1: Pair win, decided by the pair"""
    # GIVEN a Result with winner "Black", category PAIR, reason
    # (Rank.KING,), kicker None
    result = Result("Black", HandCategory.PAIR, (Rank.KING,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with pair: King"
    assert output == "Black wins. - with pair: King"


def test_game_fe_002_1_s2_pair_win_decided_by_a_kicker():
    """GAME-FE-002.1-S2: Pair win, decided by a kicker"""
    # GIVEN a Result with winner "Black", category PAIR, reason
    # (Rank.FIVE,), kicker Rank.KING
    result = Result("Black", HandCategory.PAIR, (Rank.FIVE,), Rank.KING)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with pair: 5, high card: King"
    assert output == "Black wins. - with pair: 5, high card: King"


def test_game_fe_002_1_s3_two_pairs_win_decided_by_the_pairs():
    """GAME-FE-002.1-S3: Two Pairs win, decided by the pairs"""
    # GIVEN a Result with winner "Black", category TWO_PAIRS,
    # reason (Rank.JACK, Rank.THREE), kicker None
    result = Result("Black", HandCategory.TWO_PAIRS, (Rank.JACK, Rank.THREE), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with two pairs: Jack and 3"
    assert output == "Black wins. - with two pairs: Jack and 3"


def test_game_fe_002_1_s5_two_pairs_with_a_ten_rank():
    """GAME-FE-002.1-S5: Two Pairs with a Ten rank"""
    # GIVEN a Result with winner "White", category TWO_PAIRS,
    # reason (Rank.TEN, Rank.FOUR), kicker None
    result = Result("White", HandCategory.TWO_PAIRS, (Rank.TEN, Rank.FOUR), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "White wins. - with two pairs: 10 and 4"
    assert output == "White wins. - with two pairs: 10 and 4"


def test_game_fe_002_1_s4_two_pairs_win_decided_by_a_kicker():
    """GAME-FE-002.1-S4: Two Pairs win, decided by a kicker"""
    # GIVEN a Result with winner "Black", category TWO_PAIRS,
    # reason (Rank.JACK, Rank.EIGHT), kicker Rank.THREE
    result = Result(
        "Black", HandCategory.TWO_PAIRS, (Rank.JACK, Rank.EIGHT), Rank.THREE
    )

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with two pairs: Jack and 8, high card: 3"
    assert output == "Black wins. - with two pairs: Jack and 8, high card: 3"


def test_game_fe_003_1_s1_full_house_formatted_with_over():
    """GAME-FE-003.1-S1: Full House formatted with "over" (kata sample 2)"""
    # GIVEN a Result with winner "Black", category FULL_HOUSE,
    # reason (Rank.FOUR, Rank.TWO), kicker None
    result = Result("Black", HandCategory.FULL_HOUSE, (Rank.FOUR, Rank.TWO), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with full house: 4 over 2"
    assert output == "Black wins. - with full house: 4 over 2"


def test_game_fe_003_1_s3_three_of_a_kind_formatted():
    """GAME-FE-003.1-S3: Three of a Kind reason formatted"""
    # GIVEN a Result with winner "Black", category THREE_OF_A_KIND,
    # reason (Rank.SEVEN,), kicker None
    # (produced by Black: 7H 7D 7S KH 3C  White: AS AH 9S 9H QC)
    result = Result("Black", HandCategory.THREE_OF_A_KIND, (Rank.SEVEN,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with three of a kind: 7"
    assert output == "Black wins. - with three of a kind: 7"


def test_game_fe_003_1_s4_four_of_a_kind_formatted_with_single_rank():
    """GAME-FE-003.1-S4: Four of a Kind formatted with single rank"""
    # GIVEN a Result with winner "Black", category FOUR_OF_A_KIND,
    # reason (Rank.NINE,), kicker None
    # (produced by Black: 9S 9H 9C 9D KH  White: 3H 3D 3C KS KD)
    result = Result("Black", HandCategory.FOUR_OF_A_KIND, (Rank.NINE,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with four of a kind: 9"
    assert output == "Black wins. - with four of a kind: 9"


def test_game_fe_004_1_s1_straight_with_a_face_card_high():
    """GAME-FE-004.1-S1: Straight with a face card high"""
    # GIVEN a Result with winner "Black", category STRAIGHT,
    # reason (Rank.KING,), kicker None
    result = Result("Black", HandCategory.STRAIGHT, (Rank.KING,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with straight: King"
    assert output == "Black wins. - with straight: King"


def test_game_fe_004_1_s2_straight_with_a_number_high_card_wheel():
    """GAME-FE-004.1-S2: Straight with a number high card (the wheel)"""
    # GIVEN a Result with winner "Black", category STRAIGHT,
    # reason (Rank.FIVE,), kicker None
    # (produced by Black: 2C 3D 4S 5H AD  White: 2H 2D 3C 6S 7H)
    result = Result("Black", HandCategory.STRAIGHT, (Rank.FIVE,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with straight: 5"
    assert output == "Black wins. - with straight: 5"


def test_game_fe_004_1_s3_flush_with_an_ace_high():
    """GAME-FE-004.1-S3: Flush with an Ace high"""
    # GIVEN a Result with winner "Black", category FLUSH,
    # reason (Rank.ACE,), kicker None
    result = Result("Black", HandCategory.FLUSH, (Rank.ACE,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with flush: Ace"
    assert output == "Black wins. - with flush: Ace"


def test_game_fe_004_1_s4_flush_decided_by_a_mid_rank_card():
    """GAME-FE-004.1-S4: Flush decided by a mid-rank card"""
    # GIVEN a Result with winner "Black", category FLUSH,
    # reason (Rank.NINE,), kicker None
    result = Result("Black", HandCategory.FLUSH, (Rank.NINE,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with flush: 9"
    assert output == "Black wins. - with flush: 9"


def test_game_fe_003_1_s2_full_house_face_card_spelled_out():
    """GAME-FE-003.1-S2: Full House reason with a face rank spelled out"""
    # GIVEN a Result with winner "Black", category FULL_HOUSE,
    # reason (Rank.KING, Rank.TWO), kicker None
    # (produced by Black: KH KD KC 2S 2H  White: QS QH QC AH AD)
    result = Result("Black", HandCategory.FULL_HOUSE, (Rank.KING, Rank.TWO), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with full house: King over 2"
    assert output == "Black wins. - with full house: King over 2"


def test_game_fe_005_1_s1_straight_flush_with_a_number_high_card():
    """GAME-FE-005.1-S1: Straight Flush with a number high card"""
    # GIVEN a Result with winner "Black", category STRAIGHT_FLUSH,
    # reason (Rank.NINE,), kicker None
    result = Result("Black", HandCategory.STRAIGHT_FLUSH, (Rank.NINE,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with straight flush: 9"
    assert output == "Black wins. - with straight flush: 9"


def test_game_fe_005_1_s2_straight_flush_with_a_face_card_high():
    """GAME-FE-005.1-S2: Straight Flush with a face card high"""
    # GIVEN a Result with winner "Black", category STRAIGHT_FLUSH,
    # reason (Rank.KING,), kicker None
    result = Result("Black", HandCategory.STRAIGHT_FLUSH, (Rank.KING,), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with straight flush: King"
    assert output == "Black wins. - with straight flush: King"


def test_game_fe_005_1_s3_royal_flush_produces_no_reason():
    """GAME-FE-005.1-S3: Royal Flush produces no reason after the category"""
    # GIVEN a Result with winner "Black", category ROYAL_FLUSH,
    # reason (), kicker None
    result = Result("Black", HandCategory.ROYAL_FLUSH, (), None)

    # WHEN format_result is called
    output = format_result(result)

    # THEN it returns "Black wins. - with royal flush", with no colon
    # and no reason (ADR-004)
    assert output == "Black wins. - with royal flush"
