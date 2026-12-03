# 8. Cross-Cutting Concepts

Cross-cutting concepts are patterns and rules that apply to more than one
component. Because Poker Hands is a small, single-process CLI with no network
or persistence, the set is deliberately minimal.

## 8.1 Domain Model

The shared vocabulary and type system used by every module:

| Type | Kind | Description |
|------|------|-------------|
| `Rank` | `IntEnum` (2-14) | Card face value; `Rank.TWO = 2` through `Rank.ACE = 14`. Integer value enables plain `>` / `<` comparison. |
| `Suit` | `IntEnum` | One of `CLUBS`, `DIAMONDS`, `HEARTS`, `SPADES`. Integer ordering is arbitrary; suits are only compared for equality (flush detection). |
| `Card` | frozen `dataclass` | A `(Rank, Suit)` pair. Immutable; hashable. |
| `Hand` | frozen `dataclass` | A player name and a `tuple[Card, ...]` of exactly 5 cards. |
| `HandCategory` | `IntEnum` (1-10) | Ten hand categories in rank order: `HIGH_CARD = 1`, `PAIR = 2`, `TWO_PAIRS = 3`, `THREE_OF_A_KIND = 4`, `STRAIGHT = 5`, `FLUSH = 6`, `FULL_HOUSE = 7`, `FOUR_OF_A_KIND = 8`, `STRAIGHT_FLUSH = 9`, `ROYAL_FLUSH = 10`. |
| `RankedHand` | frozen `dataclass` | The player name, the hand's `HandCategory` and a tiebreaker key `tuple[int, ...]`. It does not keep the cards: the comparator needs only the key. |
| `Result` | frozen `dataclass` | The winner's name, the winning `HandCategory`, `reason` (`tuple[Rank, ...]`) and `kicker` (`Rank` or `None`), or a tie flag. See "Result reason and kicker" below. |

All domain types live in `card` and `hand`; `HandCategory`, `RankedHand`, and
`Result` live in `ranker` and `comparator` respectively. No module outside the
domain layer re-defines these types.

### Result reason and kicker

The comparator computes why the winner won; the formatter only turns it into
text (TD-3). `Result` holds `Rank` values, never text.

Each tiebreaker key (Ch 4.4) starts with the category's *primary* ranks, the
ranks that make the combination, followed by kickers:

| Category | Primary ranks at the start of the key |
|----------|----------------------------------------|
| High Card, Flush | 0 (every card is a kicker) |
| Pair, Three of a Kind, Four of a Kind, Straight, Straight Flush | 1 |
| Two Pairs, Full House | 2 |
| Royal Flush | 0 (empty key) |

This table lives in `ranker` next to the key definitions; the comparator only
reads it, so it holds no poker rules of its own (Ch 5.3).

- `reason`: the winner's primary ranks. For a category with 0 primary ranks, it
  is the winner's rank at the first difference between the keys, or the
  winner's highest card when the categories differ. A Royal Flush's reason is
  always `()`.
- `kicker`: the winner's rank at the first difference when that difference
  falls after the primary ranks; otherwise `None`. Always `None` for categories
  with 0 primary ranks.

The formatter writes `<category>: <reason>`, then `, high card: <kicker>` when
`kicker` is set. Two primary ranks are written `<high> and <low>` for Two Pairs
and `<three> over <pair>` for Full House. A Royal Flush is written as
`royal flush` with no colon. Examples:

| Game | `reason`, `kicker` | Output |
|------|--------------------|--------|
| Full House beats Flush (Ch 6.1) | `(FOUR, TWO)`, `None` | `Black wins. - with full house: 4 over 2` |
| High Card decided by the second card | `(NINE,)`, `None` | `Black wins. - with high card: 9` |
| Both a pair of 5s, decided by a King | `(FIVE,)`, `KING` | `Black wins. - with pair: 5, high card: King` |

## 8.2 Error Handling

The system has one meaningful error path: invalid input from the user.

