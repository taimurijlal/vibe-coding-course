#!/usr/bin/env python3
"""Lab 06: check whether package names suggested by an AI actually exist.

Usage:
  python3 check_packages.py pypi requests flask-totally-made-up
  python3 check_packages.py npm left-pad some-hallucinated-pkg
  python3 check_packages.py pypi -f requirements.txt
  python3 check_packages.py npm  -f package.json

For each name it reports:
  MISSING   - not on the registry. A hallucination: an attacker could register it (slopsquatting).
  NEW       - exists but first published in the last 90 days. Check it before trusting it.
  OK        - exists and is older than 90 days (still not proof it's safe!)
"""
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.request

NEW_DAYS = 90


def first_release_pypi(name):
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/json", timeout=15) as r:
        data = json.load(r)
    times = [f["upload_time_iso_8601"] for files in data.get("releases", {}).values() for f in files]
    return min(times) if times else None


def first_release_npm(name):
    with urllib.request.urlopen(f"https://registry.npmjs.org/{name}", timeout=15) as r:
        data = json.load(r)
    return data.get("time", {}).get("created")


def names_from_file(path, eco):
    text = open(path).read()
    if eco == "npm" and path.endswith(".json"):
        pkg = json.loads(text)
        return list(pkg.get("dependencies", {})) + list(pkg.get("devDependencies", {}))
    names = []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if line and not line.startswith("-"):
            names.append(re.split(r"[<>=!~\[; ]", line, maxsplit=1)[0])
    return names


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("pypi", "npm"):
        sys.exit(__doc__)
    eco = sys.argv[1]
    names = names_from_file(sys.argv[3], eco) if sys.argv[2] == "-f" else sys.argv[2:]
    lookup = first_release_pypi if eco == "pypi" else first_release_npm
    now = dt.datetime.now(dt.timezone.utc)
    missing = 0
    for name in names:
        try:
            created = lookup(name)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"MISSING  {name:40s} not on {eco} - do NOT install; possible slopsquatting target")
                missing += 1
                continue
            print(f"ERROR    {name:40s} HTTP {e.code}")
            continue
        except urllib.error.URLError as e:
            print(f"ERROR    {name:40s} {e.reason}")
            continue
        if not created:
            print(f"UNKNOWN  {name:40s} no release date")
            continue
        when = dt.datetime.fromisoformat(created.replace("Z", "+00:00"))
        age = (now - when).days
        tag = "NEW     " if age < NEW_DAYS else "OK      "
        print(f"{tag} {name:40s} first published {when.date()} ({age} days ago)")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
