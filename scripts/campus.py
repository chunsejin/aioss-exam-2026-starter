"""Validate the simulated campus link without publishing the private key."""
import argparse
import os
import re
import secrets
import subprocess


def verify():
    campus = os.environ.get("CAMPUS_ID", "")
    key = os.environ.get("CAMPUS_PARTNER_KEY", "")
    if not re.fullmatch(r"[a-z][a-z0-9-]{1,30}", campus) or not re.fullmatch(
        re.escape(campus) + r":[0-9a-f]{32}", key
    ):
        raise SystemExit("Campus pairing failed. Check repository Secrets and Variables.")
    print("Campus pairing OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--setup", metavar="OWNER/REPO")
    args = parser.parse_args()
    if not args.setup:
        verify()
        return
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", args.setup):
        parser.error("Provide OWNER/REPO")
    repo = ["--repo", args.setup]
    subprocess.run(["gh", "variable", "set", "CAMPUS_ID", *repo, "--body", "donga"], check=True)
    subprocess.run(["gh", "secret", "set", "CAMPUS_PARTNER_KEY", *repo],
                   input="donga:" + secrets.token_hex(16), text=True, check=True)
    print("Campus pairing configured for", args.setup)


if __name__ == "__main__":
    main()
