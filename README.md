# Poker Hands

A command-line program that compares two five-card poker hands and tells you
who wins and why. It solves the Poker Hands coding kata, and it was built
end to end with AI agents and strict TDD/BDD as the final project of the
course "Agentic SDLC: Building a Software Factory".

Documentation site: <https://resetarp.github.io/agentic-sdlc-petar-resetar/>

## What it does

Each input line holds two hands. The program ranks both, compares them and
prints one verdict per line:

```text
$ printf 'Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH\nBlack: 2H 4S 4C 2D 4H  White: 2S 8S AS QS 3S\n' \
    | docker run --rm -i kata-tests python3 -m poker_hands
White wins. - with high card: Ace
Black wins. - with full house: 4 over 2
```

- Cards are a value (`2 3 4 5 6 7 8 9 T J Q K A`) followed by a suit
  (`C D H S`).
- All ten categories are supported, from High Card to Royal Flush, including
  the Ace-low straight A-2-3-4-5 (the "wheel").
- Equal categories are decided by the ranks that make up the hand, then by
  kickers: `Black wins. - with pair: 5, high card: King`.
- Bad input never crashes the program. A malformed line gets one error line,
  for example `Error: invalid input - duplicate card KD in both Black and White hands.`,
  and processing continues with the next line. Blank lines are skipped.

## Prerequisites

To build, run and test the kata you only need **Git** and **Docker**.
Everything else (Python, pytest, pytest-bdd) lives inside the Docker image.

**Docker**

- Linux: install Docker Engine for your distribution, following
  <https://docs.docker.com/engine/install/>. To run `docker` without `sudo`,
  add yourself to the `docker` group and log out and back in
  (<https://docs.docker.com/engine/install/linux-postinstall/>):

  ```bash
  sudo usermod -aG docker "$USER"
  ```

- macOS and Windows: install Docker Desktop from
  <https://docs.docker.com/desktop/> and start it. On Windows, Docker Desktop
  uses WSL 2; run the commands below in a WSL or Git Bash shell.

Check that Docker works:

```bash
docker --version
docker run --rm hello-world
```

**Git**

Install Git from <https://git-scm.com/downloads> (on Linux, use your package
manager, e.g. `sudo apt install git`), then clone the repository:

```bash
git clone https://github.com/resetarp/agentic-sdlc-petar-resetar.git
cd agentic-sdlc-petar-resetar
```

**Optional**

