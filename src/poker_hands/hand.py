import dataclasses
from collections.abc import Sequence

from poker_hands.card import Card


@dataclasses.dataclass(frozen=True)
class Hand:
    player: str
    cards: tuple[Card, ...]

    def __init__(self, player: str, cards: Sequence[Card]) -> None:
        object.__setattr__(self, "player", player)
        object.__setattr__(self, "cards", tuple(cards))
