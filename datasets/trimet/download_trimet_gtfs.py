#!/usr/bin/env python3
# Downloads the GTFS Schedule data form trimet

from pathlib import Path
import requests

URL = "https://developer.trimet.org/schedule/gtfs.zip"
OUTPUT = Path("gtfs.zip")

response = requests.get(URL, stream=True, timeout=60)
response.raise_for_status()

with open(OUTPUT, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        if chunk:
            f.write(chunk)

print(f"Downloaded {OUTPUT.resolve()}")

from datasets.process_gtfs_zip_file import process_gtfs_zip

process_gtfs_zip("gtfs.zip", ".")