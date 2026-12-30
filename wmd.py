"""Rank opportunities by hourly return after platform fees."""
import argparse
import csv
from decimal import Decimal


def rank(stream):
    reader = csv.DictReader(stream)
    if reader.fieldnames != ["project", "budget", "hours", "fee_pct"]:
        raise ValueError("Expected header: project,budget,hours,fee_pct")
    results = []
    for row in reader:
        try:
            name = row["project"].strip()
            budget, hours, fee = [Decimal(row[k]) for k in ("budget", "hours", "fee_pct")]
            if (None in row or not name or
                    not all(x.is_finite() for x in (budget, hours, fee)) or
                    budget < 0 or hours <= 0 or not 0 <= fee <= 100):
                raise ValueError
            net = budget * (100 - fee) / 100
            results.append((name, net, net / hours))
        except (ValueError, TypeError, ArithmeticError, AttributeError) as exc:
            raise ValueError(f"Invalid data at line {reader.line_num}") from exc
    return sorted(results, key=lambda item: item[2], reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            projects = rank(stream)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for name, net, rate in projects:
        print(f"{name} | after fees: {net:.2f} | per hour: {rate:.2f}")
