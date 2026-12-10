#!/usr/bin/env bash
# Tripwire for the zero-paid-dependency rule (docs/DECISION_LOG.md D-009).
#
# IMPORTANT: this is a PARTIAL DENYLIST. It catches known commercial AI, cloud,
# messaging, mapping, monitoring and scraping SDKs by package name. It does NOT
# guarantee that no paid service is used: unknown packages, renamed packages,
# direct HTTP calls and transitive dependencies of other names are not detected.
# New dependencies still need a docs/DEPENDENCY_REGISTER.md entry and review.
#
# Usage: check-dependencies.sh [ROOT_DIR]
#   Without ROOT_DIR: scans git-tracked files, skipping the test fixtures under
#   tests/dependency-check/fixtures/. With ROOT_DIR: scans every matching file there.
# Exit 0 = nothing found, 1 = denylisted package found.
set -u

# Python and generic package names (matched as whole tokens).
py_names='openai|anthropic|google-generativeai|google-genai|google-ai-generativelanguage|vertexai|cohere|mistralai|groq|voyageai|ai21|fireworks-ai|replicate|pinecone|pinecone-client|twilio|sendgrid|mailgun|postmarker|resend|boto3|botocore|aioboto3|google-cloud-[a-z0-9-]+|azure-[a-z0-9-]+|firebase-admin|firebase|supabase|stripe|sentry-sdk|datadog|ddtrace|newrelic|langsmith|langfuse|scrapingbee|brightdata|apify-client|firecrawl-py|serpapi|google-search-results|tavily-python|exa-py|2captcha-python|anticaptchaofficial|googlemaps|mapbox|algoliasearch|algolia'
# npm packages with fixed names.
npm_names='openai|anthropic|cohere-ai|@google/generative-ai|@google/genai|firebase|firebase-admin|stripe|twilio|algoliasearch|langsmith|langfuse|scrapingbee|googlemaps|mapbox-gl|@mapbox/[a-z0-9._-]+'
# npm scopes: any package under these scopes is denylisted.
npm_scopes='anthropic-ai|openai|cohere-ai|mistralai|groq|pinecone-database|sendgrid|aws-sdk|azure|sentry|datadog|googlemaps|langchain/openai|langchain/anthropic|langchain/google-genai|langchain/cohere|langchain/mistralai|langchain/groq|google-cloud|vercel/ai|ai-sdk|supabase|stripe|twilio|firebase'

pattern="(^|[^A-Za-z0-9_.@/-])(${py_names}|${npm_names})([^A-Za-z0-9_-]|$)|(^|[^A-Za-z0-9_.-])@(${npm_scopes})(/|[^A-Za-z0-9_-]|$)"

file_regex='(^|/)(package\.json|package-lock\.json|npm-shrinkwrap\.json|pnpm-lock\.yaml|yarn\.lock|bun\.lock|requirements[^/]*\.txt|constraints[^/]*\.txt|pyproject\.toml|uv\.lock|poetry\.lock|Pipfile|Pipfile\.lock|pdm\.lock|environment\.ya?ml)$'

if [ $# -ge 1 ]; then
  root="$1"
  manifests=$(cd "$root" && find . -type f 2>/dev/null | sed 's|^\./||' | grep -E "$file_regex" | sed "s|^|$root/|")
else
  manifests=$(git ls-files | grep -E "$file_regex" | grep -v '^tests/dependency-check/fixtures/' || true)
fi

if [ -z "$manifests" ]; then echo "No dependency manifests found (nothing to check)"; exit 0; fi

fail=0
for f in $manifests; do
  hits=$(grep -nE -i "$pattern" "$f" | head -5)
  if [ -n "$hits" ]; then
    echo "DENYLISTED PACKAGE in $f:"; echo "$hits"; fail=1
  fi
done
if [ "$fail" -eq 0 ]; then echo "Dependency tripwire OK (partial denylist; not a guarantee)"; fi
exit "$fail"
