# AI OSS 실습시험 · 학생용 저장소

**[학생용 시험문제 PDF 열기](AIOSS-2026-Exam-Questions.pdf)** · 19쪽 · 60분 · 100점　|　[필수 강의자료](lectures/README.md)

캠퍼스 학습 앱은 학생이 한 강의를 마치면 다음 강의를 추천합니다. 추천 카드를 본 학생은 `served`, 추천 강의를 신청한 학생은 `accepted`로 기록합니다. 새 모델이 실패해도 기존 추천은 계속 제공해야 합니다. 운영팀은 두 모델의 수강 신청률 차이를 보고 확대 여부를 결정합니다.

시험문제 PDF는 저장소 루트에 있습니다. `Use this template`으로 만든 개인 저장소에도 함께 복사됩니다. 이미 개인 저장소를 만들었다면 [스타터에서 PDF를 직접 열어 보세요](https://github.com/chunsejin/aioss-exam-2026-starter/blob/main/AIOSS-2026-Exam-Questions.pdf). 시험 시작 후에 이슈를 만들고 작업하세요.

## 시험 전 필수 확인

1. 스타터 저장소의 **Invitation**을 받은 계정으로 로그인해 **Accept invitation**을 확인합니다.
2. 스타터의 **Use this template → [Create a new repository](https://github.com/chunsejin/aioss-exam-2026-starter/generate)**에서 본인 계정의 **Private** 시험 저장소를 만듭니다.
3. 본인 저장소의 **Settings → Collaborators → Add people**에서 **`jhparkland`를 필수 초대**합니다. 기존 채점 계정 `chunsejin`도 초대하고 Collaborators 화면에서 두 계정의 수락 상태를 확인합니다.

## 강의자료 활용 필수

**시험 전 [강의자료 목록](lectures/README.md)에서 네 주차의 필수 구간을 모두 열어 두세요.** `Use this template`으로 만든 개인 저장소에는 원문과 필수 구간이 함께 복사됩니다. 별도의 강의 저장소 권한은 필요하지 않습니다.

- [WEEK04 · 비동기 작업의 맥락과 다음 조치](lectures/required/WEEK04.md)
- [WEEK09 · Health Check & Rollback](lectures/required/WEEK09.md)
- [WEEK10 · CanaryRelease 클래스의 stages 배열](lectures/required/WEEK10.md)
- [WEEK18 · A/B 테스팅의 improvement 계산식](lectures/required/WEEK18.md)

AI를 사용할 때도 강의 예시의 설정값과 계산식을 확인하세요. 다른 값을 적용하면 복구 훈련이나 비공개 검사에서 실패할 수 있습니다. 강의자료 열람과 AI 첨부 여부는 수집하지 않습니다.

이미 개인 저장소를 만들었는데 `lectures/` 폴더가 없다면 [스타터의 강의자료 목록](https://github.com/chunsejin/aioss-exam-2026-starter/tree/main/lectures)에서 바로 열어 보세요. 기존 작업을 유지하고 저장소를 다시 만들지 마세요.

## 시험 전에 완료할 설정

1. Git, GitHub CLI, Python 3.11 또는 3.12, Node.js 22와 npm을 설치합니다. `git config user.name`과 `git config user.email`을 확인합니다.
2. 본인 시험 저장소를 PC에 복제합니다. `OWNER/MY-EXAM-REPO`를 방금 만든 비공개 저장소 이름으로 바꿉니다.

   ```shell
   gh auth login --hostname github.com
   gh auth status
   gh auth setup-git
   gh repo clone OWNER/MY-EXAM-REPO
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
   python scripts/build_site.py --run-id local --out dist
   python -m uvicorn app.main:app
   ```

   가상환경 활성화 정책에 걸리면 PowerShell에서 `.\.venv\Scripts\python.exe`로 위 Python 명령을 실행합니다. 브라우저에서 `http://127.0.0.1:8000/health`가 열리고, `dist/index.html`이 생성되는지 확인합니다.

4. GitHub Settings → Pages → Build and deployment의 Source를 **GitHub Actions**로 선택합니다. 비공개 저장소에서 선택할 수 없으면 수업에서 비공개 Pages 지원 저장소를 배정받습니다. Pages 사이트와 Vercel API에는 제공된 합성 데이터만 게시합니다.
5. 시험 전에 개인 저장소에서 `python scripts/campus.py --setup OWNER/REPO`를 한 번 실행합니다. 저장소 Actions 변수 `CAMPUS_ID=donga`와 해당 캠퍼스용 임의의 실습 Secret `CAMPUS_PARTNER_KEY`를 생성합니다. 재실행하면 연동 키가 교체됩니다. 키의 캠퍼스 접두어와 형식을 검사하는 모의 연동입니다. 실제 대학 시스템의 인증 정보는 사용하지 않습니다.

   Vercel에서 별도 프로젝트를 연결합니다. Actions가 배포를 담당하므로 Vercel의 Git 자동 배포 연결은 생략합니다. 프로젝트 프레임워크는 FastAPI, Root Directory는 저장소 루트로 설정합니다. 운영 도메인의 `/health`가 익명 사용자에게 접근 가능한지 파일럿에서 확인합니다.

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

6. Actions 탭에서 `Exam preflight`를 실행합니다. 이 워크플로는 캠퍼스 연결, 기본 테스트, GitHub Pages 접근, Vercel 프로젝트 인증을 확인합니다. Pages 게시 원본은 Settings에서 확인합니다.

   ```shell
   gh workflow run preflight.yml --ref main
   gh run list --workflow preflight.yml
   gh run watch RUN_ID --exit-status
   ```

사전 연습은 별도 저장소에서 진행합니다. 시험용 저장소의 `[WEEKXX]` 이슈는 시험 시작 뒤 등록합니다.

## 시험 중 GitHub CLI 사용

시험 시작 후 자신의 저장소 이름으로 아래 명령을 실행합니다. 명령은 PDF의 문항에 대응하는 이슈 8개를 등록하며, 기존 이슈가 있으면 재사용합니다.

```shell
python scripts/exam_issues.py --repo OWNER/REPO
gh issue list --state open
gh issue view ISSUE_NUMBER
git switch -c exam/recommendation-release
git push -u origin HEAD
gh workflow run drill.yml --ref exam/recommendation-release
gh run list --workflow drill.yml --branch exam/recommendation-release
# 첫 실패를 확인하고 WEEK09 이슈에 기록한 뒤 설정을 변경합니다.
git add ops/recovery.json
git commit -m "fix: update recovery policy"
git push
# 수정 후 자동 실행을 확인하고 복구 기록을 남깁니다.
# 이후 다른 문항도 작은 커밋으로 작업하고 push합니다.
gh pr create --base main --title "feat: release recommendation v2" --body-file PATH_TO_PR_BODY
gh issue comment ISSUE_NUMBER --body "진행 상황과 다음 확인 방법을 입력"
gh run list --workflow ci.yml
gh pr checks PR_NUMBER --watch
gh pr merge PR_NUMBER --squash --delete-branch
gh issue list --state closed
```

`PATH_TO_PR_BODY`에는 `.github/pull_request_template.md`의 항목을 사용해 변경 요약, 검증 명령, 롤백 계획, 완료한 이슈별 `Closes #번호`를 적습니다. PR 병합 외에 직접 종료할 때는 `gh issue close ISSUE_NUMBER --reason completed`를 사용합니다. **Open 3점**과 **Closed 3점**은 각각 기준을 충족한 고유 주차가 3개·6개·8개일 때 1·2·3점입니다. 제출에는 PR 번호, Actions 실행 번호와 운영 URL을 사용합니다.

## 시험 중 진행 기록

작업 브랜치 이름은 `exam/`으로 시작합니다. 처음 실행한 `drill.yml`의 실패는 시험에 포함된 훈련입니다. 같은 브랜치에서 `ops/recovery.json`을 수정해 push하면 훈련이 자동으로 실행됩니다. 미실행 시 같은 브랜치에서 다시 dispatch합니다. 스크립트와 훈련 워크플로 파일은 그대로 둡니다. 운영 서비스나 실제 Secret은 변경하지 않습니다.

아래 명령에서 N과 M은 각각 WEEK09와 WEEK18의 실제 이슈 번호입니다. RUN_URL은 해당 GitHub Actions 실행 화면의 전체 주소입니다. 각 댓글은 실제 시점에 한 번씩 별도로 작성합니다. 문구를 자신의 관찰 내용으로 바꾸세요.

```shell
gh issue comment N --body "[INCIDENT] RUN_URL 증상과 원인 가설, 복구 계획"
gh issue comment N --body "[RECOVERED] RUN_URL 복구 결과와 남은 확인 사항"
gh issue comment M --body "[START] 가설과 확인할 지표"
gh issue comment M --body "[CHECK] 실제 측정값과 다음 행동"
```

학생 본인 계정으로 시험 중에 작성한 원본 댓글을 확인합니다. 누락한 내용은 새 댓글로 남기고, PR을 병합하거나 이슈를 닫기 전에 기록을 마칩니다. 실패를 기록한 뒤 복구 실행을 시작하세요. 두 실행의 URL은 서로 달라야 합니다.

## 마지막 3분 · 제출

개인 GitHub 저장소 **main 브랜치 루트**에 정확히 **`summary.JSON`**을 올립니다. 마감 전 GitHub의 Add file → Create new file에서 작성하거나 최신 main에서 이 파일만 커밋·푸시합니다. 비밀값은 적지 않습니다. `push` 아래에 `paths-ignore: ['summary.JSON']`을 설정하여 제출만으로 다시 배포되지 않게 합니다. 키 이름과 예시는 시험 PDF 마지막 장을 확인합니다. 미완료 항목은 `null`을 사용합니다. 두 서비스의 `campus_id`와 `run_id`가 일치해야 합니다.

## 골격 파일

| 파일 | 시험 중 채울 내용 |
| --- | --- |
| `artifacts/baseline_metrics.json`, `EXAM_NOTES.md` | DORA 지표, OKR, TBD 판단 근거 |
| `.github/workflows/ci.yml`, `requirements-dev.txt`, `.github/dependabot.yml` | 품질 검증·배포 조건과 의존성 정책 |
| `ops/recovery.json` | 강의의 상태 점검 주기와 자동 복구 설정 |
| `app/feature_flags.py`, `app/main.py` | 기본 OFF, 버킷 롤아웃과 모델 폴백 |
| `scripts/collect_experiment.py` | 이벤트 집계와 출시 판단 |

시험 전 기본 검사에서는 제공된 검증 네 건이 통과합니다. 상태 확인 API, 고정 점수 모델, 사이트 빌드와 배포 실행 번호 검증을 제공합니다.
