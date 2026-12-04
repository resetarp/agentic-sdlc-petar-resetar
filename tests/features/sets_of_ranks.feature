Feature: GAME-STORY-003 Sets of equal ranks

  Scenario: GAME-STORY-003-S1 Full House beats Flush
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4S 4C 2D 4H  White: 2S 8S AS QS 3S" is sent on stdin
    Then stdout contains exactly "Black wins. - with full house: 4 over 2"

  Scenario: GAME-STORY-003-S2 Three of a Kind beats Two Pairs
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 7H 7D 7S KH 3C  White: AS AH 9S 9H QC" is sent on stdin
    Then stdout contains exactly "Black wins. - with three of a kind: 7"

  Scenario: GAME-STORY-003-S3 Four of a Kind beats Full House
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 9S 9H 9C 9D KH  White: 3H 3D 3C KS KD" is sent on stdin
    Then stdout contains exactly "Black wins. - with four of a kind: 9"

  Scenario: GAME-STORY-003-S4 Higher three-rank decides between Full Houses
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: KH KD KC 2S 2H  White: QS QH QC AH AD" is sent on stdin
    Then stdout contains exactly "Black wins. - with full house: King over 2"

  Scenario: GAME-STORY-003-S5 Higher three-rank decides between Three of a Kind hands
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 8H 8D 8S KH 3C  White: 6C 6S 6H QD 2S" is sent on stdin
    Then stdout contains exactly "Black wins. - with three of a kind: 8"

  Scenario: GAME-STORY-003-S6 Higher quad rank decides between Four of a Kind hands
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 9S 9H 9C 9D KH  White: 6S 6H 6C 6D AS" is sent on stdin
    Then stdout contains exactly "Black wins. - with four of a kind: 9"
