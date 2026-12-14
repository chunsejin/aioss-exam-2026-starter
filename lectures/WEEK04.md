# 4. Asynchronous Work - Collaborate from Anywhere
---

## 비동기 협업: 언제 어디서나 함께하기
---

## 📊 학습 목표

이 세션을 마치면 다음을 할 수 있습니다:
- 비동기 협업의 핵심 원칙 이해
- 효과적인 비동기 커뮤니케이션 도구 활용
- 문서 중심 개발 문화 구축
- 시간대를 넘어선 글로벌 협업 실천
---

## 🌍 왜 비동기 협업인가?
---

### 현대 개발 환경의 변화

```
전통적 환경:
🏢 같은 사무실
⏰ 같은 시간대
👥 동시 회의
💬 실시간 소통

현대 환경:
🏠 원격 근무
🌏 글로벌 팀
⏰ 다양한 시간대
💻 분산 협업
```
---

### 동기 vs 비동기
---

#### 동기(Synchronous) 커뮤니케이션
```
특징:
- 실시간 대화
- 즉각적 피드백
- 높은 참여 요구

예시:
- 회의
- 전화
- 실시간 채팅
- 페어 프로그래밍

장점: 빠른 의사결정, 직관적 소통
단점: 시간대 제약, 인터럽션, 비효율
```
---

#### 비동기(Asynchronous) 커뮤니케이션 ⭐
```
특징:
- 시간차 대화
- 숙고된 응답
- 유연한 참여

예시:
- 이메일
- 이슈 코멘트
- Pull Request 리뷰
- 문서화

장점: 유연성, 생산성, 문서화, 글로벌 협업
단점: 느린 피드백, 오해 가능성
```
---

## 🎯 비동기 협업의 핵심 원칙
---

### 1. Default to Async (기본은 비동기)

```
질문: 이게 꼭 동기여야 하나?

❌ 동기로 하지 말아야 할 것:
- 단순 정보 공유
- 상태 업데이트
- 코드 리뷰
- 일반적인 질문

✅ 동기로 해야 할 것:
- 긴급한 이슈
- 복잡한 의사결정
- 브레인스토밍
- 팀 빌딩
```
---

### 2. Write Things Down (모든 것을 기록하라)

```
구두 → 휘발성
문서 → 영구성

✅ 문서화해야 할 것:
- 결정 사항 및 배경
- 아키텍처 설계
- API 명세
- 트러블슈팅 가이드
- 회의 노트
- FAQ
```
---

### 3. Transparency (투명성)

```
공개적으로 소통하라:
- Private DM ❌
- Public Channel ✅

왜?
- 지식 공유
- 중복 질문 방지
- 팀 학습
- 검색 가능성
```
---

### 4. Over-communicate (과잉 소통)

```
비동기 환경에서는:
- 명확하게
- 자세하게
- 컨텍스트 포함
- 예상 응답 시간 명시

예시:
"이거 확인 부탁드립니다" ❌
"다음 주 릴리스 전까지 이 PR 리뷰 부탁드립니다. 특히 auth 로직 부분에 대한 피드백이 필요합니다." ✅
```
---

### 5. Respect Time Zones (시간대 존중)

```
팀 분포: San Francisco, London, Seoul

❌ 나쁜 예:
"지금 회의 가능하세요?"
(누군가는 새벽 3시)

✅ 좋은 예:
"다음 주 화요일 UTC 14:00 회의 어떠신가요?"
"24시간 내 피드백 부탁드립니다"
```
---

## 🛠️ 비동기 협업 도구
---

### 1. GitHub Discussions 💬

```
용도:
- 질문 & 답변
- 아이디어 논의
- 공지사항
- RFC (Request for Comments)

vs Issues:
Issues: 실행 가능한 작업
Discussions: 열린 토론
```
---

#### Discussions 카테고리 설정

