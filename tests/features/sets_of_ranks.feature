Feature: GAME-STORY-003 Sets of equal ranks

  Scenario: GAME-STORY-003-S1 Full House beats Flush
    Given the program is started with "python3 -m poker_hands"
    When the line "Black: 2H 4S 4C 2D 4H  White: 2S 8S AS QS 3S" is sent on stdin
    Then stdout contains exactly "Black wins. - with full house: 4 over 2"
