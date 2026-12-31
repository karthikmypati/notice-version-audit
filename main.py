"""Find participants needing an updated notice by comparing their latest acknowledged integer version with the required version for their product."""
import argparse
import json
import sys
from pathlib import Path



def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    latest = {}
    for user, app, version in data["seen"]:
        key = user, app
        latest[key] = max(version, latest.get(key, 0))
    return [[user, app, data["required"][app]] for user, app in data["members"]
            if latest.get((user, app), 0) < data["required"][app]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
