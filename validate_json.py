"""Validate UTF-8 JSON files and detect duplicate keys. Python 3.9+."""
import argparse
import json
from pathlib import Path


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key: {key!r}")
        obj[key] = value
    return obj


def reject_constant(value):
    raise ValueError(f"non-standard JSON constant: {value}")


def validate(path):
    with Path(path).open(encoding="utf-8-sig") as stream:
        return json.load(stream, object_pairs_hook=unique_object,
                         parse_constant=reject_constant)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="JSON files or directories")
    args = parser.parse_args()
    files = set()
    failures = 0
    for path in args.paths:
        if path.is_dir():
            found = list(path.rglob("*.json"))
            if not found:
                print(f"ERROR {path}: no JSON files found")
                failures += 1
            files.update(found)
        elif path.is_file():
            files.add(path)
        else:
            print(f"ERROR {path}: path not found")
            failures += 1
    for path in sorted(files):
        try:
            validate(path)
            print(f"OK {path}")
        except (OSError, UnicodeError, ValueError) as exc:
            print(f"ERROR {path}: {exc}")
            failures += 1
    print(f"Checked {len(files)} file(s); {failures} error(s).")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
