"""NeatTasks. Read only the requested local inputs and print a JSON report."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit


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
    except (ValueError, OSError, OverflowError, ET.ParseError) as err:
        parser.error(str(err))


TITLE = 'Podcast Transcript Inventory'


def configure(p):
    p.add_argument("rss")
    p.add_argument("language", help="For example en or en-GB")


def check(args):
    target = args.language.lower()
    require(re.fullmatch(r"[a-z]{2,3}(?:-[a-z0-9]{1,8})*", target), "Invalid target language.")
    xml = read(args.rss)
    require(not re.search(r"<!DOCTYPE|<!ENTITY|\x00", xml, re.I), "Use plain UTF-8 XML without DTDs or entities.")
    root = ET.fromstring(xml)
    items = root.findall("./channel/item")
    require(root.tag == "rss" and 0 < len(items) <= 10000, "Use RSS with 1 to 10,000 episodes.")
    ns = ["https://podcastindex.org/namespace/1.0", "https://github.com/Podcastindex-org/podcast-namespace/blob/main/docs/1.0.md"]
    tags = {"{" + n + "}transcript" for n in ns}
    rows = []
    for no, item in enumerate(items, 1):
        languages, invalid = set(), 0
        for tag in item:
            if tag.tag not in tags:
                continue
            url = tag.get("url", "").strip()
            lang = tag.get("language", "").strip().lower()
            try:
                link = urlsplit(url)
                ok = link.scheme in {"http", "https"} and link.hostname and not re.search(r"\s", url)
            except ValueError:
                ok = False
            if (not ok or "/" not in tag.get("type", "") or
                    not re.fullmatch(r"[a-z]{2,3}(?:-[a-z0-9]{1,8})*", lang)):
                invalid += 1
            else:
                languages.add(lang)
        match = any(t == target or ("-" not in target and t.startswith(target + "-")) for t in languages)
        status = "listed" if match else "review" if invalid else "other language" if languages else "missing"
        rows.append(dict(episode=no, title=(item.findtext("title") or "").strip()[:180], status=status,
                         languages=sorted(languages), needs_review=invalid))
    return dict(language=target, episodes=len(rows), listed=sum(r["status"] == "listed" for r in rows),
                details=rows)



if __name__ == "__main__":
    main()
