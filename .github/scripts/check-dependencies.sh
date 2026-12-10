#!/usr/bin/env bash
# Tripwire for the zero-paid-dependency rule (docs/DECISION_LOG.md D-009).
# Fails if a dependency manifest names a known commercial AI or paid-service package.
# This is NOT a full review: new dependencies still need a docs/DEPENDENCY_REGISTER.md entry.
set -u
denylist='openai|anthropic|google-generativeai|google-genai|@google/generative-ai|cohere|mistralai|groq|replicate|together|pinecone|weaviate-client|twilio|sendgrid|mailgun|postmark|boto3|@aws-sdk|azure-|@azure/|google-cloud|firebase|supabase|stripe|sentry-sdk|@sentry/|datadog|newrelic|langsmith|langfuse|scrapingbee|brightdata|2captcha|anticaptcha|googlemaps|@googlemaps|mapbox|algolia'
fail=0
manifests=$(git ls-files | grep -E '(^|/)(package\.json|requirements[^/]*\.txt|pyproject\.toml|Pipfile|poetry\.lock|package-lock\.json|pnpm-lock\.yaml|yarn\.lock|environment\.ya?ml)$' || true)
if [ -z "$manifests" ]; then echo "No dependency manifests found (nothing to check)"; exit 0; fi
for f in $manifests; do
  hits=$(grep -inE "\"?($denylist)[\"=<>~ ,:]" "$f" | head -5)
  if [ -n "$hits" ]; then echo "PAID-SERVICE PACKAGE in $f:"; echo "$hits"; fail=1; fi
done
[ "$fail" -eq 0 ] && echo "Dependency tripwire OK"
exit "$fail"
