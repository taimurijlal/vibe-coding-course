import csv, statistics, sys

with open(sys.argv[1], newline="") as f:
    rows = list(csv.DictReader(f))
print(f"rows: {len(rows)}")
for col in list(rows[0].keys() if rows else [])[:50]:
    vals = []
    for r in rows:
        try:
            vals.append(float(r[col]))
        except (TypeError, ValueError):
            pass
    if vals:
        print(f"{col}: min={min(vals)} max={max(vals)} mean={statistics.mean(vals):.2f}")
    else:
        print(f"{col}: text")