```
📢 Announcements (공지)
- 팀 업데이트
- 릴리스 노트
- 정책 변경

💡 Ideas (아이디어)
- 기능 제안
- 개선 사항
- 브레인스토밍

❓ Q&A (질문 & 답변)
- 기술 질문
- 사용법
- 트러블슈팅

🎉 Show and Tell (공유)
- 성과 발표
- 학습 내용
- 팁 & 트릭

📚 General (일반)
- 자유 토론
- 잡담
```
---

#### Discussions 예시

```markdown
Title: [RFC] 새로운 인증 시스템 도입

## 🎯 목적
현재 세션 기반 인증을 JWT로 전환하는 것에 대해 의견을 구합니다.

## 🔍 배경
- 현재 시스템의 한계: 확장성 문제
- 마이크로서비스 아키텍처로 전환 예정
- 모바일 앱 지원 필요

## 💡 제안
### 옵션 1: JWT (JSON Web Token)
장점:
- Stateless
- 확장 용이
- 표준화

단점:
- 토큰 revoke 어려움
- 크기가 큼

### 옵션 2: OAuth 2.0
장점:
- 산업 표준
- 다양한 grant types
- 보안성

단점:
- 복잡성
- 구현 시간

## 🗳️ 투표
어떤 옵션을 선호하시나요?

## 💬 의견
의견을 자유롭게 남겨주세요!

## ⏰ 타임라인
- 논의 기간: 1주일
- 결정: 2025-01-15
- 구현 시작: 2025-01-22
```
---

### 2. GitHub Wiki 📚

```
용도:
- 프로젝트 문서
- 온보딩 가이드
- 개발 가이드
- 아키텍처 문서
```
---

#### Wiki 구조 예시

```
Home
├── Getting Started
│   ├── Development Setup
│   ├── First Contribution
│   └── Coding Standards
│
├── Architecture
│   ├── System Overview
│   ├── Database Schema
│   └── API Design
│
├── Guides
│   ├── Deployment Guide
│   ├── Testing Guide
│   └── Troubleshooting
│
└── References
    ├── API Documentation
    ├── Environment Variables
    └── Third-party Services
```
---

#### Wiki 페이지 예시

```markdown
# Development Setup

## Prerequisites
- Node.js 18+
- PostgreSQL 14+
- Redis 6+

## Installation

### 1. Clone Repository
```bash
git clone https://github.com/org/repo.git
cd repo
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Environment Setup
```bash
cp .env.example .env
---

# Edit .env with your configuration
```

### 4. Database Setup
```bash
npm run db:migrate
npm run db:seed
```

### 5. Run Development Server
```bash
npm run dev
```

Visit http://localhost:3000

## Common Issues
[링크: Troubleshooting Wiki 페이지]

## Next Steps
- [First Contribution Guide]
- [Coding Standards]
```
---

### 3. Architecture Decision Records (ADR) 📝

ADR은 중요한 아키텍처 결정을 문서화하는 방법입니다.
---

#### ADR 템플릿

```markdown
# ADR-001: JWT 기반 인증 도입

## Status
Accepted (제안됨 | 수락됨 | 거부됨 | 폐기됨)

## Date
2025-01-10

## Context
현재 우리 시스템은 세션 기반 인증을 사용하고 있습니다.
그러나 다음과 같은 문제가 있습니다:
- 수평 확장 시 세션 공유 문제
- 마이크로서비스 간 인증 어려움
- 모바일 앱 지원 제한

## Decision
JWT (JSON Web Token) 기반 인증으로 전환합니다.

## Consequences

### Positive (긍정적)
- Stateless 인증으로 확장성 향상
- 마이크로서비스 아키텍처에 적합
- 표준 라이브러리 풍부
- 모바일 앱 지원 용이

### Negative (부정적)
- 토큰 revoke 메커니즘 필요
- 페이로드 크기 증가
- XSS 공격 취약성 (대응 필요)

### Mitigation (완화)
- Refresh Token 도입
- 짧은 만료 시간 (15분)
- HTTP-only 쿠키 사용
- CSRF 토큰 추가

