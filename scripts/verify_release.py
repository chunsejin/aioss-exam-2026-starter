"""Check that a public deployment serves the expected release SHA."""

import argparse
import json
import time
from urllib.error import URLError
from urllib.request import Request, urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("sha")
    parser.add_argument("--health", action="store_true")
    args = parser.parse_args()

    request = Request(args.url, headers={"Accept": "application/json", "Cache-Control": "no-cache"})
    for attempt in range(12):
        try:
            with urlopen(request, timeout=8) as response:
                payload = json.load(response)
            if payload.get("sha") == args.sha and (not args.health or payload.get("status") == "ok"):
                print(f"Verified {args.sha} at {args.url}")
                return
        except (URLError, TimeoutError, ValueError, AttributeError):
            pass
        if attempt < 11:
            time.sleep(5)
    parser.exit(1, f"Expected release {args.sha} did not become available at {args.url}\n")


if __name__ == "__main__":
    main()
