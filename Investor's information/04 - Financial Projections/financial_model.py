"""VALCRYBI illustrative direct subscription model, v0.1. No external data."""
import argparse
import csv
import sys

def model(discount=0.0, reserve=229000.0):
    ends = [0, 5, 15, 30, 50]
    costs = [514000, 514000, 514600, 516000, 518200]
    baseline = stress = 1000000.0
    for i, end in enumerate(ends):
        start = ends[i-1] if i else 0
        for m in range(1, 13):
            month = i*12 + m
            clients = start + (end-start)*(m-.5)/12
            revenue = clients*6000*(1-discount)
            expense = costs[i]/12
            extra = reserve/18 if month <= 18 else 0
            baseline += revenue-expense
            stress += revenue-expense-extra
            yield month, i+1, clients, revenue, expense, revenue-expense, extra, baseline, stress

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--discount", type=float, default=0, help="Blended discount fraction, e.g. .10")
    p.add_argument("--reserve", type=float, default=229000, help="Additional spending over first 18 months")
    a = p.parse_args()
    if not 0 <= a.discount <= 1 or a.reserve < 0:
        p.error("Discount must be 0–1 and reserve must be nonnegative")
    rows = list(model(a.discount, a.reserve))
    w = csv.writer(sys.stdout)
    w.writerow(["Month", "Year", "Average paying client equivalents", "Revenue USD", "Known expenses USD", "Operating result USD", "Additional spending USD", "Base ending cash USD", "Stress ending cash USD"])
    for row in rows:
        w.writerow([*row[:2], f"{row[2]:.4f}", *[f"{v:.2f}" for v in row[3:]]])
    low = min(rows, key=lambda r:r[-1])
    print(f"Lowest stress cash: {low[-1]:,.2f} in month {low[0]}", file=sys.stderr)

if __name__ == "__main__":
    main()
