import io

from poker_hands.cli import main


def test_game_fe_001_2_s1_one_line_in_one_verdict_out():
    """GAME-FE-001.2-S1: One line in, one verdict out"""
    # GIVEN stdin holds the line
    # "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"
    stdin = io.StringIO("Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n")
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds exactly one line:
    # "White wins. - with high card: Ace"
    assert stdout.getvalue() == "White wins. - with high card: Ace\n"


def test_game_fe_001_2_s2_several_lines_produce_verdicts_in_order():
    """GAME-FE-001.2-S2: Several lines produce verdicts in order"""
    # GIVEN stdin holds kata sample lines 1, 3 and 4 in that order
    stdin = io.StringIO(
        "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n"
        "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KH\n"
        "Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH\n"
    )
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds three lines in the same order
    assert stdout.getvalue() == (
        "White wins. - with high card: Ace\n"
        "Black wins. - with high card: 9\n"
        "Tie.\n"
    )
