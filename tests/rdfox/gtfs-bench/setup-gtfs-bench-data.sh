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

tar -xJf result.tar.xz

rm result.tar.xz

rm -r queries

mv datasets/csv/10/* datasets

rm -r datasets/csv

cd datasets

python3 process.py

./build-graph.sh
