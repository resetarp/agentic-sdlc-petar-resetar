Feature: GAME-STORY-001 Decide the winner by high card

  Scenario: GAME-STORY-001-S1 Higher top card wins
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH" is sent on stdin
    Then stdout contains exactly "White wins. - with high card: Ace"

  Scenario: GAME-STORY-001-S2 Equal top card decided by the next card
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C KH" is sent on stdin
    Then stdout contains exactly "Black wins. - with high card: 9"

  Scenario: GAME-STORY-001-S3 Same ranks in both hands is a tie
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 3D 5S 9C KD  White: 2D 3H 5C 9S KH" is sent on stdin
    Then stdout contains exactly "Tie."

  Scenario: GAME-STORY-001-S4 Decided by the lowest card
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4D 5S 9C KD  White: 3C 4H 5D 9S KH" is sent on stdin
    Then stdout contains exactly "White wins. - with high card: 3"
