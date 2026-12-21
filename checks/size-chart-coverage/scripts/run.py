"""NeatTasks. Read only the requested local inputs and print a JSON report."""
import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path


def require(condition, note):
    if not condition:
        raise ValueError(note)


def read(path):
    path = Path(path)
    require(path.is_file() and path.stat().st_size <= 5000000, "Select a local file up to 5 MB.")
    return path.read_text(encoding="utf-8-sig").replace("\r", "")


def main():
    parser = argparse.ArgumentParser(description=TITLE)
    configure(parser)
    args = parser.parse_args()
    try:
        result = check(args)
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
    except (ValueError, OSError, OverflowError, csv.Error) as err:
        parser.error(str(err))


TITLE = 'Size Chart Coverage'


def configure(p):
    p.add_argument("offers")
    p.add_argument("chart")


def pairs(path):
    reader = csv.reader(io.StringIO(read(path)), strict=True)
    header = [x.strip().lower() for x in next(reader, [])]
    require(header.count("product") == header.count("size") == 1, "Use product and size headers once each.")
    counts = Counter()
    ix = [header.index(k) for k in ("product", "size")]
    for n, row in enumerate(reader, 2):
        require(n <= 50001, "Maximum 50,000 data records per file.")
        if not row:
            continue
        require(len(row) == len(header), f"Check column count at record {n}.")
        key = tuple(row[i].strip() for i in ix)
        require(all(0 < len(v) <= 160 for v in key), f"Missing or long product or size at record {n}.")
        counts[key] += 1
    return counts


def check(args):
    a, b = pairs(args.offers), pairs(args.chart)
    require(a, "No offered sizes.")
    rows = {}
    for product, size in sorted(a.keys() | b.keys()):
        row = rows.setdefault(product, dict(product=product, offered=0, matched=0, missing=[],
                                             unused=[], duplicate_offers=[], duplicate_chart=[]))
        x, y = a[product, size], b[product, size]
        row["offered"] += int(x > 0)
        row["matched"] += int(x > 0 and y > 0)
        if not y:
            row["missing"].append(size)
        if not x:
            row["unused"].append(size)
        if x > 1:
            row["duplicate_offers"].append(size)
        if y > 1:
            row["duplicate_chart"].append(size)
    return dict(offered=len(a), matched=len(a.keys() & b.keys()), missing=len(a.keys()-b.keys()),
                details=list(rows.values()))



if __name__ == "__main__":
    main()
