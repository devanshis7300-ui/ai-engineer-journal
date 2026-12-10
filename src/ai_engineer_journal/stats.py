import argparse
import csv
import sys

import numpy as np


def read_rows(path: str) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def parse_rows(rows: list[dict]) -> tuple[list[dict], int]:
    clean = []
    skipped = 0
    for row in rows:
        try:
            amount = float(row["amount"])
        except ValueError:
            skipped += 1
            continue
        clean.append({"category": row["category"], "amount": amount})
    return clean, skipped

def compute_stats(clean: list[dict]) -> dict:
    amounts = np.array([r["amount"] for r in clean])

    by_category = {}
    for r in clean:
        by_category[r["category"]] = by_category.get(r["category"], 0) + r["amount"]

    return {
        "count": len(amounts),
        "total": round(float(amounts.sum()), 2),
        "mean": round(float(amounts.mean()), 2),
        "median": round(float(np.median(amounts)), 2),
        "min": float(amounts.min()),
        "max": float(amounts.max()),
        "by_category": by_category,
    }

def write_report(stats: dict, rows_read: int, skipped: int, path: str) -> None:
    lines = [
        "# Expense report",
        "",
        f"Rows read: {rows_read}, skipped (bad data): {skipped}",
        "",
        "| Statistic | Value |",
        "|---|---|",
    ]
    for key in ["count", "total", "mean", "median", "min", "max"]:
        lines.append(f"| {key} | {stats[key]} |")

    lines += ["", "## By category", "", "| Category | Total |", "|---|---|"]
    for category, total in stats["by_category"].items():
        lines.append(f"| {category} | {total} |")

    with open(path, "w") as f:
        f.write("\n".join(lines))
def main():
    parser = argparse.ArgumentParser(description="Compute stats from an expenses CSV.")
    parser.add_argument("path", help="path to the CSV file")
    parser.add_argument("--out", help="optional path for a Markdown report")   # ← new line
    args = parser.parse_args()

    try:
        rows = read_rows(args.path)
    except FileNotFoundError:
        print(f"Error: file not found: {args.path}")
        sys.exit(1)

    clean, skipped = parse_rows(rows)
    stats = compute_stats(clean)

    print(f"Read {len(rows)} rows, skipped {skipped} bad rows")
    for key, value in stats.items():
        print(f"{key}: {value}")

    if args.out:                                              # ← inside main(), 4 spaces
        write_report(stats, len(rows), skipped, args.out)     # ← 8 spaces
        print(f"Report written to {args.out}")


if __name__ == "__main__":
    main()
