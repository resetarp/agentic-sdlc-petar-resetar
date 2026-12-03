Feature: INPUT-STORY-002 Keep processing after a bad line

  Scenario: INPUT-STORY-002-S1 Bad line between two good lines
    Given the program is started with "python3 -m poker_hands"
    When the lines "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S  White: 2C 3H 4S 8C AH|Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH" are sent on stdin
    Then stdout holds the lines "White wins. - with high card: Ace|Error: invalid input - Black hand must contain exactly 5 cards, got 3.|Tie."
