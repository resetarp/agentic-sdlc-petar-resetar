Feature: GAME-STORY-004 Straights and flushes

  Scenario: GAME-STORY-004-S1 Straight beats Three of a Kind
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 4S 5H 6C 7D 8S  White: 9H 9D 9C KS 2H" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight: 8"

  Scenario: GAME-STORY-004-S2 Flush beats Straight
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 8H JH QH AH  White: 3S 4D 5C 6H 7S" is sent on stdin
    Then stdout contains exactly "Black wins. - with flush: Ace"

  Scenario: GAME-STORY-004-S3 Ace-low straight (wheel) beats a Pair
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: AH 2D 3S 4C 5H  White: KC KH 7D 3D 9S" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight: 5"

  Scenario: GAME-STORY-004-S4 Wheel loses to the lowest regular straight (ADR-006)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2C 3D 4H 5S 6H  White: AH 2D 3S 4C 5H" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight: 6"

  Scenario: GAME-STORY-004-S5 Higher straight wins
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 9S TH JC QD KH  White: 4D 5H 6S 7C 8D" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight: King"

  Scenario: GAME-STORY-004-S6 Flush decided by second card
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: AH 9H 6H 4H 2H  White: AD 8D 6D 4D 2D" is sent on stdin
    Then stdout contains exactly "Black wins. - with flush: 9"

  Scenario: GAME-STORY-004-S7 Two equal straights are a tie (QS-3)
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 4S 5H 6C 7D 8S  White: 4D 5C 6H 7S 8H" is sent on stdin
    Then stdout contains exactly "Tie."

  Scenario: GAME-STORY-004-S8 Wrap-around K-A-2-3-4 is not a straight
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: KH AD 2S 3C 4H  White: QS JD 9C 7H 5D" is sent on stdin
    Then stdout contains exactly "Black wins. - with high card: Ace"

  Scenario: GAME-STORY-004-S9 Ace-high straight ranks Ace as the top card
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: TS JH QC KD AH  White: 9D TC JS QH KS" is sent on stdin
    Then stdout contains exactly "Black wins. - with straight: Ace"
