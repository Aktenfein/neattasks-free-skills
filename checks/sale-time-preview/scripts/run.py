"""NeatTasks. Read only the requested local inputs and print a JSON report."""
import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def require(condition, note):
    if not condition:
        raise ValueError(note)


def main():
    parser = argparse.ArgumentParser(description=TITLE)
    configure(parser)
    args = parser.parse_args()
    try:
        result = check(args)
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
    except (ValueError, OSError, OverflowError) as err:
        parser.error(str(err))


TITLE = 'Sale Time Preview'


def configure(p):
    p.add_argument("start")
    p.add_argument("end")
    p.add_argument("--zone", default="local", help="local, UTC, +02:00 or a local IANA zone")


def parse(raw):
    require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T(?:[01][0-9]|2[0-3]):[0-5][0-9](?::[0-5][0-9])?(?:Z|[+-](?:0[0-9]|1[0-4]):[0-5][0-9])", raw),
            "Use YYYY-MM-DDTHH:MM with Z or an explicit UTC offset.")
    require(not re.search(r"[+-]14:(?!00)", raw) and not raw.endswith("-00:00"), "Unsupported or unknown offset.")
    return datetime.fromisoformat(raw.replace("Z", "+00:00")).astimezone(timezone.utc)


def check(args):
    start, end = parse(args.start), parse(args.end)
    require(end > start, "Sale end must follow start in UTC.")
    name = args.zone
    if name == "local":
        zone = None
    elif name in {"Z", "UTC"}:
        zone = timezone.utc
    elif name.startswith(("+", "-")):
        parse("2000-01-01T00:00" + name)
        zone = timezone((1 if name[0] == "+" else -1) * timedelta(hours=int(name[1:3]), minutes=int(name[4:])))
    else:
        require(re.fullmatch(r"[A-Za-z0-9_+-]+(?:/[A-Za-z0-9_+-]+)+", name), "Use an IANA zone, UTC, local or a fixed offset.")
        try:
            zone = ZoneInfo(name)
        except ZoneInfoNotFoundError:
            raise ValueError("Named zone unavailable. Use a valid local IANA zone or an explicit offset.") from None
    return dict(zone=name, start_utc=start.isoformat(), end_utc=end.isoformat(),
                start_target=start.astimezone(zone).isoformat(), end_target=end.astimezone(zone).isoformat(),
                seconds=int((end-start).total_seconds()))



if __name__ == "__main__":
    main()
