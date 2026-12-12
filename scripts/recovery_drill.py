"""Replay a campus outage on a virtual clock. No live services or secrets."""
import json
from pathlib import Path


def simulate(policy, healthy_at):
    attempts, interval = policy["attempts"], policy["interval_seconds"]
    rollback = policy["rollback"]
    if not (type(attempts) is int and 1 <= attempts <= 120 and
            type(interval) is int and 0 <= interval <= 60 and type(rollback) is bool):
        raise ValueError("Invalid recovery policy")
    for probe in range(attempts):
        elapsed = probe * interval
        if healthy_at is not None and elapsed >= healthy_at:
            return "next-v2", elapsed
    return ("baseline-v1" if rollback else "unavailable"), elapsed


def main():
    policy = json.loads(Path("ops/recovery.json").read_text(encoding="utf-8-sig"))
    print("incident HTTP 503 on next-v2, last healthy model baseline-v1", flush=True)
    selected, elapsed = simulate(policy, None)
    if selected != "baseline-v1":
        raise SystemExit("Recovery failed: no working model after probe exhaustion")
    # Replay a delayed but healthy candidate too. There is no real time.sleep().
    delayed, ready = simulate(policy, 290)
    if delayed != "next-v2" or ready > 300 or elapsed > 300:
        raise SystemExit("Probe schedule violates the course recovery window")
    print("recovered baseline-v1 HTTP 200; delayed startup next-v2 HTTP 200")


if __name__ == "__main__":
    main()
