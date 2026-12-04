import pytest

from poker_hands.card import Card, Rank, Suit
from poker_hands.parser import parse_line


def test_game_be_001_3_s1_kata_line_is_parsed():
    """GAME-BE-001.3-S1: Kata line is parsed"""
    # GIVEN the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    black, white = parse_line(line)

    # THEN the first hand belongs to "Black" with 2H first, the second to
    # "White" with AH last
    assert black.player == "Black"
    assert black.cards[0] == Card(Rank.TWO, Suit.HEARTS)
    assert white.player == "White"
    assert white.cards[-1] == Card(Rank.ACE, Suit.HEARTS)


def test_game_be_001_3_s2_ten_is_written_as_t():
    """GAME-BE-001.3-S2: Ten is written as T"""
    # GIVEN a line where Black holds TS
    line = "Black: 2H 3D 5S 9C TS  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    black, _ = parse_line(line)

    # THEN Black's hand contains Card(Rank.TEN, Suit.SPADES)
    assert Card(Rank.TEN, Suit.SPADES) in black.cards


def test_input_be_001_1_s1_second_hand_missing():
    """INPUT-BE-001.1-S1: Second hand missing"""
    # GIVEN the line "Black: 2H 3D 5S 9C KD"
    line = "Black: 2H 3D 5S 9C KD"

    # WHEN parse_line is called
    # THEN a ValueError is raised
    with pytest.raises(ValueError):
        parse_line(line)


def test_input_be_001_1_s2_colon_after_player_name_missing():
    """INPUT-BE-001.1-S2: Colon after the player name missing"""
    # GIVEN the line "Black 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"
    line = "Black 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised
    with pytest.raises(ValueError):
        parse_line(line)


def test_input_be_001_2_s1_ten_written_as_10():
    """INPUT-BE-001.2-S1: Ten written as 10"""
    # GIVEN the line "Black: 2H 3D 5S 9C 10D  White: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S 9C 10D  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised and its message contains "10D"
    with pytest.raises(ValueError, match="10D"):
        parse_line(line)


def test_input_be_001_2_s2_unknown_suit_letter():
    """INPUT-BE-001.2-S2: Unknown suit letter"""
    # GIVEN the line "Black: 2H 3D 5S 9C KX  White: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S 9C KX  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised and its message contains "KX"
    with pytest.raises(ValueError, match="KX"):
        parse_line(line)


def test_input_be_001_2_s3_lowercase_card_is_not_in_the_notation():
    """INPUT-BE-001.2-S3: Lowercase card is not in the notation"""
    # GIVEN the line "Black: 2H 3D 5S 9C kd  White: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S 9C kd  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised and its message contains "kd"
    with pytest.raises(ValueError, match="kd"):
        parse_line(line)


def test_input_be_001_3_s1_three_cards():
    """INPUT-BE-001.3-S1: Three cards (Ch 6.3)"""
    # GIVEN the line "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised with the exact message
    with pytest.raises(ValueError) as error:
        parse_line(line)
    assert str(error.value) == "Black hand must contain exactly 5 cards, got 3"


def test_input_be_001_3_s2_six_cards_in_the_second_hand():
    """INPUT-BE-001.3-S2: Six cards in the second hand"""
    # GIVEN the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH 7D"
    line = "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH 7D"

    # WHEN parse_line is called
    # THEN a ValueError is raised with the exact message
    with pytest.raises(ValueError) as error:
        parse_line(line)
    assert str(error.value) == "White hand must contain exactly 5 cards, got 6"


def test_input_be_001_4_s1_duplicate_within_one_hand():
    """INPUT-BE-001.4-S1: Duplicate within one hand"""
    # GIVEN the line "Black: 2H 4S 4C 3D 4S  White: 2C 3H 4H 8C AH"
    line = "Black: 2H 4S 4C 3D 4S  White: 2C 3H 4H 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised and its message contains "4S"
    with pytest.raises(ValueError, match="4S"):
        parse_line(line)


def test_input_be_001_4_s2_same_card_in_both_hands():
    """INPUT-BE-001.4-S2: Same card in both hands"""
    # GIVEN the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KD"
    line = "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KD"

    # WHEN parse_line is called
    # THEN a ValueError is raised naming KD and both players
    with pytest.raises(ValueError) as error:
        parse_line(line)
    message = str(error.value)
    assert "KD" in message
    assert "Black" in message
    assert "White" in message


def test_input_be_001_1_s3_message_quotes_the_line_without_its_line_ending():
    """INPUT-BE-001.1-S3: Error message quotes the line without its line ending"""
    # GIVEN the line "garbage" with its line ending, as cli reads it
    line = "garbage\n"

    # WHEN parse_line is called
    # THEN a ValueError is raised whose message quotes the line without
    # the line ending
    with pytest.raises(ValueError) as error:
        parse_line(line)
    assert str(error.value) == "input line must hold two hands: 'garbage'"


def test_input_be_001_5_s1_both_hands_with_the_same_player_name():
    """INPUT-BE-001.5-S1: Both hands with the same player name"""
    # GIVEN the line "Black: 2H 3D 5S 9C KD  Black: 2C 3H 4S 8C AH"
    line = "Black: 2H 3D 5S 9C KD  Black: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised with the exact message
    with pytest.raises(ValueError) as error:
        parse_line(line)
    assert str(error.value) == "both hands belong to Black"


def test_input_be_001_5_s2_empty_player_name():
    """INPUT-BE-001.5-S2: Empty player name"""
    # GIVEN the line ": 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"
    line = ": 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"

    # WHEN parse_line is called
    # THEN a ValueError is raised naming the hand with the empty name
    with pytest.raises(ValueError) as error:
        parse_line(line)
    assert str(error.value) == "player name must not be empty: ': 2H 3D 5S 9C KD'"
