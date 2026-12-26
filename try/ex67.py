# ex67.py
import csv

# Dollars for a million tokens: in, out.
PRICES = {"gpt-6-luna": (0.10, 0.50), "text-embedding-3-small": (0.02, 0)}

totals = {}
with open("usage.csv", newline="", encoding="utf-8") as f:
    for program, model, tokens_in, tokens_out in csv.reader(f):
        price_in, price_out = PRICES[model]
        cost = (int(tokens_in) * price_in + int(tokens_out) * price_out) / 1_000_000
        row = totals.setdefault(program, {"calls": 0, "in": 0, "out": 0, "cost": 0})
        row["calls"] += 1
        row["in"] += int(tokens_in)
        row["out"] += int(tokens_out)
        row["cost"] += cost

print(f"{'program':18}{'calls':>6}{'in':>10}{'out':>9}{'cost':>10}")
for program, row in sorted(totals.items(), key=lambda pair: -pair[1]["cost"]):
    print(f"{program:18}{row['calls']:>6}{row['in']:>10,}{row['out']:>9,}{row['cost']:>10.5f}")
spent = sum(row["cost"] for row in totals.values())
calls = sum(row["calls"] for row in totals.values())
print(f"{calls} calls cost ${spent:.4f}. One dollar would buy {calls / spent:,.0f} calls like these.")
