"""Build a static release summary for GitHub Pages."""

import argparse
import json
import os
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--out", type=Path, default=Path("dist"))
    args = parser.parse_args()

    path = ROOT / "artifacts/experiment.json"
    campus = os.getenv("CAMPUS_ID", "local")
    data = {"run_id": args.run_id, "campus_id": campus}
    summary = "<p>실험 결과가 아직 없습니다.</p>"
    if path.is_file():
        experiment = json.loads(path.read_text(encoding="utf-8-sig"))
        data["experiment"] = experiment
        lift = escape(str(experiment.get("lift_pp", "—")))
        decision = escape(str(experiment.get("decision", "—")))
        summary = f"<p>수강 신청 전환율 차이 <strong>{lift}%p</strong> · 판단 <strong>{decision}</strong></p>"

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "release.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.out / "index.html").write_text(f"""<!doctype html>
<html lang="ko">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>다음 강의 추천 서비스</title>
<style>
  body {{ margin: 0; color: #162135; background: #eef2f6; font: 1rem/1.6 system-ui, sans-serif; }}
  main {{ max-width: 44rem; margin: 4rem auto; padding: 2rem; background: white; }}
  h1 {{ margin: 0; line-height: 1.2; }}
  code {{ overflow-wrap: anywhere; }}
  a {{ color: #145399; }}
</style>
<main>
  <h1>다음 강의 추천 서비스</h1>
  <p>캠퍼스 {escape(campus)} · 배포 실행 번호 <code>{escape(args.run_id)}</code></p>
  <h2>실험 요약</h2>
  {summary}
  <p><a href="./release.json">릴리스 데이터 (JSON)</a></p>
</main>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    main()
