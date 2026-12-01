"""Domain model types shared by the pipeline (Ch 8.1)."""

import dataclasses
from enum import IntEnum

from poker_hands.hand import Hand


class HandCategory(IntEnum):
    HIGH_CARD = 1
    PAIR = 2
    TWO_PAIRS = 3
    THREE_OF_A_KIND = 4
    STRAIGHT = 5
    FLUSH = 6
    FULL_HOUSE = 7
    FOUR_OF_A_KIND = 8
    STRAIGHT_FLUSH = 9
    ROYAL_FLUSH = 10


@dataclasses.dataclass(frozen=True)
class RankedHand:
    hand: Hand
    category: HandCategory
    tiebreaker_key: tuple[int, ...]

    @property
    def player(self) -> str:
        return self.hand.player
