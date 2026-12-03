Feature: INPUT-STORY-002 Keep processing after a bad line

  Scenario: INPUT-STORY-002-S1 Bad line between two good lines
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH" are sent on stdin
    Then stdout holds the lines "White wins. - with high card: Ace|Error: invalid input - Black hand must contain exactly 5 cards, got 3.|Tie."

  Scenario: INPUT-STORY-002-S2 Several bad lines in a row
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KD|Black: 2H 3D 5S 9C KX  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KH" are sent on stdin
    Then stdout holds 3 lines
    And line 1 starts with "Error: invalid input - "
    And line 1 contains "KD"
    And line 2 starts with "Error: invalid input - "
    And line 2 contains "KX"
    And line 3 is "Black wins. - with high card: 9"

  Scenario: INPUT-STORY-002-S3 Bad last line
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD" are sent on stdin
    Then stdout holds 2 lines
    And line 1 is "White wins. - with high card: Ace"
    And line 2 starts with "Error: invalid input - "
    And the program ends after reading all input

  Scenario: INPUT-STORY-002-S4 No stack trace for bad input
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KD|Black: 2H 3D 5S 9C KX  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KH" are sent on stdin
    Then neither stdout nor stderr contains "Traceback"

  Scenario: INPUT-STORY-002-S5 Blank lines are skipped
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH||   |Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH" are sent on stdin
    Then stdout holds the lines "White wins. - with high card: Ace|Tie."

  Scenario: INPUT-STORY-002-S6 Exit status is 0 even when a line had an error
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH" are sent on stdin
    Then the process exits with status 0
