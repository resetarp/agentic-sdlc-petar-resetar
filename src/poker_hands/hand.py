import dataclasses

from poker_hands.card import Card


@dataclasses.dataclass(frozen=True)
class Hand:
    player: str
    cards: tuple[Card, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "cards", tuple(self.cards))
