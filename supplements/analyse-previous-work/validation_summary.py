#!/usr/bin/env python3

import re
from pathlib import Path
from collections import Counter
import pandas as pd

validation_dir = Path("reports/validation")

rows = []

for report in validation_dir.glob("*.txt"):

    ontology, profile = report.stem.rsplit("-", 1)

    counts = Counter()

    with open(report) as f:
        for line in f:

            line = line.strip()

            if ":" not in line:
                continue

            violation = line.split(":", 1)[0]

            # Skip report header
            if violation.startswith("OWL 2"):
                continue

            counts[violation] += 1

    for violation, count in counts.items():

        rows.append({
            "ontology": ontology,
            "profile": profile,
            "violation": violation,
            "count": count
        })

df = pd.DataFrame(rows)

print(df)

df.to_csv(
    "reports/validation-report.csv",
    index=False
)

df.groupby(["ontology", "profile"])["count"].sum().to_csv(
    "reports/validation-summary.csv",
)