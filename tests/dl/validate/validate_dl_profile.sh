#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
IMAGE="obolibrary/robot:v1.9.8"
OUTDIR="reports"

echo "Pulling ROBOT image from $IMAGE..."
docker pull "$IMAGE"

echo "Validating DL profile."

docker run --rm \
  -v "$ROOT":/data \
  -w /data \
  $IMAGE \
  robot validate-profile \
  --profile DL \
  --input /data/artefacts/ontologies/gtfs.owl.ttl \
  --output /data/tests/dl/validate/gtfs-dl-validation-report.txt

echo "Done."