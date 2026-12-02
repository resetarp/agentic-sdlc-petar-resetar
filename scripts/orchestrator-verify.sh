#!/usr/bin/env bash
# Verify one scenario delegated to tdd-bdd-agent, in a single call.
#
# Usage: scripts/orchestrator-verify.sh <SCENARIO-ID> [BASE] [PREV_TESTS]
#   SCENARIO-ID  e.g. GAME-BE-002.1-S1
#   BASE         commit HEAD pointed to before the delegation (default HEAD~1)
#   PREV_TESTS   passed-test count before the delegation (optional)
#   ISSUE        env var, issue number commits must reference (default 23)
#
# Prints one PASS/FAIL/SKIP line per check, then RESULT, TESTS and NEXT_BASE
# (pass the last two to the next call). Appends a summary to the orchestrator
# log. Exit code: 0 when every check passes or is skipped, 1 otherwise.

set -u

id="${1:?usage: orchestrator-verify.sh <SCENARIO-ID> [BASE] [PREV_TESTS]}"
base="${2:-HEAD~1}"
prev_tests="${3:-}"
issue="${ISSUE:-23}"

root="$(git rev-parse --show-toplevel)" || exit 1
cd "$root" || exit 1

snake="$(printf '%s' "$id" | tr 'A-Z' 'a-z' | tr -- '-.' '__')"
is_infra=0
case "$id" in *-INFRA-*) is_infra=1 ;; esac

failed=0
summary=""
report() { # status number description detail
    printf '%-4s %s %s%s\n' "$1" "$2" "$3" "${4:+ - $4}"
    summary="$summary $2:$1"
    [ "$1" = "FAIL" ] && failed=1
}

commits="$(git rev-list --reverse "$base"..HEAD 2>/dev/null)"

# 1. Working tree is clean
dirty="$(git status --porcelain | grep -v " logs/$")"
if [ -z "$dirty" ]; then
    report PASS 1 "working tree clean"
else
    report FAIL 1 "working tree clean" "$(printf '%s' "$dirty" | tr '\n' ' ')"
fi

# 2. New commits follow the format and one names the scenario
subject_re="^#${issue} (feat|test|refactor|fix)\([a-z0-9-]+\): .+"
if [ -z "$commits" ]; then
    if [ "$is_infra" = 1 ]; then
        report SKIP 2 "commit format" "INFRA scenario, no commit"
    else
        report FAIL 2 "commit format" "no new commit since $base"
    fi
else
    bad="$(git log --format=%s "$base"..HEAD | grep -vE "$subject_re")"
    if [ -n "$bad" ]; then
        report FAIL 2 "commit format" "bad subject: $(printf '%s' "$bad" | head -1)"
    elif ! git log --format=%s "$base"..HEAD | grep -qF "$id"; then
        report FAIL 2 "commit format" "no commit subject names $id"
    else
        report PASS 2 "commit format" "$(git log --format=%s "$base"..HEAD | grep -F "$id" | head -1)"
    fi
fi

# 3. A test named after the scenario exists
if [ "$is_infra" = 1 ]; then
    report SKIP 3 "test name" "INFRA scenario"
elif grep -rqE "def test_${snake}(_|\()" tests/; then
    report PASS 3 "test name" "$(grep -rlE "def test_${snake}(_|\()" tests/ | head -1)"
else
    report FAIL 3 "test name" "no def test_${snake}_... in tests/"
fi

# 4. Full suite passes and the count moved as expected
out="$(docker run --rm --user "$(id -u):$(id -g)" -v "$root":/app kata-tests 2>&1)"
status=$?
tests="$(printf '%s' "$out" | grep -oE '[0-9]+ passed' | tail -1 | grep -oE '[0-9]+')"
tests="${tests:-0}"
added=0
if [ -n "$commits" ]; then
    added="$(git diff "$base"..HEAD -- tests/ | grep -cE '^\+\s*def test_')"
    removed="$(git diff "$base"..HEAD -- tests/ | grep -cE '^-\s*def test_')"
    added=$((added - removed))
fi
if [ "$status" -ne 0 ]; then
    report FAIL 4 "full suite" "$(printf '%s' "$out" | tail -1)"
elif [ -n "$prev_tests" ] && [ "$tests" -ne $((prev_tests + added)) ]; then
    report FAIL 4 "full suite" "$tests passed, expected $prev_tests + $added"
else
    report PASS 4 "full suite" "$tests passed"
fi

# 5. Only src/poker_hands/ and tests/ changed; no modules outside Ch 5.5
if [ -n "$commits" ]; then
    outside="$(git diff --name-only "$base"..HEAD | grep -vE '^(src/poker_hands/|tests/)')"
    allowed='^src/poker_hands/(__init__|__main__|card|hand|parser|ranker|comparator|formatter|cli)\.py$'
    new_modules="$(git diff --name-only --diff-filter=A "$base"..HEAD -- src/ | grep -vE "$allowed")"
    if [ -n "$outside" ]; then
        report FAIL 5 "change scope" "outside src/ and tests/: $(printf '%s' "$outside" | tr '\n' ' ')"
    elif [ -n "$new_modules" ]; then
        report FAIL 5 "change scope" "module not in Ch 5.5: $(printf '%s' "$new_modules" | tr '\n' ' ')"
    else
        report PASS 5 "change scope"
    fi
else
    report SKIP 5 "change scope" "no commits"
fi

# 6. test(...) commits say the test was proven to fail
missing=""
for c in $commits; do
    if git log -1 --format=%s "$c" | grep -qE '^#[0-9]+ test\(' &&
        ! git log -1 --format=%b "$c" | grep -qi 'fail'; then
        missing="$missing $(git log -1 --format=%h "$c")"
    fi
done
if [ -n "$missing" ]; then
    report FAIL 6 "characterization proof" "no proof of failure in:$missing"
else
    report PASS 6 "characterization proof"
fi

# 7. No code ahead of tests: every HandCategory used in src/ is used in tests/
untested=""
for name in $(grep -rohE 'HandCategory\.[A-Z_]+' src/ | sort -u); do
    grep -rqF "$name" tests/ || untested="$untested $name"
done
if [ -n "$untested" ]; then
    report FAIL 7 "no code ahead of tests" "untested:$untested"
else
    report PASS 7 "no code ahead of tests"
fi

# 8. parse_line does not count cards again (Hand owns the rule, ADR-005)
if grep -qE 'exactly 5|len\([^)]*\) *!= *5' src/poker_hands/parser.py 2>/dev/null; then
    report FAIL 8 "single card-count check" "parser.py checks the count itself"
else
    report PASS 8 "single card-count check"
fi

result=PASS
[ "$failed" = 1 ] && result=FAIL
next_base="$(git rev-parse --short HEAD)"
if [ -n "$commits" ]; then
    echo "--- SRC_DIFF (lines added to src/, first 60) ---"
    git diff "$base"..HEAD -- src/ | grep -E '^\+[^+]' | head -60
    echo "--- END SRC_DIFF ---"
fi
echo "RESULT=$result"
echo "TESTS=$tests"
echo "NEXT_BASE=$next_base"

bash "$(dirname "$(readlink -f "$0")")/hooks/orchestrator-log.sh" VERIFY \
    "$id $result (checks$summary) tests=$tests head=$next_base"

[ "$result" = PASS ]
