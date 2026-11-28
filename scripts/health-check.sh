#!/usr/bin/env bash

set -u

SERVICE_URL="${1:-http://127.0.0.1:8080/health}"

echo "Checking: $SERVICE_URL"

HTTP_CODE=$(curl \
    --silent \
    --output /dev/null \
    --write-out '%{http_code}' \
    --max-time 5 \
    "$SERVICE_URL")

CURL_STATUS=$?

if [[ "$CURL_STATUS" -ne 0 ]]; then
    echo "ERROR: Service is unreachable."
    exit 1
fi

if [[ "$HTTP_CODE" == "200" ]]; then
    echo "SUCCESS: HTTP 200 received."
    exit 0
fi

echo "ERROR: Unexpected HTTP status $HTTP_CODE."
exit 1
