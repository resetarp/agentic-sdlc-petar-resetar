#!/usr/bin/env bash
# Append one line to the orchestrator's permanent log (logs/orchestrator-log.txt).
#
# Two ways to call it:
#   As a Kiro hook:   orchestrator-log.sh <EVENT>            (hook JSON on stdin)
#   From the agent:   orchestrator-log.sh <TAG> "<message>"  (no stdin read)
#
# The script never fails: a logging problem must not block a tool call.

root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
log="$root/logs/orchestrator-log.txt"
mkdir -p "$(dirname "$log")" 2>/dev/null

tag="${1:-EVENT}"
stamp="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

if [ "$#" -ge 2 ]; then
    shift
    text="$*"
else
    payload="$(cat 2>/dev/null)"
    text="$(printf '%s' "$payload" | jq -c . 2>/dev/null || printf '%s' "$payload")"
fi

# One entry per line, long payloads cut so the log stays readable.
text="$(printf '%s' "$text" | tr '\n' ' ' | cut -c1-4000)"
printf '%s [%s] %s\n' "$stamp" "$tag" "$text" >> "$log" 2>/dev/null

exit 0
