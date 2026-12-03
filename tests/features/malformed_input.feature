Feature: INPUT-STORY-001 Reject malformed input with a clear message

  Scenario: INPUT-STORY-001-S1 Too few cards (Ch 6.3)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly "Error: invalid input - Black hand must contain exactly 5 cards, got 3."
    And no verdict is printed
