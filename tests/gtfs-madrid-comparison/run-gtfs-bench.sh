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

sudo chown -R "$(id -u):$(id -g)" .
#chmod -R u+rwX .
#sudo chmod -R u+rwX .

tar -xJf result.tar.xz