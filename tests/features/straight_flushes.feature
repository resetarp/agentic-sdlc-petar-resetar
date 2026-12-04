Feature: GAME-STORY-005 Straight flushes and royal flush

  Scenario: GAME-STORY-005-S1 Straight Flush beats Flush
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 5H 6H 7H 8H 9H  White: 2D 5D 8D JD KD" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight flush: 9"

  Scenario: GAME-STORY-005-S2 Royal Flush beats Straight Flush (QS-2)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: TH JH QH KH AH  White: 9S TS JS QS KS" is sent on stdin
    Then stdout contains exactly "Black wins. - with royal flush"

  Scenario: GAME-STORY-005-S3 Higher Straight Flush wins
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 9H TH JH QH KH  White: 4D 5D 6D 7D 8D" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight flush: King"

  Scenario: GAME-STORY-005-S4 Two Royal Flushes are a tie (QS-3)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: TH JH QH KH AH  White: TC JC QC KC AC" is sent on stdin
    Then stdout contains exactly "Tie."

  Scenario: GAME-STORY-005-S5 Two equal Straight Flushes are a tie (QS-3)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 5H 6H 7H 8H 9H  White: 5D 6D 7D 8D 9D" is sent on stdin
    Then stdout contains exactly "Tie."

  Scenario: GAME-STORY-005-S6 Suited wheel beats Four of a Kind
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: AH 2H 3H 4H 5H  White: 9S 9D 9C 9H KD" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight flush: 5"

  Scenario: GAME-STORY-005-S7 Suited wheel is the lowest Straight Flush
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2D 3D 4D 5D 6D  White: AH 2H 3H 4H 5H" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight flush: 6"
