"""NeatTasks. Read only the requested local inputs and print a JSON report."""
import argparse
import json
import re
from decimal import Decimal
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


TITLE = 'Subtitle End Check'


def configure(p):
    p.add_argument("srt")
    p.add_argument("duration", help="Seconds or HH:MM:SS.mmm")


def clock(s):
    m = re.fullmatch(r"([0-9]{2,3}):([0-5][0-9]):([0-5][0-9])[,.]([0-9]{3})", s)
    require(m, "Use HH:MM:SS,mmm for timestamps.")
    h, minutes, seconds, ms = map(int, m.groups())
    return ((h * 60 + minutes) * 60 + seconds) * 1000 + ms


def check(args):
    raw = args.duration.replace(",", ".")
    if ":" in raw:
        end = clock(raw)
    else:
        require(re.fullmatch(r"[0-9]{1,7}(?:\.[0-9]{1,3})?", raw), "Expected seconds with up to 3 decimals.")
        end = int(Decimal(raw) * 1000)
    require(end > 0, "Use a positive video length.")
    text = read(args.srt)
    require(text.strip(), "Empty SRT.")
    late, count = [], 0
    line_no = 1
    for block in re.split(r"\n[ \t]*\n", text):
        first_line = line_no
        line_no += block.count("\n") + 2
        if not block.strip():
            continue
        first_line += len(block)-len(block.lstrip("\n"))
        lines = block.strip("\n").splitlines()
        pos = 1 if lines[0].strip().isdigit() else 0
        count += 1
        require(count <= 50000, "Limit of 50,000 cues.")
        require(len(lines) > pos + 1 and lines[pos].count("-->") == 1, f"Malformed cue {count}.")
        start, stop = (clock(x.strip()) for x in lines[pos].split("-->"))
        require(stop > start, f"Non-positive length at cue {count}.")
        if stop > end:
            late.append(dict(cue=count, timing_line=first_line+pos,
                             end_ms=stop, overrun_ms=stop-end, starts_at_or_after_cut=start >= end))
    require(count, "No cues.")
    return dict(duration_ms=end, cues=count, overrun_count=len(late),
                first_overrun_cue=late[0]["cue"] if late else None, details=late)



if __name__ == "__main__":
    main()
