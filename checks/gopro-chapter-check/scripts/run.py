"""NeatTasks. Read only the requested local inputs and print a JSON report."""
import argparse
import json
import re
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
    except (ValueError, OSError, OverflowError) as err:
        parser.error(str(err))


TITLE = 'GoPro Chapter Check'


def configure(p):
    p.add_argument("filenames", help="One camera card, one basename per line")


def check(args):
    groups, ignored, total = {}, [], 0
    for no, raw in enumerate(read(args.filenames).splitlines(), 1):
        name = raw.strip().upper()
        if not name:
            continue
        total += 1
        require(total <= 5000 and len(name) <= 255, "Use at most 5,000 names of up to 255 characters.")
        m = re.fullmatch(r"(GOPR|G[HPX][0-9]{2})([0-9]{4})\.MP4", name)
        if not m or m[1].endswith("00"):
            ignored.append(no)
            continue
        prefix, take = m.groups()
        family = prefix[:2] if prefix[:2] in ("GH", "GX") else "GP"
        n = 0 if prefix == "GOPR" else int(prefix[2:])
        groups.setdefault((family, take), Counter())[n] += 1
    require(groups, "No supported GoPro MP4 basenames.")
    result = []
    for (family, take), counts in sorted(groups.items()):
        def filename(n):
            return ("GOPR" if n == 0 else f"{family}{n:02d}") + take + ".MP4"
        begin = 0 if family == "GP" else 1
        missing = [filename(n) for n in range(begin, max(counts)) if not counts[n]]
        duplicates = [filename(n) for n in sorted(counts) if counts[n] > 1]
        result.append(dict(family=family, recording=take, distinct=len(counts),
                           missing=missing, duplicates=duplicates))
    return dict(recordings=len(groups), missing_count=sum(len(r["missing"]) for r in result),
                ignored_lines=ignored, details=result)



if __name__ == "__main__":
    main()
