"""Create or reuse the exam issues in a student's repository."""

import argparse
import json
import re
import subprocess
from pathlib import Path

ISSUE_TOPICS = (
    ("WEEK01", "배포 지표 산출"),
    ("WEEK04", "이슈·PR과 비동기 인계"),
    ("WEEK06", "GitHub Actions 품질 게이트"),
    ("WEEK07", "워크플로우 실행 최적화"),
    ("WEEK08", "의존성 및 업데이트 정책"),
    ("WEEK09", "Vercel과 GitHub Pages 배포"),
    ("WEEK12", "Shift-left 회귀 테스트"),
    ("WEEK10", "Feature Flag와 장애 폴백"),
    ("WEEK18", "Build-Measure-Learn 판단"),
)
HEADING = re.compile(r"^## .+$", re.MULTILINE)
WEEK = re.compile(r"## (WEEK\d{2}) — (.+) \(\d+점\)")


def questions(path: Path) -> list[tuple[str, str, str]]:
    document = path.read_text(encoding="utf-8-sig")
    headings = list(HEADING.finditer(document))
    result = []
    for index, heading in enumerate(headings):
        match = WEEK.fullmatch(heading[0])
        if match:
            end = headings[index + 1].start() if index + 1 < len(headings) else len(document)
            week, title = match.groups()
            result.append((week, title, document[heading.end():end].strip()))
    if tuple(week for week, _, _ in result) != tuple(week for week, _ in ISSUE_TOPICS):
        raise ValueError("Use the official PROBLEMS.md with nine exam sections in order.")
    return result


def gh(*args: str, input_text: str | None = None) -> str:
    result = subprocess.run(
        ["gh", *args], input=input_text, capture_output=True, encoding="utf-8", check=True
    )
    return result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="Explicit target repository OWNER/REPO")
    parser.add_argument("--problems", type=Path, help="Optional Markdown source for issue bodies")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not args.dry_run and not args.repo:
        parser.error("--repo is required when creating issues")

    try:
        tasks = questions(args.problems) if args.problems else [
            (week, title, f"시험 문제 PDF의 {week} 요구사항과 완료 조건에 따라 이 항목을 처리합니다.")
            for week, title in ISSUE_TOPICS
        ]
        if args.dry_run:
            for week, title, _ in tasks:
                print(f"[{week}] {title}")
            return 0

        issues = json.loads(gh(
            "issue", "list", "-R", args.repo, "--state", "all", "--limit", "300",
            "--json", "title,url",
        ))
        for week, title, body in tasks:
            prefix = f"[{week}]"
            existing = next((item["url"] for item in issues if item["title"].startswith(prefix)), None)
            if existing is None:
                existing = gh(
                    "issue", "create", "-R", args.repo, "--title", f"{prefix} {title}",
                    "--body-file", "-", input_text=body + "\n",
                )
            print(f"{prefix} {existing}")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        detail = exc.stderr if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        parser.exit(1, f"{detail.strip()}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
