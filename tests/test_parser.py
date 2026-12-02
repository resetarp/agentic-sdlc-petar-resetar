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
