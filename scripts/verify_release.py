"""Check that a public deployment serves the expected Actions run ID."""

import argparse
import json
import os
import time
from urllib.error import URLError
from urllib.request import Request, urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("run_id")
    parser.add_argument("--health", action="store_true")
    args = parser.parse_args()

    request = Request(args.url, headers={"Accept": "application/json", "Cache-Control": "no-cache"})
    for attempt in range(12):
        try:
            with urlopen(request, timeout=8) as response:
                payload = json.load(response)
            if (payload.get("campus_id") == os.getenv("CAMPUS_ID", "local")
                    and payload.get("run_id") == args.run_id
                    and (not args.health or payload.get("status") == "ok")):
                print(f"Verified run {args.run_id} at {args.url}")
                return
        except (URLError, TimeoutError, ValueError, AttributeError):
            pass
        if attempt < 11:
            time.sleep(5)
    parser.exit(1, f"Expected run {args.run_id} did not become available at {args.url}\n")


if __name__ == "__main__":
    main()