## Alternatives (대안)

### OAuth 2.0
- 더 표준화되었지만 복잡
- 현재 팀 규모에 과함

### API Keys
- 간단하지만 보안 취약
- 사용자별 인증 어려움

## References
- [JWT.io](https://jwt.io)
- [OWASP JWT Cheat Sheet](https://...)
```
---

#### ADR 파일 구조

```
docs/adr/
├── README.md
├── 0001-use-jwt-authentication.md
├── 0002-adopt-microservices.md
├── 0003-choose-postgresql.md
└── template.md
```
---

#### ADR 자동화

```bash
# ADR 생성 스크립트
#!/bin/bash
# create-adr.sh

TITLE=$1
NUMBER=$(ls docs/adr/*.md | wc -l)
NUMBER=$(printf "%04d" $NUMBER)

cat > docs/adr/${NUMBER}-${TITLE}.md << EOF
# ADR-${NUMBER}: ${TITLE}

## Status
Proposed

## Date
$(date +%Y-%m-%d)

## Context


## Decision


## Consequences

### Positive

### Negative

### Mitigation

## Alternatives


## References

EOF

echo "Created docs/adr/${NUMBER}-${TITLE}.md"
```

사용:
```bash
./create-adr.sh "use-graphql-for-api"
```
---

### 4. RFC (Request for Comments) 📄

RFC는 주요 변경사항에 대한 피드백을 수집하는 프로세스입니다.
---

#### RFC 프로세스

```
1. 초안 작성
   ↓
2. GitHub Discussion에 RFC 포스팅
   ↓
3. 피드백 수집 (1-2주)
   ↓
4. 수정 및 업데이트
   ↓
5. 최종 결정 (승인/거부)
   ↓
6. 구현 또는 폐기
```
---

#### RFC 템플릿

```markdown
# RFC: API v2 설계

## Summary (요약)
기존 REST API의 한계를 극복하기 위해 GraphQL 기반 API v2를 도입합니다.

## Motivation (동기)
### 현재 문제점
- Over-fetching: 불필요한 데이터 전송
- Under-fetching: 여러 요청 필요
- API 버전 관리의 복잡성
- 문서화 자동화 부족

### 목표
- 클라이언트 주도적 데이터 요청
- 단일 엔드포인트
- 타입 시스템
- 자동 문서화

## Detailed Design (상세 설계)
### GraphQL Schema
```graphql
type User {
  id: ID!
  name: String!
  email: String!
  posts: [Post!]!
}

type Post {
  id: ID!
  title: String!
  content: String!
  author: User!
}

type Query {
  user(id: ID!): User
  posts(limit: Int): [Post!]!
}
```

### Implementation Plan
1. Phase 1: Schema 설계 (2주)
2. Phase 2: 기본 Resolver 구현 (3주)
3. Phase 3: 인증/권한 (2주)
4. Phase 4: 최적화 (2주)
5. Phase 5: 마이그레이션 (4주)

## Drawbacks (단점)
- 학습 곡선
- 캐싱 복잡도
- 파일 업로드 제한
- N+1 쿼리 문제

## Alternatives (대안)
### 1. REST API v2
- 장점: 팀 익숙함, 표준화
- 단점: 기존 문제 해결 어려움

### 2. gRPC
- 장점: 성능, 타입 안정성
- 단점: 웹 지원 제한, 복잡성

## Adoption Strategy (도입 전략)
### Phase 1: Parallel Run (병렬 실행)
- REST API 유지
- GraphQL API 추가
- 점진적 마이그레이션

### Phase 2: Gradual Migration
- 새 기능: GraphQL 우선
- 기존 기능: 단계적 전환
- 6개월 전환 기간

### Phase 3: Deprecation
- REST API v1 deprecated
- 1년 지원 기간
- v1 종료

## Unresolved Questions (미해결 질문)
- Subscription 지원 시기는?
- Caching 전략은?
- 모니터링 도구는?

## Timeline (일정)
- RFC 논의: 2주
- 결정: 2025-01-20
- POC: 2025-02-01
- 구현 시작: 2025-03-01
```
---

## ⏰ 시간대 관리
---

### 팀 시간대 시각화

```
🌍 Global Team

San Francisco (UTC-8)  |  9 AM ─────────── 5 PM
London (UTC+0)         |         5 PM ─── 1 AM
Seoul (UTC+9)          |  2 AM ────────── 10 AM

Overlap: 5 PM - 9 AM PST (❌ None!)
```
---

### 해결책
---

#### 1. "Core Hours" 정의
```
팀 합의된 핵심 시간:
- 동기 회의 가능 시간
- 빠른 응답 기대 시간

예시:
UTC 12:00 - 16:00
(SF: 4 AM - 8 AM ❌ 현실적이지 않음)

대안:
- 주 2회 rotating meeting times
- 비동기 기본, 동기는 예외
```
---

#### 2. 시간대 자동 변환

```javascript
// Slack에서 시간대 자동 변환
!time 14:00 UTC

Bot 응답:
📅 UTC 14:00
🇺🇸 SF: 06:00 AM
🇬🇧 London: 14:00 (2 PM)
🇰🇷 Seoul: 23:00 (11 PM)
```
---

#### 3. 회의 시간 찾기 도구

- **World Time Buddy**: 시간대 비교
- **Calendly**: 자동 스케줄링
- **Doodle**: 투표 기반 일정
---

## 📝 효과적인 비동기 커뮤니케이션
---

### 1. 명확한 제목

```
❌ 나쁜 예:
"질문"
"도움 필요"
"PR 리뷰"

✅ 좋은 예:
"[Question] JWT 토큰 만료 시간 설정 방법"
"[Help Needed] PostgreSQL 연결 오류 (ECONNREFUSED)"
"[PR Review] #123 - User authentication 구현 (긴급)"
```
---

### 2. 컨텍스트 제공

```
❌ 나쁜 예:
"이거 안되는데요?"

✅ 좋은 예:
환경: macOS 13, Node.js 18.15
증상: npm install 시 EACCES 오류
시도한 것:
- sudo npm install (실패)
- npm cache clean (실패)
에러 로그: [첨부]
```
---

### 3. 액션 아이템 명시

```
❌ 나쁜 예:
"이거 어떻게 생각하세요?"

✅ 좋은 예:
"다음 주 금요일까지 이 제안에 대한 의견 부탁드립니다:
1. 찬성/반대 의견
2. 대안 제시
3. 우려사항
응답 없으면 승인으로 간주하겠습니다."
```
---

### 4. 마감 시한 설정

```
✅ 좋은 예:
"⏰ 2025-01-15 17:00 UTC까지"
"🔴 긴급: 24시간 내"
"🟡 일반: 3일 내"
"🟢 여유: 1주일 내"
```
---

## 🤖 비동기 워크플로우 자동화
---

### 1. 자동 응답

```yaml
# .github/workflows/auto-response.yml
name: Auto Response

on:
  issues:
    types: [opened]

jobs:
  comment:
    runs-on: ubuntu-latest
    steps:
      - name: Comment on new issue
        uses: actions/github-script@v6
        with:
          script: |
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: `👋 이슈를 열어주셔서 감사합니다!
              
              팀이 검토 중이며 1-2 영업일 내에 응답드리겠습니다.
              
              긴급한 경우 \`urgent\` 라벨을 추가해주세요.`
            })
```
---

### 2. SLA (Service Level Agreement) 추적

```yaml
# .github/workflows/sla-tracker.yml
name: SLA Tracker

on:
  schedule:
    - cron: '0 */6 * * *'  # 6시간마다

jobs:
  check-sla:
    runs-on: ubuntu-latest
    steps:
      - name: Check Issue SLA
        uses: actions/github-script@v6
        with:
          script: |
            const issues = await github.rest.issues.listForRepo({
              owner: context.repo.owner,
              repo: context.repo.repo,
              state: 'open',
              labels: 'needs-response'
            });
            
            const now = new Date();
            const slaHours = 48;
            
            for (const issue of issues.data) {
              const created = new Date(issue.created_at);
              const hours = (now - created) / (1000 * 60 * 60);
              
              if (hours > slaHours) {
                await github.rest.issues.addLabels({
                  owner: context.repo.owner,
                  repo: context.repo.repo,
                  issue_number: issue.number,
                  labels: ['sla-breach']
                });
              }
            }
```
---

### 3. 주간 요약

```yaml
# .github/workflows/weekly-summary.yml
name: Weekly Summary

on:
  schedule:
    - cron: '0 9 * * 1'  # 매주 월요일 9시

jobs:
  summary:
    runs-on: ubuntu-latest
    steps:
      - name: Generate Summary
        run: |
          echo "# 주간 요약 ($(date +'%Y-%m-%d'))" > summary.md
          echo "" >> summary.md
          echo "## 📊 통계" >> summary.md
          echo "- PR 머지: $(gh pr list --state merged --json number | jq length)" >> summary.md
          echo "- 이슈 해결: $(gh issue list --state closed --json number | jq length)" >> summary.md
          
      - name: Post to Discussions
        run: |
          gh api repos/${{ github.repository }}/discussions \
            --method POST \
            -f category="Announcements" \
            -f title="주간 요약" \
            -f body="$(cat summary.md)"
```
---

## 📚 실습 과제
---

### 과제 1: Discussions 설정
1. GitHub Discussions 활성화
2. 카테고리 구성
3. 첫 Discussion 작성 (RFC 형식)
4. 팀원 피드백 수집
---

### 과제 2: Wiki 구축
1. 프로젝트 Wiki 생성
2. 최소 3개 페이지 작성:
   - Getting Started
   - Development Guide
   - Troubleshooting
3. 링크 구조 형성
---

### 과제 3: ADR 작성
1. ADR 템플릿 생성
2. 최근 기술 결정 문서화
3. `docs/adr/` 디렉토리 구성
4. README에 ADR 링크
---

### 과제 4: 비동기 워크플로우
1. Issue 자동 응답 설정
2. SLA 추적 자동화
3. 주간 요약 자동 생성
4. 문서화
---

## 🔗 참고 자료
---

### 필수 읽기
- [GitLab's Guide to All-Remote](https://about.gitlab.com/company/culture/all-remote/)
- [Basecamp's Guide to Internal Communication](https://basecamp.com/guides/how-we-communicate)
- [ADR GitHub Organization](https://adr.github.io/)
---

### 도구
- **문서화**: Notion, Confluence, GitBook
- **비동기 소통**: GitHub Discussions, Slack, Discord
- **시간대**: World Time Buddy, Every Time Zone
---

### 추가 자료
- "Remote: Office Not Required" - Jason Fried
- "The Year Without Pants" - Scott Berkun
- "Team Topologies" - Matthew Skelton
---

## 💡 핵심 요약
---

### 기억해야 할 것
1. **Default to Async** - 기본은 비동기
2. **Write Things Down** - 모든 것을 기록
3. **Over-communicate** - 과잉 소통
4. **Be Respectful** - 시간대 존중
5. **Automate** - 자동화로 효율화
---

### Best Practices
- 📝 모든 결정을 문서화 (ADR)
- 💬 공개 채널에서 소통
- ⏰ 응답 시간 명시
- 🔍 검색 가능하게 작성
- 🤖 반복 작업 자동화
---

### 다음 단계
- GitHub Discussions 활성화
- ADR 프로세스 도입
- Wiki로 지식 베이스 구축
- 비동기 우선 문화 형성


**"The future is asynchronous."** - Remote Work Revolution

