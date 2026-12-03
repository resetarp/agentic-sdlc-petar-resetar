import io

from poker_hands.cli import main
from poker_hands.ranker import rank_hand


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


def test_input_fe_001_1_s1_parser_error_becomes_an_error_line():
    """INPUT-FE-001.1-S1: Parser error becomes an error line"""
    # GIVEN stdin holds the line "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH"
    stdin = io.StringIO("Black: 2H 3D 5S  White: 2C 3H 4S 8C AH\n")
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds exactly one line: the parser's message wrapped
    # as Ch 8.2 specifies
    assert stdout.getvalue() == (
        "Error: invalid input - Black hand must contain exactly 5 cards, got 3.\n"
    )


def test_input_fe_001_1_s2_valid_lines_are_unaffected():
    """INPUT-FE-001.1-S2: Valid lines are unaffected"""
    # GIVEN stdin holds the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH"
    stdin = io.StringIO("Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n")
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds exactly one line: "White wins. - with high card: Ace"
    assert stdout.getvalue() == "White wins. - with high card: Ace\n"


def test_input_fe_002_1_s1_error_line_then_a_verdict():
    """INPUT-FE-002.1-S1: Error line, then a verdict"""
    # GIVEN stdin holds a bad line followed by a good line
    stdin = io.StringIO(
        "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH\n"
        "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n"
    )
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds the error line, then the verdict
    assert stdout.getvalue() == (
        "Error: invalid input - Black hand must contain exactly 5 cards, got 3.\n"
        "White wins. - with high card: Ace\n"
    )


def test_input_fe_002_1_s2_blank_line_produces_no_output():
    """INPUT-FE-002.1-S2: Blank line produces no output"""
    # GIVEN stdin holds an empty line, a game line and an empty line
    stdin = io.StringIO("\nBlack: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n\n")
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout)

    # THEN stdout holds exactly one line: the verdict
    assert stdout.getvalue() == "White wins. - with high card: Ace\n"


def _ranker_failing_on_first_call():
    """A ranker double that raises RuntimeError("boom") on its first call
    (the first line's first hand) and ranks normally afterwards."""
    calls = []

    def rank(hand):
        calls.append(hand)
        if len(calls) == 1:
            raise RuntimeError("boom")
        return rank_hand(hand)

    return rank


def test_input_fe_002_2_s1_unexpected_exception_becomes_an_error_line():
    """INPUT-FE-002.2-S1: Unexpected exception becomes an error line"""
    # GIVEN main() is given a ranker that raises RuntimeError("boom") for
    # the first line only, and stdin holds two game lines
    stdin = io.StringIO(
        "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n"
        "Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH\n"
    )
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout, rank=_ranker_failing_on_first_call())

    # THEN stdout holds "Error: boom", then "Tie."
    assert stdout.getvalue() == "Error: boom\nTie.\n"


def test_input_fe_002_2_s2_no_stack_trace_for_an_unexpected_exception(capsys):
    """INPUT-FE-002.2-S2: No stack trace for an unexpected exception"""
    # GIVEN the setup from INPUT-FE-002.2-S1
    stdin = io.StringIO(
        "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\n"
        "Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH\n"
    )
    stdout = io.StringIO()

    # WHEN main() runs
    main(stdin, stdout, rank=_ranker_failing_on_first_call())

    # THEN neither stdout nor stderr contains "Traceback"
    captured = capsys.readouterr()
    assert "Traceback" not in stdout.getvalue()
    assert "Traceback" not in captured.err
