# AI OSS 실습시험 · 학생용 저장소

60분 개인 실습시험(100점)의 준비용 템플릿입니다. 아래 절차로 개인 비공개 저장소를 만들고 환경을 점검합니다. 시험 시작 시 문제 PDF와 채점표를 제공합니다.

## 시험 전에 완료할 설정

1. Git, GitHub CLI, Python 3.11 또는 3.12, Node.js 22와 npm을 설치합니다. `git config user.name`과 `git config user.email`을 확인합니다.
2. 작업할 상위 디렉터리에서 GitHub에 로그인한 뒤 이 템플릿으로 개인 비공개 저장소를 생성합니다. 아래 명령은 PowerShell과 Bash에서 사용할 수 있습니다. `MY-EXAM-REPO`는 자신만의 저장소 이름으로 바꾸고, 교수자 계정 `chunsejin`을 Settings → Collaborators에서 초대합니다.

   ```shell
   gh auth login --hostname github.com
   gh auth status
   gh auth setup-git
   gh repo create MY-EXAM-REPO --private --template chunsejin/aioss-exam-2026-starter --clone
   cd MY-EXAM-REPO
   gh repo view --json nameWithOwner,visibility,defaultBranchRef
   gh issue list
   ```

3. 가상환경을 만든 뒤 PowerShell은 `.\.venv\Scripts\Activate.ps1`, Bash는 `source .venv/bin/activate`로 활성화합니다. 시험 전에는 제공된 단일 requirements 파일을 사용합니다.

   ```shell
   python -m venv .venv
   python -m pip install -r requirements.txt
   python -m ruff check app scripts tests
   python -m pytest -q
   python scripts/build_site.py --sha local --out dist
   python -m uvicorn app.main:app
   ```

   가상환경 활성화 정책에 걸리면 PowerShell에서 `.\.venv\Scripts\python.exe`로 위 Python 명령을 실행합니다. 브라우저에서 `http://127.0.0.1:8000/health`가 열리고, `dist/index.html`이 생성되는지 확인합니다.

4. GitHub Settings → Pages → Build and deployment의 Source를 **GitHub Actions**로 선택합니다. 비공개 저장소에서 선택할 수 없으면 수업에서 비공개 Pages 지원 저장소를 배정받습니다. Pages 사이트와 Vercel API에는 제공된 합성 데이터만 게시합니다.
5. Vercel에서 별도 프로젝트를 연결합니다. Actions가 배포를 담당하므로 Vercel의 Git 자동 배포 연결은 생략합니다. 프로젝트 프레임워크는 FastAPI, Root Directory는 저장소 루트로 설정합니다. 운영 도메인의 `/health`가 익명 사용자에게 접근 가능한지 파일럿에서 확인합니다.

   ```shell
   npx --yes vercel@58.8.0 login
   npx --yes vercel@58.8.0 link
   gh secret set VERCEL_TOKEN
   gh secret set VERCEL_ORG_ID
   gh secret set VERCEL_PROJECT_ID
   gh secret list
   gh variable set VERCEL_PRODUCTION_URL --body "https://PROJECT.vercel.app"
   ```

   `vercel link`가 생성한 `.vercel/project.json`에서 `orgId`, `projectId`를 확인해 입력합니다. 토큰은 Vercel의 프로젝트 접근 권한이 있는 계정에서 발급합니다. 값은 `gh secret set`의 프롬프트로 입력합니다. `PROJECT`는 Vercel의 Domains에서 확인한 운영 도메인으로 바꿉니다. [Vercel의 GitHub Actions 연결 안내](https://vercel.com/kb/guide/how-can-i-use-github-actions-with-vercel)

6. Actions 탭에서 `Exam preflight`를 실행합니다. 이 워크플로는 기본 테스트, GitHub Pages 접근, Vercel 프로젝트 인증을 확인합니다. Pages 게시 원본은 Settings에서 확인합니다.

   ```shell
   gh workflow run preflight.yml --ref main
   gh run list --workflow preflight.yml
   gh run watch RUN_ID --exit-status
   ```

사전 연습은 별도 저장소에서 진행합니다. 시험용 저장소의 `[WEEKXX]` 이슈는 시험 시작 뒤 등록합니다.

## 시험 중 GitHub CLI 사용

시험 시작 후 자신의 저장소 이름으로 아래 명령을 실행합니다. 명령은 PDF의 문항에 대응하는 이슈 9개를 등록하며, 기존 이슈가 있으면 재사용합니다.

```shell
python scripts/exam_issues.py --repo OWNER/REPO
gh issue list --state open
gh issue view ISSUE_NUMBER
git switch -c exam/recommendation-release
git push -u origin HEAD
gh pr create --base main --title "feat: release recommendation v2" --body-file PATH_TO_PR_BODY
gh issue comment ISSUE_NUMBER --body "진행 상황과 다음 확인 방법을 입력"
gh run list --workflow ci.yml
gh pr checks PR_NUMBER --watch
gh pr merge PR_NUMBER --squash --delete-branch
gh issue list --state closed
```

`PATH_TO_PR_BODY`에는 `.github/pull_request_template.md`의 항목을 사용해 변경 요약, 검증 명령, 롤백 계획, 완료한 이슈별 `Closes #번호`를 적습니다. PR 병합 외에 직접 종료할 때는 `gh issue close ISSUE_NUMBER --reason completed`를 사용합니다. **Open 3점**은 시험 중 생성한 이슈를, **Closed 3점**은 마감 전에 완료로 종료한 이슈를 평가합니다. 고유 주차 3개당 1점입니다.

## 골격 파일

| 파일 | 시험 중 채울 내용 |
| --- | --- |
| `artifacts/baseline_metrics.json`, `EXAM_NOTES.md` | 배포 지표와 판단 근거 |
| `.github/workflows/ci.yml`, `requirements-dev.txt`, `.github/dependabot.yml` | 품질 검증·배포 조건과 의존성 정책 |
| `tests/unit/test_rollout.py`, `tests/integration/test_api.py` | 지정된 테스트 자리의 `pytest.skip`을 실제 단언으로 교체 |
| `app/feature_flags.py`, `app/main.py` | 기본 OFF, 버킷 롤아웃과 모델 폴백 |
| `scripts/collect_experiment.py` | 이벤트 집계와 출시 판단 |

시험 전 기본 검사에서는 기존 API의 네 가지 검증이 통과하고, 두 회귀 테스트 자리에는 `SKIPPED`가 표시됩니다. 상태 확인 API, 고정 점수 모델, 사이트 빌드와 배포 SHA 검증은 그대로 사용할 수 있습니다.
