# 7. Deployment View

## 7.1 Overview

Poker Hands is a local CLI tool. There is no server, no cloud infrastructure,
and no network dependency. Deployment means building the Docker image from the
project's `Dockerfile` and running it, on a developer's machine or a CI runner
(Section 7.5, ADR-007). The image runs the test suite by default and can also
run the program.

## 7.2 Deployment Diagram

![Deployment Diagram](diagrams/deployment.svg)

PlantUML source: [diagrams/deployment.puml](diagrams/deployment.puml)

## 7.3 Environments

### Developer workstation

| Attribute | Detail |
|-----------|--------|
| OS | Any (Linux, macOS, Windows with WSL) |
| Python | 3.12 |
| Dependencies | `pytest`, `pytest-bdd` (dev-only); no runtime dependencies |
| Run program | `python3 -m poker_hands` or via console-script entry point |
| Run tests | `pytest` |
| Lint / format | `ruff check .`, `black --check .`, `isort --check .` |

### CI runner (e.g. GitHub Actions)

| Attribute | Detail |
|-----------|--------|
| OS | Ubuntu latest (or equivalent) |
| Python | 3.12, inside the Docker image (`python:3.12-slim`); not installed on the runner |
| Steps | `docker build -t kata-tests .` → verify image → `docker run --rm kata-tests` (pytest inside the container) |
| Artefacts | Docker image (built per run, not pushed); test output in the job log |
| Network access | None required at runtime; package install uses PyPI |

## 7.4 Installation Steps

The only required setup is Docker (Section 7.5). The virtual environment below
is optional, for fast feedback and editor tooling on the developer workstation.

```bash
# 1. Clone the repository
git clone <repo-url>
cd <repo>

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install development dependencies
pip install pytest pytest-bdd

# 4. Run the test suite
pytest

# 5. Run the program interactively
python3 -m poker_hands
```

## 7.5 Docker Image as the Build and Test Environment

The kata's only build artefact is a Docker image, built from the `Dockerfile`
in the project root (`python:3.12-slim`, dependencies from `requirements.txt`).
The image encapsulates the build and test environment so that tests behave the
same on a developer workstation, in the `docker-test` pre-commit hook and on
the CI runner.

```bash
# Build the image and run the test suite inside it
docker build -t kata-tests .
docker run --rm kata-tests

# Run the program inside the container
echo "Black: 2H 3D 5S 9C KD  White: 2C 3H 4S 8C AH" | \
  docker run --rm -i kata-tests python3 -m poker_hands
```

The image's default command runs `pytest`; the container's exit code is the
test result. The image is built locally and in CI only. It is not pushed to a
registry, and no other artefact is released (no wheel published to PyPI, no
cloud deployment such as Lambda, SAM or CloudFormation).
