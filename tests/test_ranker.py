from poker_hands.card import Card, Rank, Suit
from poker_hands.hand import Hand
from poker_hands.ranker import PRIMARY_RANKS, HandCategory, rank_hand


def test_game_be_004_3_s1_table_entries_for_straight_and_flush_are_correct():
    """GAME-BE-004.3-S1: Table entries for Straight and Flush are correct"""
    # GIVEN the primary-rank table in ranker
    # WHEN it is read for STRAIGHT and FLUSH
    # THEN STRAIGHT maps to 1 and FLUSH maps to 0
    assert PRIMARY_RANKS[HandCategory.STRAIGHT] == 1
    assert PRIMARY_RANKS[HandCategory.FLUSH] == 0


def test_game_be_003_4_s1_primary_rank_table_entries_for_new_categories_are_correct():
    """GAME-BE-003.4-S1: Table entries for new categories are correct"""
    # GIVEN the primary-rank table in ranker
    # WHEN it is read for THREE_OF_A_KIND, FULL_HOUSE and FOUR_OF_A_KIND
    # THEN the values are 1, 2 and 1 respectively
    assert PRIMARY_RANKS[HandCategory.THREE_OF_A_KIND] == 1
    assert PRIMARY_RANKS[HandCategory.FULL_HOUSE] == 2
    assert PRIMARY_RANKS[HandCategory.FOUR_OF_A_KIND] == 1


def test_game_be_002_3_s1_table_covers_the_categories_built_so_far():
    """GAME-BE-002.3-S1: Table covers the categories built so far"""
    # GIVEN the primary-rank table in ranker
    # WHEN it is read for HIGH_CARD, PAIR and TWO_PAIRS
    # THEN the values are 0, 1 and 2
    assert PRIMARY_RANKS[HandCategory.HIGH_CARD] == 0
    assert PRIMARY_RANKS[HandCategory.PAIR] == 1
    assert PRIMARY_RANKS[HandCategory.TWO_PAIRS] == 2
    # entries for higher categories are added by GAME-BE-003.4-S1 and later
    assert HandCategory.HIGH_CARD in PRIMARY_RANKS
    assert HandCategory.PAIR in PRIMARY_RANKS
    assert HandCategory.TWO_PAIRS in PRIMARY_RANKS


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


