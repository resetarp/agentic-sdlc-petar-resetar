"""Parse the kata input line into Hand objects (Ch 5.3, ADR-005)."""

from poker_hands.card import Card, Rank, Suit
from poker_hands.hand import Hand

_RANKS = {
    "2": Rank.TWO,
    "3": Rank.THREE,
    "4": Rank.FOUR,
    "5": Rank.FIVE,
    "6": Rank.SIX,
    "7": Rank.SEVEN,
    "8": Rank.EIGHT,
    "9": Rank.NINE,
    "T": Rank.TEN,
    "J": Rank.JACK,
    "Q": Rank.QUEEN,
    "K": Rank.KING,
    "A": Rank.ACE,
}
_SUITS = {
    "C": Suit.CLUBS,
    "D": Suit.DIAMONDS,
    "H": Suit.HEARTS,
    "S": Suit.SPADES,
}


def _parse_card(token: str) -> Card:
    if len(token) == 2 and token[0] in _RANKS and token[1] in _SUITS:
        return Card(_RANKS[token[0]], _SUITS[token[1]])
    raise ValueError(f"unrecognised card token: {token!r}")


def parse_line(line: str) -> tuple[Hand, Hand]:
    """Split a kata line into the Black and White hands."""
    text = line.strip()
    halves = text.split("  ")
    if len(halves) != 2:
        # Quote the line without its line ending (Ch 8.2).
        raise ValueError(f"input line must hold two hands: {text!r}")

    hands = []
    owners: dict[str, str] = {}
    for half in halves:
        parts = half.split()
        if not parts or ":" not in parts[0]:
            raise ValueError(f"player name must end with a colon: {half!r}")
        player, _ = parts[0].split(":", 1)
        if not player:
            raise ValueError(f"player name must not be empty: {half!r}")
        if hands and hands[0].player == player:
            # Each verdict must name exactly one hand (Ch 8.3 rule 5).
            raise ValueError(f"both hands belong to {player}")
        tokens = parts[1:]
        cards = [_parse_card(token) for token in tokens]
        hands.append(Hand(player, cards))
        for token in tokens:
            # A single 52-card deck holds each card once, so a card may
            # not repeat within a hand or across both (Ch 8.3 rule 4).
            owner = owners.setdefault(token, player)
            if tokens.count(token) > 1:
                raise ValueError(f"duplicate card {token} in {player} hand")
            if owner != player:
                raise ValueError(
                    f"duplicate card {token} in both {owner} and {player} hands"
                )

    black, white = hands
    return black, white
