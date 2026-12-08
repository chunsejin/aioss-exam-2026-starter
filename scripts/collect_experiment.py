import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def summarize(events: list[dict[str, str]]) -> dict[str, object]:
    # TODO WEEK18: aggregate model conversion and make the release decision.
    raise NotImplementedError("Implement experiment aggregation")


def main() -> None:
    with (ROOT / "data/experiment_events.csv").open(encoding="utf-8", newline="") as handle:
        report = summarize(list(csv.DictReader(handle)))

    output = ROOT / "artifacts/experiment.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
