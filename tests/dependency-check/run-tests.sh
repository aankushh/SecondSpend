#!/usr/bin/env bash
# Tests for .github/scripts/check-dependencies.sh. Runs locally and in CI.
# Each case states the expected exit code, so both failures and passes are demonstrated.
set -u
cd "$(dirname "$0")/../.." || exit 2
script=.github/scripts/check-dependencies.sh
fx=tests/dependency-check/fixtures
failures=0

run_case() {  # name dir expected_exit expected_text
  out=$(bash "$script" "$fx/$2" 2>&1); code=$?
  if [ "$code" -eq "$3" ] && echo "$out" | grep -q "$4"; then
    echo "PASS  $1 (exit $code)"
  else
    echo "FAIL  $1: expected exit $3 containing '$4', got exit $code"; echo "$out" | sed 's/^/      /'; failures=$((failures+1))
  fi
}

run_case "scoped npm paid SDKs are detected (@anthropic-ai, @openai, @cohere-ai)" scoped-paid-npm 1 "@anthropic-ai/sdk"
run_case "scoped npm lockfile entries are detected (@openai/agents)"            scoped-paid-npm 1 "@openai/agents"
run_case "paid Python SDK in pyproject.toml is detected (openai)"                python-paid-pyproject 1 "openai"
run_case "paid Python SDK found only in uv.lock is detected (anthropic)"        python-paid-uvlock-only 1 'name = "anthropic"'
run_case "clean set passes (vue, fastapi, psycopg, pydantic-settings, uv.lock)" clean 0 "Dependency tripwire OK"

# The default (git) scan must ignore the fixtures, otherwise the repository itself would fail.
if bash "$script" >/dev/null 2>&1; then echo "PASS  default repository scan ignores fixtures (exit 0)"; else echo "FAIL  default repository scan failed"; failures=$((failures+1)); fi

if [ "$failures" -eq 0 ]; then echo "All dependency-check tests passed"; else echo "$failures dependency-check test(s) failed"; fi
exit "$failures"
