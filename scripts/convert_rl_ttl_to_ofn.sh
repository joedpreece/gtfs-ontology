#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
IMAGE="obolibrary/robot:v1.9.8"

echo "Pulling ROBOT image from $IMAGE..."
docker pull "$IMAGE"

echo "Converting gtfs-rl from ttl to ofn."

docker run --rm \
  -v "$ROOT":/data \
  -w /data \
  $IMAGE \
  robot convert \
  --input /data/artefacts/ontologies/gtfs-rl.owl.ttl \
  --format ofn \
  --output /data/artefacts/ontologies/gtfs-rl.owl.ofn

echo "Done."