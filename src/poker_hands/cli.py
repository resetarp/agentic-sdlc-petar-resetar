"""Command-line entry point (Ch 5.3, Ch 8.2, Ch 8.5).

Only `cli` writes to stdout. Dependencies (input and output streams)
are passed in so the module can be tested with injected buffers.
"""

import sys

from poker_hands.comparator import compare
from poker_hands.formatter import format_result
from poker_hands.parser import parse_line
from poker_hands.ranker import rank_hand


def main(stdin=sys.stdin, stdout=sys.stdout, rank=rank_hand) -> None:
    """Read game lines from stdin and write one verdict per line."""
    for line in stdin:
        if not line.strip():
            # Blank or whitespace-only lines are skipped (Ch 8.2).
            continue
        try:
            black, white = parse_line(line)
        except ValueError as error:
            # A rejected line becomes one error line (Ch 8.2).
            print(f"Error: invalid input - {error}.", file=stdout)
            continue
        try:
            result = compare(rank(black), rank(white))
        except Exception as error:  # noqa: BLE001
            # Any other failure is reported for its line only, never as a
            # stack trace (Ch 8.2 "Any other unexpected exception").
            print(f"Error: {error}", file=stdout)
            continue
        print(format_result(result), file=stdout)