| Tool | Needed for |
|------|------------|
| Python 3.12 or newer and `pip` (<https://www.python.org/downloads/>) | Running the kata or the tests without Docker, and building the documentation site locally |
| `pre-commit` (`pip install pre-commit`, then `pre-commit install --hook-type pre-commit --hook-type commit-msg`) | Contributing: runs formatting, linting, security checks, the commit-message check and the Docker test run on every commit |
| Java and PlantUML (`plantuml.jar` in `~/.local/share/plantuml/`, from <https://plantuml.com/download>) | Contributing changes to the diagrams: the pre-commit hook regenerates the SVGs from staged `.puml` files |

## Build and run

Build the image once:

```bash
docker build -t kata-tests .
```

Play games by piping lines into the program (or type them interactively and
end with Ctrl-D):

```bash
echo "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH" | docker run --rm -i kata-tests python3 -m poker_hands
docker run --rm -i kata-tests python3 -m poker_hands
```

`examples/games.txt` holds a ready-made batch: the kata's four sample
games, a Royal Flush, the Ace-low straight, a kicker decision, a blank line
and several malformed lines, followed by one more valid game to show that
processing continues after errors:

```bash
docker run --rm -i kata-tests python3 -m poker_hands < examples/games.txt
```

Without Docker (Python 3.12, no third-party packages needed to run):

```bash
PYTHONPATH=src python3 -m poker_hands < examples/games.txt
```

## Run the tests

The image's default command runs the whole suite (unit tests plus the
Gherkin acceptance scenarios) and exits non-zero if anything fails:

```bash
docker run --rm kata-tests
```

Locally:

```bash
pip install -r requirements.txt
pytest
```

Every test is named after the scenario it implements, for example
`test_game_story_004_s4_wheel_loses_to_the_lowest_regular_straight_adr_006`,
so each one traces back to a user story in `docs/user-stories/`.

## Tech stack

| Area | Choice |
|------|--------|
| Language | Python 3.12, standard library only (ADR-001) |
| Tests | pytest, pytest-bdd (Gherkin feature files in `tests/features/`) |
| Build and test environment | Docker (`python:3.12-slim`) |
| CI | GitHub Actions: build the image and run the suite on every push |
| Code quality | pre-commit: black, isort, ruff, bandit, detect-secrets, commit-message check, Docker test run |
| Documentation | arc42 + C4 (PlantUML), Sphinx with MyST, deployed to GitHub Pages |
| AI agents | Kiro agents in `.kiro/agents/` |

## Architecture

The program is a short pipeline of small modules (arc42 Ch 5):

```text
stdin -> cli -> parser -> hand -> ranker -> comparator -> formatter -> cli -> stdout
```

| Module | Responsibility |
|--------|----------------|
| `card` | `Rank` and `Suit` enums and the immutable `Card` |
| `hand` | A player's five cards; enforces the five-card rule |
| `parser` | Turns a text line into two `Hand`s; all input validation lives here (ADR-005) |
| `ranker` | Classifies a hand into one of ten categories and builds its tiebreaker key |
| `comparator` | Decides the winner and the deciding rank(s) and kicker |
| `formatter` | Writes the verdict in the kata's exact wording |
| `cli` | Reads stdin, prints verdicts and error lines, never shows a stack trace |

The full arc42 documentation is in
[`docs/architecture/`](docs/architecture/01-introduction-and-goals.md),
including the decisions behind the tricky rules: the wheel counts the Ace as
1 (ADR-006) and every Royal Flush ties (ADR-004).

## How it was built

Each stage of the course added an AI agent, and the final project used all of
them:

| Agent | Role |
|-------|------|
| `git-agent` | Issues, branches, Conventional Commits with issue references, pull requests |
| `architecture-agent` | arc42 chapters and C4 diagrams |
| `requirements-agent` | User stories and Given/When/Then scenarios, prioritized by Pareto analysis |
| `cicd-agent` | Dockerfile, CI workflow and pre-commit hooks |
| `tdd-bdd-agent` | One scenario at a time: failing test, minimal code, refactor, commit |
| `orchestrator-agent` | Picks the next scenario, delegates it, and checks the result with `scripts/orchestrator-verify.sh` |

The commit history shows the TDD cycle: every scenario has its own commit
naming its Scenario ID, and every test that passed on its first run records
in its commit body how it was proven to fail.

## Project structure

```text
.
├── src/poker_hands/       # The program (card, hand, parser, ranker, comparator, formatter, cli)
├── tests/                 # Unit tests and pytest-bdd step bindings
│   └── features/          # Gherkin acceptance scenarios, one file per story
├── docs/
│   ├── architecture/      # arc42 chapters and C4/PlantUML diagrams
│   ├── user-stories/      # Story inventory and the GAME and INPUT story bundles
│   ├── conf.py, index.rst # Sphinx site configuration
│   └── requirements.txt   # Sphinx dependencies
├── examples/games.txt     # Sample input batch for trying the program
├── scripts/               # Orchestrator verification and git hook scripts
├── .kiro/agents/          # AI agent definitions and prompts
├── .github/workflows/     # CI (tests) and documentation deployment
├── Dockerfile             # Build and test environment
└── requirements.txt       # Test dependencies (pytest, pytest-bdd)
```

To build the documentation site locally:

```bash
pip install -r docs/requirements.txt
cd docs && make html
```

## Course progress

- [x] Module 1: Git - workflow agent
- [x] Module 2: Software Architecture - arc42 design agent
- [x] Module 3: Software Requirements - user story derivation agent
- [x] Module 4: CI/CD - deployment pipeline agent
- [x] Module 5: TDD/BDD - multi-agent test system
- [ ] Module 6: Final Project - individual kata using all agents (in review)

## Author

Petar Rešetar ([resetarp](https://github.com/resetarp))

## License

[MIT](https://github.com/resetarp/agentic-sdlc-petar-resetar/blob/main/LICENSE)
