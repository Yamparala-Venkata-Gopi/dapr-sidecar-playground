#!/usr/bin/env bash
set -euo pipefail

# Wait briefly for services to be ready
sleep 3

echo "Invoking service-b APIs via service-a's Dapr sidecar (localhost:3500)"
for ep in api1 api2 api3 api4 api5; do
	url="http://localhost:3500/v1.0/invoke/service-b/method/${ep}"
	echo "GET ${url}"
	curl -sS -w "\nHTTP %{http_code}\n" "${url}"
done

echo

echo "Invoking service-a APIs via service-b's Dapr sidecar (localhost:3501)"
for ep in api1 api2 api3 api4 api5; do
	url="http://localhost:3501/v1.0/invoke/service-a/method/${ep}"
	echo "GET ${url}"
	curl -sS -w "\nHTTP %{http_code}\n" "${url}"
done 