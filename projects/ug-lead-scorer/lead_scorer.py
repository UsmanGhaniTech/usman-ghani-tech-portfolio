#!/usr/bin/env python3
"""Score a CSV of publicly researched business prospects.

No network access, tracking, scraping, or message sending is performed.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

WEIGHTS = {
    "business_fit": 3,
    "website": 1,
    "public_contact": 1,
    "recent_activity": 2,
    "ads_or_growth_signal": 2,
    "service_need": 3,
}
YES_VALUES = {"yes", "y", "true", "1"}
NO_VALUES = {"no", "n", "false", "0", ""}


def is_yes(value: str) -> bool:
    return value.strip().lower() in YES_VALUES


def priority(score: int) -> str:
    if score >= 9:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def score_row(row: dict[str, str]) -> int:
    total = 0
    for field, weight in WEIGHTS.items():
        value = (row.get(field) or "").strip()
        if field == "website":
            total += weight if value else 0
        else:
            total += weight if is_yes(value) else 0
    return total


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Add a transparent lead score to a prospect CSV."
    )
    parser.add_argument("input", type=Path, help="Input CSV file")
    parser.add_argument(
        "--output", type=Path, default=None,
        help="Output CSV (default: <input>-scored.csv)"
    )
    args = parser.parse_args()
    output = args.output or args.input.with_name(
        f"{args.input.stem}-scored{args.input.suffix}"
    )

    try:
        with args.input.open("r", newline="", encoding="utf-8-sig") as source:
            reader = csv.DictReader(source)
            if not reader.fieldnames:
                raise ValueError("Input CSV is empty or has no header.")
            missing = [field for field in WEIGHTS if field not in reader.fieldnames]
            if missing:
                raise ValueError("Missing required columns: " + ", ".join(missing))
            rows = list(reader)

        for row in rows:
            value = score_row(row)
            row["lead_score"] = str(value)
            row["priority"] = priority(value)

        fieldnames = list(reader.fieldnames) + ["lead_score", "priority"]
        with output.open("w", newline="", encoding="utf-8") as destination:
            writer = csv.DictWriter(destination, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Scored {len(rows)} prospects -> {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
