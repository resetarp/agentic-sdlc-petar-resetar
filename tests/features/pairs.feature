Feature: GAME-STORY-002 Decide the winner with pairs

  Scenario: GAME-STORY-002-S1 Pair beats High Card
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4S 4C 3D 5H  White: 2C 8D AS QH 3S" is sent on stdin
    Then stdout contains exactly "Black wins. - with pair: 4"

  Scenario: GAME-STORY-002-S2 Two Pairs beats Pair
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4S 4C 2D KH  White: 3C 3H 8D QS 7H" is sent on stdin
    Then stdout contains exactly "Black wins. - with two pairs: 4 and 2"

  Scenario: GAME-STORY-002-S3 Higher pair wins
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: KC KH 3D 5S 8C  White: QS QD 3H 5C 7D" is sent on stdin
    Then stdout contains exactly "Black wins. - with pair: King"

  Scenario: GAME-STORY-002-S4 Same pair winner decided by kicker
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 5S 5H KD 8C 3H  White: 5C 5D QS 8H 3D" is sent on stdin
    Then stdout contains exactly "Black wins. - with pair: 5, high card: King"

  Scenario: GAME-STORY-002-S5 Higher top pair wins in Two Pairs
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: JS JH 3S 3H KC  White: 9S 9H 8S 8H AC" is sent on stdin
    Then stdout contains exactly "Black wins. - with two pairs: Jack and 3"

  Scenario: GAME-STORY-002-S6 Same two pairs winner decided by kicker
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: JS JH 8S 8H 3C  White: JC JD 8C 8D 2H" is sent on stdin
    Then stdout contains exactly "Black wins. - with two pairs: Jack and 8, high card: 3"

  Scenario: GAME-STORY-002-S7 Identical Two Pairs hands are a tie
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 9S 9H 5S 5H KC  White: 9C 9D 5C 5D KH" is sent on stdin
    Then stdout contains exactly "Tie."

  Scenario: GAME-STORY-002-S8 Same top pair decided by the lower pair
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: KH KD 5S 5C 3D  White: KC KS 4H 4D AH" is sent on stdin
    Then stdout contains exactly "Black wins. - with two pairs: King and 5"

  Scenario: GAME-STORY-002-S9 Same pair decided by the last kicker
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 5H 5D KS 9C 3D  White: 5C 5S KH 9H 2H" is sent on stdin
    Then stdout contains exactly "Black wins. - with pair: 5, high card: 3"
