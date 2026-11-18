#!/usr/bin/env python31

from pathlib import Path
import re
import csv

parse_dir = Path("reports/parse")

with open("reports/parse/parse-summary.csv", "w", newline="") as csvfile:

    writer = csv.writer(csvfile)

    writer.writerow([
        "Ontology",
        "Parse Status",
        "Unparseable Triples"
    ])

    for report_file in sorted(parse_dir.glob("*.txt")):

        text = report_file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if text.startswith("INVALID ONTOLOGY FILE ERROR"):
            status = "INVALID"
            triples = ""

        else:
            print("twat")
            status = "PARSED"

            match = re.search(
                r"contains\s+(\d+)\s+triple\(s\)\s+that could not be parsed",
                text
            )

            triples = int(match.group(1)) if match else 0

        writer.writerow([
            report_file.stem,
            status,
            triples
        ])