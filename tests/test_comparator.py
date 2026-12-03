from poker_hands.card import Rank
from poker_hands.comparator import compare
from poker_hands.ranker import HandCategory, RankedHand


def _ranked(player, category, key):
    return RankedHand(player, category, key)


def test_game_be_001_5_s1_higher_key_wins_reason_is_first_differing_rank():
    """GAME-BE-001.5-S1: Higher key wins and reason is the first differing rank"""
    # GIVEN Black is HIGH_CARD with key (13, 9, 5, 3, 2) and White is
    # HIGH_CARD with key (14, 8, 4, 3, 2)
    black = _ranked("Black", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))
    white = _ranked("White", HandCategory.HIGH_CARD, (14, 8, 4, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN White wins at HIGH_CARD, the reason is the Ace, and High Card
    # has 0 primary ranks so there is no kicker
    assert result.winner == "White"
    assert result.category == HandCategory.HIGH_CARD
    assert result.reason == (Rank.ACE,)
    assert result.kicker is None


def test_game_be_002_4_s1_pair_win_decided_by_the_pair_rank_itself():
    """GAME-BE-002.4-S1: Pair win decided by the pair rank itself"""
    # GIVEN Black is PAIR with key (13, 8, 5, 3) (pair of Kings) and
    # White is PAIR with key (12, 7, 5, 3) (pair of Queens)
    black = _ranked("Black", HandCategory.PAIR, (13, 8, 5, 3))
    white = _ranked("White", HandCategory.PAIR, (12, 7, 5, 3))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at PAIR, the reason is the winner's primary rank
    # (the King), and the difference is inside the primary ranks so
    # there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.PAIR
    assert result.reason == (Rank.KING,)
    assert result.kicker is None


def test_game_be_002_4_s2_pair_win_decided_by_a_kicker():
    """GAME-BE-002.4-S2: Pair win decided by a kicker"""
    # GIVEN Black is PAIR with key (5, 13, 8, 3) (pair of 5s, kickers
    # K, 8, 3) and White is PAIR with key (5, 12, 8, 3) (pair of 5s,
    # kickers Q, 8, 3)
    black = _ranked("Black", HandCategory.PAIR, (5, 13, 8, 3))
    white = _ranked("White", HandCategory.PAIR, (5, 12, 8, 3))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins, the reason is the winner's primary rank (the
    # pair of 5s) and the kicker is the winner's rank at the first
    # difference (the King)
    assert result.winner == "Black"
    assert result.reason == (Rank.FIVE,)
    assert result.kicker == Rank.KING


def test_game_be_002_4_s3_two_pairs_win_decided_by_the_high_pair():
    """GAME-BE-002.4-S3: Two Pairs win decided by the high pair"""
    # GIVEN Black is TWO_PAIRS with key (11, 3, 13) (Jacks and 3s,
    # kicker K) and White is TWO_PAIRS with key (9, 8, 14) (9s and 8s,
    # kicker A)
    black = _ranked("Black", HandCategory.TWO_PAIRS, (11, 3, 13))
    white = _ranked("White", HandCategory.TWO_PAIRS, (9, 8, 14))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins, the reason is both primary ranks (Jack and
    # Three) and the difference falls inside them so the kicker is None
    assert result.winner == "Black"
    assert result.category == HandCategory.TWO_PAIRS
    assert result.reason == (Rank.JACK, Rank.THREE)
    assert result.kicker is None


def test_game_be_002_4_s4_two_pairs_win_decided_by_a_kicker():
    """GAME-BE-002.4-S4: Two Pairs win decided by a kicker"""
    # GIVEN Black is TWO_PAIRS with key (11, 8, 3) (Jacks and 8s,
    # kicker 3) and White is TWO_PAIRS with key (11, 8, 2) (Jacks and
    # 8s, kicker 2)
    black = _ranked("Black", HandCategory.TWO_PAIRS, (11, 8, 3))
    white = _ranked("White", HandCategory.TWO_PAIRS, (11, 8, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins, the reason is both primary ranks (Jack and
    # Eight) and the kicker is the winner's rank at the first
    # difference (the Three)
    assert result.winner == "Black"
    assert result.category == HandCategory.TWO_PAIRS
    assert result.reason == (Rank.JACK, Rank.EIGHT)
    assert result.kicker == Rank.THREE


def test_game_be_002_4_s6_higher_category_wins_reason_is_the_winners_pair():
    """GAME-BE-002.4-S6: Higher category wins, reason is the winner's pair"""
    # GIVEN Black is HIGH_CARD with key (13, 9, 5, 3, 2) and White is
    # PAIR with key (8, 4, 3, 2)
    black = _ranked("Black", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))
    white = _ranked("White", HandCategory.PAIR, (8, 4, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN White wins at the higher category PAIR, the reason is the
    # winner's primary rank (the pair of 8s), and the game was decided
    # by the category alone so there is no kicker
    assert result.winner == "White"
    assert result.category == HandCategory.PAIR
    assert result.reason == (Rank.EIGHT,)
    assert result.kicker is None


def test_game_be_001_5_s2_deciding_rank_is_first_that_differs():
    """GAME-BE-001.5-S2: Deciding rank is the first one that differs"""
    # GIVEN Black is HIGH_CARD with key (13, 9, 5, 3, 2) and White is
    # HIGH_CARD with key (13, 8, 4, 3, 2)
    black = _ranked("Black", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))
    white = _ranked("White", HandCategory.HIGH_CARD, (13, 8, 4, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins, the reason is the Nine (the first differing
    # rank), and High Card has 0 primary ranks so there is no kicker
    assert result.winner == "Black"
    assert result.reason == (Rank.NINE,)
    assert result.kicker is None


def test_game_be_001_5_s3_equal_keys_produce_a_tie():
    """GAME-BE-001.5-S3: Equal keys produce a tie"""
    # GIVEN Black and White are both HIGH_CARD with key (13, 9, 5, 3, 2)
    black = _ranked("Black", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))
    white = _ranked("White", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN the result is a tie with no winner
    assert result.is_tie is True
    assert result.winner is None


def test_game_be_002_4_s5_identical_two_pairs_hands_are_a_tie():
    """GAME-BE-002.4-S5: Identical Two Pairs hands are a tie"""
    # GIVEN Black is TWO_PAIRS with key (9, 5, 13) and White is
    # TWO_PAIRS with key (9, 5, 13)
    black = _ranked("Black", HandCategory.TWO_PAIRS, (9, 5, 13))
    white = _ranked("White", HandCategory.TWO_PAIRS, (9, 5, 13))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN the result is a tie with no winner
    assert result.is_tie is True
    assert result.winner is None


def test_game_be_002_4_s6_category_precedes_tie_check():
    """Bug fix: category must be compared before the tie-key shortcut.

    When keys are equal but categories differ, the higher category must win.
    Current code returns a Tie because it checks key equality first.
    """
    # GIVEN Black is HIGH_CARD with key (13, 9, 5, 3, 2) and
    # White is PAIR with the same key (13, 9, 5, 3, 2)
    black = _ranked("Black", HandCategory.HIGH_CARD, (13, 9, 5, 3, 2))
    white = _ranked("White", HandCategory.PAIR, (13, 9, 5, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN White wins at the higher category PAIR, reason is White's
    # primary rank (the pair rank, 9 is first key entry for PAIR), and
    # since the game was decided by category alone there is no kicker
    assert result.winner == "White"
    assert result.category == HandCategory.PAIR
    assert result.kicker is None


def test_game_be_003_5_s1_full_house_beats_flush_reason_is_both_primary_ranks():
    """GAME-BE-003.5-S1: Full House win over Flush, reason is both primary ranks"""
    # GIVEN Black is FULL_HOUSE with key (4, 2) (three 4s over pair 2s)
    # and White is FLUSH with key (14, 12, 8, 3, 2)
    black = _ranked("Black", HandCategory.FULL_HOUSE, (4, 2))
    white = _ranked("White", HandCategory.FLUSH, (14, 12, 8, 3, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at FULL_HOUSE, the reason is both primary ranks
    # (Rank.FOUR and Rank.TWO), and no kicker is set (decided by category)
    assert result.winner == "Black"
    assert result.category == HandCategory.FULL_HOUSE
    assert result.reason == (Rank.FOUR, Rank.TWO)
    assert result.kicker is None


def test_game_be_003_5_s2_three_of_a_kind_beats_two_pairs_reason_is_the_three_rank():
    """GAME-BE-003.5-S2: Three of a Kind win over Two Pairs, reason is the three-rank"""
    # GIVEN Black is THREE_OF_A_KIND with key (7,) (valid input:
    # Black: 7H 7D 7S KH 3C  White: AS AH 9S 9H QC) and White is
    # TWO_PAIRS with key (14, 9, 12)
    black = _ranked("Black", HandCategory.THREE_OF_A_KIND, (7,))
    white = _ranked("White", HandCategory.TWO_PAIRS, (14, 9, 12))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at THREE_OF_A_KIND, the reason is the winner's
    # primary rank (the seven), and there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.THREE_OF_A_KIND
    assert result.reason == (Rank.SEVEN,)
    assert result.kicker is None


def test_game_be_003_5_s3_four_of_a_kind_beats_full_house_reason_is_the_quad_rank():
    """GAME-BE-003.5-S3: Four of a Kind win over Full House, reason is the quad rank"""
    # GIVEN Black is FOUR_OF_A_KIND with key (9,) (valid input:
    # Black: 9S 9H 9C 9D KH  White: 3H 3D 3C KS KD)
    # and White is FULL_HOUSE with key (3, 13)
    black = _ranked("Black", HandCategory.FOUR_OF_A_KIND, (9,))
    white = _ranked("White", HandCategory.FULL_HOUSE, (3, 13))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at FOUR_OF_A_KIND, the reason is the quad rank
    # (Rank.NINE), and no kicker is set (decided by category)
    assert result.winner == "Black"
    assert result.category == HandCategory.FOUR_OF_A_KIND
    assert result.reason == (Rank.NINE,)
    assert result.kicker is None


def test_game_be_004_4_s1_straight_beats_three_of_a_kind_reason_is_the_high_card():
    """GAME-BE-004.4-S1: Straight beats Three of a Kind, reason is the high card"""
    # GIVEN Black is STRAIGHT with key (8, 7, 6, 5, 4) (valid input:
    # Black: 4S 5H 6C 7D 8S) and White is THREE_OF_A_KIND with key
    # (9,) (valid input: White: 9H 9D 9C KS 2H)
    black = _ranked("Black", HandCategory.STRAIGHT, (8, 7, 6, 5, 4))
    white = _ranked("White", HandCategory.THREE_OF_A_KIND, (9,))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at the higher category STRAIGHT, the reason is
    # the winner's primary rank (the straight's high card, the Eight),
    # and the game was decided by the category alone so there is no
    # kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.STRAIGHT
    assert result.reason == (Rank.EIGHT,)
    assert result.kicker is None


def test_game_be_004_4_s2_wheel_beats_pair_reason_is_the_high_card_of_the_wheel():
    """GAME-BE-004.4-S2: Wheel beats Pair, reason is 5, the high card of the wheel"""
    # GIVEN Black is STRAIGHT with key (5, 4, 3, 2, 1) (the wheel,
    # valid input: Black: AH 2D 3S 4C 5H) and White is PAIR with key
    # (13, 9, 7, 3) (valid input: White: KC KH 7D 3D 9S)
    black = _ranked("Black", HandCategory.STRAIGHT, (5, 4, 3, 2, 1))
    white = _ranked("White", HandCategory.PAIR, (13, 9, 7, 3))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at the higher category STRAIGHT, the reason is
    # the winner's single primary rank (the Five, the high card of the
    # wheel, Ace counted as 1 per ADR-006), and the game was decided
    # by the category alone so there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.STRAIGHT
    assert result.reason == (Rank.FIVE,)
    assert result.kicker is None


def test_game_be_002_4_s7_two_pairs_decided_by_the_lower_pair_is_not_a_kicker():
    """GAME-BE-002.4-S7: Two Pairs decided by the lower pair is not a kicker"""
    # GIVEN Black is TWO_PAIRS with key (13, 5, 3) (Kings and 5s,
    # kicker 3) and White is TWO_PAIRS with key (13, 4, 14) (Kings and
    # 4s, kicker A)
    black = _ranked("Black", HandCategory.TWO_PAIRS, (13, 5, 3))
    white = _ranked("White", HandCategory.TWO_PAIRS, (13, 4, 14))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins, the reason is both primary ranks (King and
    # Five) because the difference at index 1 falls inside the 2
    # primary ranks, and no kicker is set even though White's kicker
    # is an Ace
    assert result.winner == "Black"
    assert result.category == HandCategory.TWO_PAIRS
    assert result.reason == (Rank.KING, Rank.FIVE)
    assert result.kicker is None


def test_game_be_004_4_s5_identical_flush_hands_are_a_tie():
    """GAME-BE-004.4-S5: Identical flush hands are a tie"""
    # GIVEN Black is FLUSH with key (14, 9, 6, 4, 2) and White is
    # FLUSH with key (14, 9, 6, 4, 2) (valid input:
    # Black: AH 9H 6H 4H 2H  White: AS 9S 6S 4S 2S)
    black = _ranked("Black", HandCategory.FLUSH, (14, 9, 6, 4, 2))
    white = _ranked("White", HandCategory.FLUSH, (14, 9, 6, 4, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN the result is a tie with no winner
    assert result.is_tie is True
    assert result.winner is None


def test_game_be_004_4_s4_flush_decided_by_second_card_reason_is_that_card():
    """GAME-BE-004.4-S4: Flush decided by second card, reason is that card"""
    # GIVEN Black is FLUSH with key (14, 9, 6, 4, 2) and White is
    # FLUSH with key (14, 8, 6, 4, 2) (valid input:
    # Black: AH 9H 6H 4H 2H  White: AD 8D 6D 4D 2D)
    black = _ranked("Black", HandCategory.FLUSH, (14, 9, 6, 4, 2))
    white = _ranked("White", HandCategory.FLUSH, (14, 8, 6, 4, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at FLUSH; FLUSH has 0 primary ranks, so the
    # reason is the winner's rank at the first difference (the Nine
    # at index 1) and the kicker stays None
    assert result.winner == "Black"
    assert result.category == HandCategory.FLUSH
    assert result.reason == (Rank.NINE,)
    assert result.kicker is None


def test_game_be_004_4_s3_flush_beats_straight_reason_is_the_flushs_highest_card():
    """GAME-BE-004.4-S3: Flush beats Straight, reason is the flush's highest card"""
    # GIVEN Black is FLUSH with key (14, 12, 11, 8, 2) (valid input:
    # Black: 2H 8H JH QH AH) and White is STRAIGHT with key
    # (7, 6, 5, 4, 3) (valid input: White: 3S 4D 5C 6H 7S)
    black = _ranked("Black", HandCategory.FLUSH, (14, 12, 11, 8, 2))
    white = _ranked("White", HandCategory.STRAIGHT, (7, 6, 5, 4, 3))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at the higher category FLUSH; FLUSH has 0
    # primary ranks, so the reason is the winner's highest card (the
    # Ace, first element of the winner's key), and there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.FLUSH
    assert result.reason == (Rank.ACE,)
    assert result.kicker is None


def test_game_be_005_3_s1_straight_flush_beats_flush_reason_is_the_high_card():
    """GAME-BE-005.3-S1: Straight Flush beats Flush, reason is the high card"""
    # GIVEN Black is STRAIGHT_FLUSH with key (9, 8, 7, 6, 5) and White
    # is FLUSH with key (13, 11, 8, 5, 2) (valid input:
    # Black: 5H 6H 7H 8H 9H  White: 2D 5D 8D JD KD)
    black = _ranked("Black", HandCategory.STRAIGHT_FLUSH, (9, 8, 7, 6, 5))
    white = _ranked("White", HandCategory.FLUSH, (13, 11, 8, 5, 2))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at STRAIGHT_FLUSH, the reason is its high card
    # (the Nine) and there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.STRAIGHT_FLUSH
    assert result.reason == (Rank.NINE,)
    assert result.kicker is None


def test_game_be_005_3_s2_royal_flush_beats_straight_flush_reason_is_empty():
    """GAME-BE-005.3-S2: Royal Flush beats Straight Flush, reason is empty"""
    # GIVEN Black is ROYAL_FLUSH with key () and White is
    # STRAIGHT_FLUSH with key (13, 12, 11, 10, 9) (valid input:
    # Black: TH JH QH KH AH  White: 9S TS JS QS KS)
    black = _ranked("Black", HandCategory.ROYAL_FLUSH, ())
    white = _ranked("White", HandCategory.STRAIGHT_FLUSH, (13, 12, 11, 10, 9))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at ROYAL_FLUSH with an empty reason (ADR-004)
    # and no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.ROYAL_FLUSH
    assert result.reason == ()
    assert result.kicker is None


def test_game_be_005_3_s3_two_royal_flushes_are_a_tie():
    """GAME-BE-005.3-S3: Two Royal Flushes are a tie"""
    # GIVEN Black and White are both ROYAL_FLUSH with key () (valid
    # input: Black: TH JH QH KH AH  White: TC JC QC KC AC)
    black = _ranked("Black", HandCategory.ROYAL_FLUSH, ())
    white = _ranked("White", HandCategory.ROYAL_FLUSH, ())

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN the result is a tie with no winner
    assert result.is_tie is True
    assert result.winner is None


def test_game_be_005_3_s4_suited_wheel_beats_four_of_a_kind_reason_is_5():
    """GAME-BE-005.3-S4: Suited wheel beats Four of a Kind, reason is 5"""
    # GIVEN Black is STRAIGHT_FLUSH with key (5, 4, 3, 2, 1) (the
    # suited wheel, valid input: Black: AH 2H 3H 4H 5H) and White is
    # FOUR_OF_A_KIND with key (9,) (valid input: White: 9S 9D 9C 9H KD)
    black = _ranked("Black", HandCategory.STRAIGHT_FLUSH, (5, 4, 3, 2, 1))
    white = _ranked("White", HandCategory.FOUR_OF_A_KIND, (9,))

    # WHEN compare(black, white) is called
    result = compare(black, white)

    # THEN Black wins at STRAIGHT_FLUSH, the reason is the wheel's high
    # card (the Five, ADR-006) and there is no kicker
    assert result.winner == "Black"
    assert result.category == HandCategory.STRAIGHT_FLUSH
    assert result.reason == (Rank.FIVE,)
    assert result.kicker is None
