Feature: INPUT-STORY-001 Reject malformed input with a clear message

  Scenario: INPUT-STORY-001-S1 Too few cards (Ch 6.3)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly "Error: invalid input - Black hand must contain exactly 5 cards, got 3."
    And no verdict is printed

  Scenario: INPUT-STORY-001-S2 Too many cards
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD 7H  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly "Error: invalid input - Black hand must contain exactly 5 cards, got 6."
    And no verdict is printed

  Scenario: INPUT-STORY-001-S3 Ten written as 10 instead of T
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C 10D  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly one line
    And it starts with "Error: invalid input - "
    And it contains "10D"
    And no verdict is printed

  Scenario: INPUT-STORY-001-S4 Unknown suit
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KX  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly one line
    And it starts with "Error: invalid input - "
    And it contains "KX"
    And no verdict is printed

  Scenario: INPUT-STORY-001-S5 Duplicate card within one hand
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4S 4C 3D 4S  White: 2C 3H 4H 8C AH" is sent on stdin
    Then stdout contains exactly one line
    And it starts with "Error: invalid input - "
    And it contains "4S"
    And no verdict is printed

  Scenario: INPUT-STORY-001-S6 Same card in both hands
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KD" is sent on stdin
    Then stdout contains exactly one line
    And it starts with "Error: invalid input - "
    And it contains "KD"
    And it contains "Black"
    And it contains "White"
    And no verdict is printed

  Scenario: INPUT-STORY-001-S7 Line with only one hand
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD" is sent on stdin
    Then stdout contains exactly one line
    And it starts with "Error: invalid input - "
    And no verdict is printed

  Scenario: INPUT-STORY-001-S8 Both hands with the same player name
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD  Black: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly "Error: invalid input - both hands belong to Black."
    And no verdict is printed

  Scenario: INPUT-STORY-001-S9 Unreadable line is quoted without its line ending
    Given the program is started with "python3 -m poker_hands"
    When the line "garbage" is sent on stdin
    Then stdout contains exactly "Error: invalid input - input line must hold two hands: 'garbage'."
    And no verdict is printed
