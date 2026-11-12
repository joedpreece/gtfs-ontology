#!/usr/bin/env bash
set -euo pipefail

IMAGE="obolibrary/robot:v1.9.8"
OUTDIR="reports"

# Make the directories in the
mkdir -p "$OUTDIR"/{parse,validation,consistency}

# Pull the Docker image for robot, and dump outputs into /dev/null to prevent clutter
docker pull "$IMAGE" >/dev/null

# A list of the ontologies to check with their URLs
declare -A ONTS=(
  ["linked-gtfs-ac3a0eb"]="https://raw.githubusercontent.com/OpenTransport/linked-gtfs/fc12d51feed4a29cb83384b360de5df8c5c5a7db/gtfs.ttl"
  ["linked-gtfs-8566ab1"]="https://raw.githubusercontent.com/Shghazy/linked-gtfs/8566ab1f20b4bf988db7a4eafa7ca1f010de38ce/gtfs.ttl"
  ["gtfs-bench-61c2bf9"]="https://raw.githubusercontent.com/oeg-upm/gtfs-bench/7fcdaa7456ef506d9eb2d7354550d35eb0209932/ontology/gtfs.ttl"
)

# For our report CSV, create column headers
echo "Ontology,Parseable,DL,EL,QL,RL,Consistent" > "$OUTDIR/report.csv"

for NAME in "${!ONTS[@]}"; do

  URL="${ONTS[$NAME]}"
  FILE=$(mktemp --suffix=.ttl)

  echo "Downloading $NAME..."
  curl -fLs "$URL" -o "$FILE"

  PARSE_REPORT="$OUTDIR/parse/${NAME}.txt"

  echo "  Checking parseability..."

  if docker run --rm \
      -v "$(dirname "$FILE"):/tmpdata" \
      "$IMAGE" \
      robot convert \
        --input "/tmpdata/$(basename "$FILE")" \
        --output "/tmp/converted.owl" \
        > "$PARSE_REPORT" 2>&1
  then

    PARSEABLE="PASS"

    RESULT=()

    for PROFILE in DL EL QL RL; do

      echo "  Checking $PROFILE..."

      if docker run --rm \
        -v "$(dirname "$FILE"):/tmpdata" \
        -v "$PWD/$OUTDIR:/reports" \
        "$IMAGE" \
        robot validate-profile \
          --profile "$PROFILE" \
          --input "/tmpdata/$(basename "$FILE")" \
          --output "/reports/validation/${NAME}-${PROFILE}.txt"
      then
        RESULT+=("PASS")
      else
        RESULT+=("FAIL")
      fi

    done

    CONSISTENCY_REPORT="$OUTDIR/consistency/${NAME}.txt"

    echo "  Checking consistency..."

    if docker run --rm \
        -v "$(dirname "$FILE"):/tmpdata" \
        "$IMAGE" \
        robot reason \
          --reasoner hermit \
          --input "/tmpdata/$(basename "$FILE")" \
          > "$CONSISTENCY_REPORT" 2>&1
    then
      CONSISTENT="PASS"
    else
      CONSISTENT="FAIL"
    fi

  else

    PARSEABLE="FAIL"

    RESULT=("N/A" "N/A" "N/A" "N/A")
    CONSISTENT="N/A"

  fi

  echo "$NAME,$PARSEABLE,${RESULT[0]},${RESULT[1]},${RESULT[2]},${RESULT[3]},$CONSISTENT" \
    >> "$OUTDIR/report.csv"

done

echo "Done."