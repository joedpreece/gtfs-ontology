#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
IMAGE="obolibrary/robot:v1.9.8"

echo "Pulling ROBOT image from $IMAGE..."
docker pull "$IMAGE"

echo "Testing."

docker run --rm \
  -v "$ROOT":/data \
  -w /data \
  $IMAGE \
  robot merge \
    --input /data/artefacts/ontologies/gtfs.owl.ttl \
    --input /data/tests/dl/competency/bus-route.ttl \
    reason \
    --reasoner hermit \
    --create-new-ontology true \
    --output /data/artefacts/ontologies/reasoned.owl.ttl \
    query \
    --query /data/tests/dl/competency/bus-route.rq result.csv
#   0
#    --reasoner hermit \
#    --input /data/artefacts/ontologies/gtfs.owl.ttl \