| Situation | Where detected | Behaviour |
|-----------|---------------|-----------|
| Line does not match the input pattern (Ch 8.3 rule 1) | `parser` | Raises `ValueError` quoting the line, or the hand that lacks its colon, without the line ending, e.g. `input line must hold two hands: 'garbage'`. |
| Empty player name, or both hands with the same name (Ch 8.3 rule 5) | `parser` | Raises `ValueError` naming the problem, e.g. `both hands belong to Black` or `player name must not be empty: ': 2H 3D 5S 9C KD'`. |
| Wrong number of cards in a hand | `hand` (raised while `parser` builds the `Hand`) | The `Hand` constructor raises `ValueError` with a message naming the player and the actual count, e.g. `Black hand must contain exactly 5 cards, got 3`. `parser` lets it propagate unchanged. |
| Unrecognised rank or suit token | `parser` | Raises `ValueError` naming the bad token. |
| Duplicate card, within one hand or shared by both hands | `parser` | Raises `ValueError` naming the duplicate card (and, when it is in both hands, both players). |
| Any other unexpected exception | `cli` | Caught by the top-level handler; prints `Error: <message>` to stdout and continues to the next line. |

Rules:
- Only `cli` writes to stdout; all inner components raise exceptions and never
  print directly.
- Errors are reported per line; a bad line does not abort processing of
  subsequent lines.
- No stack traces are shown to the user.
- A `ValueError` from `parser` is printed as `Error: invalid input - <message>.`
  (Ch 6.3). Any other exception is printed as `Error: <message>`.
- Blank or whitespace-only lines are skipped without any output.
- The process exits with status 0 once all input has been read, even if some
  lines produced error lines: errors are reported per line on stdout.

## 8.3 Validation

Input is validated once, at the system boundary: inside `parser` and the `Hand`
constructor it calls. No component after `parser` re-validates:

1. The input line matches the pattern `<Name>: C1 C2 C3 C4 C5  <Name>: C1 C2 C3 C4 C5`.
2. Each token is a valid `(Rank, Suit)` pair from the kata's notation.
3. Each hand contains exactly 5 cards. This rule is enforced by the `Hand`
   constructor (Ch 5.3 `hand`), which `parser` calls for each hand; `parser`
   does not count the cards a second time.
4. No card appears twice in the input line, whether within one hand or across both hands. Both hands are dealt from a single 52-card deck.
5. Both player names are non-empty and different from each other, so the
   verdict names exactly one hand.

After `parser` returns two `Hand` instances, all subsequent components can
treat their input as valid without defensive checks.

## 8.4 Immutability

All domain value objects (`Card`, `Hand`, `RankedHand`, `Result`) are frozen
`dataclass` instances. They are:

- Created once and never mutated.
- Safe to pass between functions without defensive copying.
- Hashable, so they can be used as dict keys or set members in tests.

## 8.5 Testability

Every component is independently testable because:

- Pure functions only: no global state, no I/O inside domain modules.
- Dependencies are passed in, not imported as singletons.
- `cli` is the only module that touches stdin/stdout; it is tested via subprocess
  or by dependency-injecting a string buffer.
- Gherkin feature files in `tests/features/` express acceptance criteria; step
  definitions in `tests/` wire them to the public API. Keeping feature files
  under `tests/` means the Docker image (`COPY tests/ tests/`), the CI path
  filter (`tests/**`) and the `docker-test` pre-commit hook pick them up
  without extra configuration.

## 8.6 Logging

No logging framework is used. The program is a short-lived CLI process; the
only output it produces is the result line (or an error message) written to
stdout. Adding a logging framework would exceed the complexity budget of the
kata.

## 8.7 Code Style Enforcement

Enforced automatically by the pre-commit hooks (`.pre-commit-config.yaml`) on
every commit. CI does not repeat these checks; it builds the Docker image and
runs the tests (Ch 7.3).

| Tool | Purpose | Configuration |
|------|---------|---------------|
| `ruff` | Linting (style, bugs, complexity) | `pyproject.toml` - rules E, F, W, I, N, UP, B, SIM |
| `black` | Formatting | `pyproject.toml` - line length 88, target Python 3.12 |
| `isort` | Import ordering | `pyproject.toml` - black-compatible profile |