def test_game_be_002_1_s1_pair_classified_with_correct_key():
    """GAME-BE-002.1-S1: Pair classified with correct key"""
    # GIVEN a Hand built directly with 5S 5H KD 8C 3H
    # (pair of 5s, kickers K=13, 8, 3)
    hand = _hand(
        [
            Card(Rank.FIVE, Suit.SPADES),
            Card(Rank.FIVE, Suit.HEARTS),
            Card(Rank.KING, Suit.DIAMONDS),
            Card(Rank.EIGHT, Suit.CLUBS),
            Card(Rank.THREE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is PAIR and the tiebreaker key is (5, 13, 8, 3)
    assert ranked.category == HandCategory.PAIR
    assert ranked.tiebreaker_key == (5, 13, 8, 3)


def test_game_be_002_1_s3_pair_is_not_misclassified_as_two_pairs_or_high_card():
    """GAME-BE-002.1-S3: Pair is not misclassified as Two Pairs or High Card"""
    # GIVEN a Hand built directly with KC KH 3D 5S 8C
    # (exactly one pair of Kings)
    hand = _hand(
        [
            Card(Rank.KING, Suit.CLUBS),
            Card(Rank.KING, Suit.HEARTS),
            Card(Rank.THREE, Suit.DIAMONDS),
            Card(Rank.FIVE, Suit.SPADES),
            Card(Rank.EIGHT, Suit.CLUBS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is PAIR, not TWO_PAIRS or HIGH_CARD,
    # and the tiebreaker key is (13, 8, 5, 3)
    assert ranked.category == HandCategory.PAIR
    assert ranked.tiebreaker_key == (13, 8, 5, 3)


def test_game_be_002_1_s2_kickers_are_ordered_highest_to_lowest():
    """GAME-BE-002.1-S2: Kickers are ordered highest to lowest"""
    # GIVEN a Hand built directly with 7H 7D 2S JC 9H
    # (pair of 7s, kickers J=11, 9, 2)
    hand = _hand(
        [
            Card(Rank.SEVEN, Suit.HEARTS),
            Card(Rank.SEVEN, Suit.DIAMONDS),
            Card(Rank.TWO, Suit.SPADES),
            Card(Rank.JACK, Suit.CLUBS),
            Card(Rank.NINE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is PAIR and the tiebreaker key is (7, 11, 9, 2)
    assert ranked.category == HandCategory.PAIR
    assert ranked.tiebreaker_key == (7, 11, 9, 2)


def test_game_be_002_2_s2_high_pair_comes_first_regardless_of_card_order():
    """GAME-BE-002.2-S2: High pair comes first in the key regardless of card order"""
    # GIVEN a Hand built directly with 3C 3D JH JS KC
    # (3s and Jacks, kicker K, low pair dealt first)
    hand = _hand(
        [
            Card(Rank.THREE, Suit.CLUBS),
            Card(Rank.THREE, Suit.DIAMONDS),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.JACK, Suit.SPADES),
            Card(Rank.KING, Suit.CLUBS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is TWO_PAIRS and the tiebreaker key is
    # (11, 3, 13): high pair (Jacks) first, low pair (3s) second,
    # kicker (King) last, no matter the order the cards were dealt in
    assert ranked.category == HandCategory.TWO_PAIRS
    assert ranked.tiebreaker_key == (11, 3, 13)


def test_game_be_003_1_s1_three_of_a_kind_classified_with_correct_key():
    """GAME-BE-003.1-S1: Three of a Kind classified with correct key"""
    # GIVEN a Hand built directly with 7H 7D 7S KH 3C (three 7s)
    hand = _hand(
        [
            Card(Rank.SEVEN, Suit.HEARTS),
            Card(Rank.SEVEN, Suit.DIAMONDS),
            Card(Rank.SEVEN, Suit.SPADES),
            Card(Rank.KING, Suit.HEARTS),
            Card(Rank.THREE, Suit.CLUBS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is THREE_OF_A_KIND and the tiebreaker key is (7,)
    assert ranked.category == HandCategory.THREE_OF_A_KIND
    assert ranked.tiebreaker_key == (7,)


def test_game_be_003_2_s1_full_house_classified_with_correct_key():
    """GAME-BE-003.2-S1: Full House classified with correct key"""
    # GIVEN a Hand built directly with 2H 4S 4C 2D 4H (three 4s, pair 2s)
    hand = _hand(
        [
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.FOUR, Suit.SPADES),
            Card(Rank.FOUR, Suit.CLUBS),
            Card(Rank.TWO, Suit.DIAMONDS),
            Card(Rank.FOUR, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is FULL_HOUSE and the tiebreaker key is (4, 2)
    assert ranked.category == HandCategory.FULL_HOUSE
    assert ranked.tiebreaker_key == (4, 2)


def test_game_be_002_2_s1_two_pairs_classified_with_correct_key():
    """GAME-BE-002.2-S1: Two Pairs classified with correct key"""
    # GIVEN a Hand built directly with JS JH 8S 8H 3C
    # (Jacks and 8s, kicker 3)
    hand = _hand(
        [
            Card(Rank.JACK, Suit.SPADES),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.EIGHT, Suit.SPADES),
            Card(Rank.EIGHT, Suit.HEARTS),
            Card(Rank.THREE, Suit.CLUBS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is TWO_PAIRS and the tiebreaker key is (11, 8, 3)
    assert ranked.category == HandCategory.TWO_PAIRS
    assert ranked.tiebreaker_key == (11, 8, 3)


def test_game_be_003_3_s1_four_of_a_kind_classified_with_correct_key():
    """GAME-BE-003.3-S1: Four of a Kind classified with correct key"""
    # GIVEN a Hand built directly with 9S 9H 9C 9D KH (four 9s)
    hand = _hand(
        [
            Card(Rank.NINE, Suit.SPADES),
            Card(Rank.NINE, Suit.HEARTS),
            Card(Rank.NINE, Suit.CLUBS),
            Card(Rank.NINE, Suit.DIAMONDS),
            Card(Rank.KING, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is FOUR_OF_A_KIND and the tiebreaker key is (9,)
    assert ranked.category == HandCategory.FOUR_OF_A_KIND
    assert ranked.tiebreaker_key == (9,)


def test_game_be_004_1_s1_regular_straight_classified_with_correct_key():
    """GAME-BE-004.1-S1: Regular straight classified with correct key"""
    # GIVEN a Hand built directly with 4S 5H 6C 7D 8S (straight 4 to 8)
    hand = _hand(
        [
            Card(Rank.FOUR, Suit.SPADES),
            Card(Rank.FIVE, Suit.HEARTS),
            Card(Rank.SIX, Suit.CLUBS),
            Card(Rank.SEVEN, Suit.DIAMONDS),
            Card(Rank.EIGHT, Suit.SPADES),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT and the tiebreaker key is
    # (8, 7, 6, 5, 4)
    assert ranked.category == HandCategory.STRAIGHT
    assert ranked.tiebreaker_key == (8, 7, 6, 5, 4)


def test_game_be_004_1_s2_ace_low_straight_classified_with_wheel_key():
    """GAME-BE-004.1-S2: Ace-low straight classified with key (5, 4, 3, 2, 1)"""
    # GIVEN a Hand built directly with AH 2D 3S 4C 5H
    # (ranks [14, 2, 3, 4, 5], the wheel per ADR-006)
    hand = _hand(
        [
            Card(Rank.ACE, Suit.HEARTS),
            Card(Rank.TWO, Suit.DIAMONDS),
            Card(Rank.THREE, Suit.SPADES),
            Card(Rank.FOUR, Suit.CLUBS),
            Card(Rank.FIVE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT and the tiebreaker key is
    # (5, 4, 3, 2, 1): the Ace counts as 1 (ADR-006)
    assert ranked.category == HandCategory.STRAIGHT
    assert ranked.tiebreaker_key == (5, 4, 3, 2, 1)


def test_game_be_004_1_s3_wrap_around_k_a_2_3_4_is_high_card_not_a_straight():
    """GAME-BE-004.1-S3: Wrap-around K-A-2-3-4 is High Card, not a Straight"""
    # GIVEN a Hand built directly with KH AD 2S 3C 4H
    # (ranks sorted: [14, 13, 4, 3, 2], not the wheel [14, 5, 4, 3, 2])
    hand = _hand(
        [
            Card(Rank.KING, Suit.HEARTS),
            Card(Rank.ACE, Suit.DIAMONDS),
            Card(Rank.TWO, Suit.SPADES),
            Card(Rank.THREE, Suit.CLUBS),
            Card(Rank.FOUR, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is HIGH_CARD (the wrap-around is not a straight)
    # and the tiebreaker key is (14, 13, 4, 3, 2)
    assert ranked.category == HandCategory.HIGH_CARD
    assert ranked.tiebreaker_key == (14, 13, 4, 3, 2)


def test_game_be_003_2_s2_three_rank_comes_first_regardless_of_card_order():
    """GAME-BE-003.2-S2: Three-rank comes first regardless of card order"""
    # GIVEN a Hand built directly with KS KC 2H KD 2S
    # (pair 2s dealt before the third King)
    hand = _hand(
        [
            Card(Rank.KING, Suit.SPADES),
            Card(Rank.KING, Suit.CLUBS),
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.KING, Suit.DIAMONDS),
            Card(Rank.TWO, Suit.SPADES),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is FULL_HOUSE and the tiebreaker key is (13, 2)
    # three-rank (King=13) comes first, pair-rank (2) second,
    # regardless of card order in the input
    assert ranked.category == HandCategory.FULL_HOUSE
    assert ranked.tiebreaker_key == (13, 2)


def test_game_be_004_1_s4_ace_high_straight_classified_with_ace_as_high_card():
    """GAME-BE-004.1-S4: Ace-high straight classified with Ace as the high card"""
    # GIVEN a Hand built directly with TS JH QC KD AH (ranks [10, 11, 12, 13, 14])
    hand = _hand(
        [
            Card(Rank.TEN, Suit.SPADES),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.QUEEN, Suit.CLUBS),
            Card(Rank.KING, Suit.DIAMONDS),
            Card(Rank.ACE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT and the tiebreaker key is
    # (14, 13, 12, 11, 10), the Ace counting as the high card
    assert ranked.category == HandCategory.STRAIGHT
    assert ranked.tiebreaker_key == (14, 13, 12, 11, 10)


def test_game_be_004_2_s1_flush_classified_with_correct_key():
    """GAME-BE-004.2-S1: Flush classified with correct key"""
    # GIVEN a Hand built directly with 2H 4H 8H JH AH (all Hearts,
    # non-consecutive)
    hand = _hand(
        [
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.FOUR, Suit.HEARTS),
            Card(Rank.EIGHT, Suit.HEARTS),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.ACE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is FLUSH and the tiebreaker key is the five
    # ranks in descending order (same structure as High Card)
    assert ranked.category == HandCategory.FLUSH
    assert ranked.tiebreaker_key == (14, 11, 8, 4, 2)


def test_game_be_004_2_s2_card_order_does_not_affect_the_key():
    """GAME-BE-004.2-S2: Card order in input does not affect the key"""
    # GIVEN the same five cards as GAME-BE-004.2-S1 in the order
    # AH 2H JH 8H 4H (all Hearts, shuffled)
    hand = _hand(
        [
            Card(Rank.ACE, Suit.HEARTS),
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.EIGHT, Suit.HEARTS),
            Card(Rank.FOUR, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the tiebreaker key is the five ranks descending, unchanged
    # from the sorted-deal order of GAME-BE-004.2-S1
    assert ranked.category == HandCategory.FLUSH
    assert ranked.tiebreaker_key == (14, 11, 8, 4, 2)


def test_game_be_005_1_s1_straight_flush_classified_with_correct_key():
    """GAME-BE-005.1-S1: Straight Flush classified with correct key"""
    # GIVEN a Hand built directly with 5H 6H 7H 8H 9H
    # (all Hearts, consecutive 5 to 9)
    hand = _hand(
        [
            Card(Rank.FIVE, Suit.HEARTS),
            Card(Rank.SIX, Suit.HEARTS),
            Card(Rank.SEVEN, Suit.HEARTS),
            Card(Rank.EIGHT, Suit.HEARTS),
            Card(Rank.NINE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT_FLUSH and the tiebreaker key is
    # (9, 8, 7, 6, 5)
    assert ranked.category == HandCategory.STRAIGHT_FLUSH
    assert ranked.tiebreaker_key == (9, 8, 7, 6, 5)


def test_game_be_005_1_s2_royal_flush_classified_with_empty_key():
    """GAME-BE-005.1-S2: Royal Flush classified with empty key (QS-2)"""
    # GIVEN a Hand built directly with TH JH QH KH AH
    # (all Hearts, 10-J-Q-K-A)
    hand = _hand(
        [
            Card(Rank.TEN, Suit.HEARTS),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.QUEEN, Suit.HEARTS),
            Card(Rank.KING, Suit.HEARTS),
            Card(Rank.ACE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is ROYAL_FLUSH, not STRAIGHT_FLUSH, and the
    # tiebreaker key is empty (ADR-004)
    assert ranked.category == HandCategory.ROYAL_FLUSH
    assert ranked.tiebreaker_key == ()


def test_game_be_005_1_s3_king_high_suited_straight_is_not_royal():
    """GAME-BE-005.1-S3: King-high same-suit straight is Straight Flush"""
    # GIVEN a Hand built directly with 9H TH JH QH KH
    # (all Hearts, 9-10-J-Q-K)
    hand = _hand(
        [
            Card(Rank.NINE, Suit.HEARTS),
            Card(Rank.TEN, Suit.HEARTS),
            Card(Rank.JACK, Suit.HEARTS),
            Card(Rank.QUEEN, Suit.HEARTS),
            Card(Rank.KING, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT_FLUSH, not ROYAL_FLUSH, and the
    # tiebreaker key is (13, 12, 11, 10, 9)
    assert ranked.category == HandCategory.STRAIGHT_FLUSH
    assert ranked.tiebreaker_key == (13, 12, 11, 10, 9)


def test_game_be_005_1_s4_suited_wheel_is_a_straight_flush():
    """GAME-BE-005.1-S4: Suited wheel is a Straight Flush with key (5,4,3,2,1)"""
    # GIVEN a Hand built directly with AH 2H 3H 4H 5H
    # (all Hearts, A-2-3-4-5)
    hand = _hand(
        [
            Card(Rank.ACE, Suit.HEARTS),
            Card(Rank.TWO, Suit.HEARTS),
            Card(Rank.THREE, Suit.HEARTS),
            Card(Rank.FOUR, Suit.HEARTS),
            Card(Rank.FIVE, Suit.HEARTS),
        ]
    )

    # WHEN rank_hand is called
    ranked = rank_hand(hand)

    # THEN the category is STRAIGHT_FLUSH with the Ace counted as 1
    # (ADR-006): key (5, 4, 3, 2, 1)
    assert ranked.category == HandCategory.STRAIGHT_FLUSH
    assert ranked.tiebreaker_key == (5, 4, 3, 2, 1)


def test_game_be_005_2_s1_table_entries_for_straight_flush_and_royal_flush():
    """GAME-BE-005.2-S1: Table entries for Straight Flush and Royal Flush"""
    # GIVEN the primary-rank table in ranker
    # WHEN it is read for STRAIGHT_FLUSH and ROYAL_FLUSH
    # THEN STRAIGHT_FLUSH maps to 1 and ROYAL_FLUSH maps to 0
    assert PRIMARY_RANKS[HandCategory.STRAIGHT_FLUSH] == 1
    assert PRIMARY_RANKS[HandCategory.ROYAL_FLUSH] == 0
