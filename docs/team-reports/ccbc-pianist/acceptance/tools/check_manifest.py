#!/usr/bin/env python3
"""Check fixtures/MANIFEST.md against the fixture bytes and the independent parser.

For each manifest row: recomputes SHA-256 and size, re-reads format, track count and
division with verify_fixtures.inspect, and compares them and the predicted outcome
with the manifest. Exit code 0 only if every row matches and every .mid is listed.
Does not run MIDIFileDecoder.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify_fixtures import inspect  # noqa: E402

FIX = os.path.normpath(os.path.join(HERE, "..", "fixtures"))


def main():
    rows = {}
    with open(os.path.join(FIX, "MANIFEST.md"), encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 8 and cells[0].endswith(".mid"):
                rows[cells[0]] = cells
    failures = 0
    files = sorted(n for n in os.listdir(FIX) if n.endswith(".mid"))
    for name in files:
        if name not in rows:
            print(f"FAIL {name}: not listed in MANIFEST.md")
            failures += 1
            continue
        c = rows[name]
        data = open(os.path.join(FIX, name), "rb").read()
        info = inspect(data)
        sha = hashlib.sha256(data).hexdigest()
        problems = []
        if c[1] != sha:
            problems.append(f"sha256 manifest={c[1]} actual={sha}")
        if c[2] != str(len(data)):
            problems.append(f"bytes manifest={c[2]} actual={len(data)}")
        fmt = "n/a" if "format" not in info else str(info["format"])
        if c[3] != fmt:
            problems.append(f"format manifest={c[3]} actual={fmt}")
        if "header_tracks" in info:
            mt = c[4].split("/")
            hdr = mt[0].strip()
            read = mt[1].strip() if len(mt) > 1 else ""
            if hdr != str(info["header_tracks"]):
                problems.append(f"tracks manifest={hdr} actual={info['header_tracks']}")
            actual_read = info.get("mtrk_chunks_read")
            if actual_read is not None and not read.startswith(str(actual_read)):
                problems.append(f"mtrk read manifest={read} actual={actual_read}")
        if "division" in info and not c[5].startswith(info["division"]):
            problems.append(f"division manifest={c[5]} actual={info['division']}")
        pred = info["prediction"]
        m = re.match(r'(ACCEPT|REJECT(?: "[^"]*")?)', c[7])
        man_out = m.group(1) if m else c[7]
        if not pred.startswith(man_out):
            problems.append(f"outcome manifest={man_out!r} predicted={pred!r}")
        status = "OK  " if not problems else "FAIL"
        failures += bool(problems)
        print(f"{status} {name}: format={fmt} tracks={c[4]} division={c[5]} sha256={sha[:16]}... predicted={pred}")
        for p in problems:
            print(f"     {p}")
    for name in rows:
        if name not in files:
            print(f"FAIL {name}: listed in manifest but file missing")
            failures += 1
    print(f"checked={len(files)} failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
