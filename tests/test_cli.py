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
