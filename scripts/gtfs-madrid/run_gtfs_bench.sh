#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
IMAGE="oegdataintegration/gtfs-bench"

echo "Pulling $IMAGE..."
docker pull "$IMAGE"
echo "Done."

docker run --rm \
  -itv "$(pwd)":/output \
  $IMAGE