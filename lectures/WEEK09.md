# 9. Deploying to Any Platform
---

## 모든 플랫폼으로 배포하기
---

## 📊 학습 목표

이 세션을 마치면 다음을 할 수 있습니다:
- 다양한 플랫폼에 자동 배포
- 컨테이너 기반 배포 구현
- 클라우드 플랫폼 배포 자동화
- 환경별 배포 전략 수립
- 무중단 배포 구현
---

## 🚀 배포 플랫폼 개요
---

### 배포 플랫폼 분류

```
1. Static Site Hosting
   - GitHub Pages
   - Netlify
   - Vercel
   - Cloudflare Pages

2. Platform as a Service (PaaS)
   - Heroku
   - Railway
   - Render
   - Fly.io

3. Container Platforms
   - Docker
   - Kubernetes
   - AWS ECS/EKS
   - Google Cloud Run

4. Cloud Providers (IaaS)
   - AWS (EC2, Lambda, S3)
   - Google Cloud Platform
   - Microsoft Azure
   - DigitalOcean
```
---

## 🌐 GitHub Pages 배포
---

### 정적 사이트 배포

```yaml
# .github/workflows/deploy-pages.yml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: true

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'
      
      - run: npm ci
      - run: npm run build
      
      - uses: actions/upload-pages-artifact@v2
        with:
          path: ./dist

  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    needs: build
    steps:
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v2
```
---

### React/Vue/Angular 배포

```yaml
# React
- name: Build
  run: |
    npm ci
    npm run build
  env:
    PUBLIC_URL: /repo-name

# Vue
- name: Build
  run: |
    npm ci
    npm run build
  env:
    NODE_ENV: production

# Angular
- name: Build
  run: |
    npm ci
    npm run build -- --base-href=/repo-name/
```
---

## ⚡ Vercel 배포
---

### vercel.json 설정

```json
{
  "version": 2,
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/node"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/"
    }
  ],
  "env": {
    "NODE_ENV": "production"
  }
}
```
---

### GitHub Actions 통합

```yaml
# .github/workflows/deploy-vercel.yml
name: Deploy to Vercel

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - uses: amondnet/vercel-action@v25
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          vercel-args: '--prod'
          working-directory: ./
```
---

### Vercel CLI 사용

```bash
# Vercel 설치
npm i -g vercel

# 로그인
vercel login

# 배포
vercel --prod

# 환경 변수 설정
vercel env add PRODUCTION_SECRET production
```
---

## 🎯 Netlify 배포
---

### netlify.toml 설정

```toml
[build]
  command = "npm run build"
  publish = "dist"

[build.environment]
  NODE_VERSION = "18"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200

[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "DENY"
    X-XSS-Protection = "1; mode=block"
```
---

### GitHub Actions 통합

```yaml
# .github/workflows/deploy-netlify.yml
name: Deploy to Netlify

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - run: npm ci
      - run: npm run build
      
      - name: Deploy to Netlify
        uses: nwtgck/actions-netlify@v2
        with:
          publish-dir: './dist'
          production-branch: main
          github-token: ${{ secrets.GITHUB_TOKEN }}
          deploy-message: "Deploy from GitHub Actions"
        env:
          NETLIFY_AUTH_TOKEN: ${{ secrets.NETLIFY_AUTH_TOKEN }}
          NETLIFY_SITE_ID: ${{ secrets.NETLIFY_SITE_ID }}
```
---

## 🐳 Docker 배포
---

### Dockerfile 작성

```dockerfile
# Multi-stage build
FROM node:18-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

# Production image
FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./

EXPOSE 3000

USER node

CMD ["node", "dist/server.js"]
```
---

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DATABASE_URL=${DATABASE_URL}
    depends_on:
      - db
      - redis
    restart: unless-stopped

  db:
    image: postgres:14-alpine
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    restart: unless-stopped

volumes:
  postgres-data:
```
---

### GitHub Actions로 Docker 배포

```yaml
# .github/workflows/deploy-docker.yml
name: Deploy Docker

on:
  push:
    branches: [main]
    tags: ['v*']

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    
    permissions:
      contents: read
      packages: write
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Log in to Container Registry
        uses: docker/login-action@v2
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      
      - name: Build and push
        uses: docker/build-push-action@v4
        with:
          context: .
          push: true
          tags: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
      
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            docker pull ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
            docker-compose up -d
```
---

## ☁️ AWS 배포
---

### AWS S3 + CloudFront (정적 사이트)

```yaml
# .github/workflows/deploy-aws-s3.yml
name: Deploy to AWS S3

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - run: npm ci
      - run: npm run build
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Deploy to S3
        run: |
          aws s3 sync dist/ s3://${{ secrets.S3_BUCKET }} --delete
      
      - name: Invalidate CloudFront
        run: |
          aws cloudfront create-invalidation \
            --distribution-id ${{ secrets.CLOUDFRONT_DISTRIBUTION_ID }} \
            --paths "/*"
```
---

### AWS Lambda (Serverless)

```yaml
# .github/workflows/deploy-lambda.yml
name: Deploy to AWS Lambda

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - run: npm ci --production
      
      - name: Package
        run: zip -r function.zip .
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Deploy to Lambda
        run: |
          aws lambda update-function-code \
            --function-name my-function \
            --zip-file fileb://function.zip
```
---

### AWS ECS (Container)

```yaml
# .github/workflows/deploy-ecs.yml
name: Deploy to AWS ECS

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Login to Amazon ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v1
      
      - name: Build, tag, and push image to Amazon ECR
        env:
          ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          ECR_REPOSITORY: my-app
          IMAGE_TAG: ${{ github.sha }}
        run: |
          docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG .
          docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
      
      - name: Deploy to ECS
        uses: aws-actions/amazon-ecs-deploy-task-definition@v1
        with:
          task-definition: task-definition.json
          service: my-service
          cluster: my-cluster
          wait-for-service-stability: true
```
---

## 🌥️ Google Cloud Platform 배포
---

### Cloud Run 배포

```yaml
# .github/workflows/deploy-cloud-run.yml
name: Deploy to Cloud Run

on:
  push:
    branches: [main]

env:
  PROJECT_ID: ${{ secrets.GCP_PROJECT_ID }}
  SERVICE_NAME: my-app
  REGION: us-central1

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Cloud SDK
        uses: google-github-actions/setup-gcloud@v1
        with:
          service_account_key: ${{ secrets.GCP_SA_KEY }}
          project_id: ${{ env.PROJECT_ID }}
      
      - name: Configure Docker
        run: gcloud auth configure-docker
      
      - name: Build
        run: |
          docker build -t gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA .
      
      - name: Push
        run: |
          docker push gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA
      
      - name: Deploy
        run: |
          gcloud run deploy $SERVICE_NAME \
            --image gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA \
            --region $REGION \
            --platform managed \
            --allow-unauthenticated
```
---

## 🎭 환경별 배포 전략
---

### Multi-Environment Setup

```yaml
# .github/workflows/deploy-multi-env.yml
name: Multi-Environment Deploy

on:
  push:
    branches:
      - develop
      - staging
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        include:
          - branch: develop
            environment: development
            url: https://dev.example.com
          - branch: staging
            environment: staging
            url: https://staging.example.com
          - branch: main
            environment: production
            url: https://example.com
    
    steps:
      - uses: actions/checkout@v3
        if: github.ref == format('refs/heads/{0}', matrix.branch)
      
      - name: Deploy to ${{ matrix.environment }}
        if: github.ref == format('refs/heads/{0}', matrix.branch)
        run: |
          echo "Deploying to ${{ matrix.environment }}"
          echo "URL: ${{ matrix.url }}"
        env:
          API_KEY: ${{ secrets[format('{0}_API_KEY', matrix.environment)] }}
```
---

### Blue-Green Deployment

```yaml
# Blue-Green 배포
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Green
        run: |
          # 새 버전을 Green 환경에 배포
          deploy_to_green.sh
      
      - name: Health Check
        run: |
          # Green 환경 헬스 체크
          curl -f https://green.example.com/health
      
      - name: Switch Traffic
        run: |
          # Blue → Green 트래픽 전환
          switch_traffic.sh
      
      - name: Rollback if needed
        if: failure()
        run: |
          # 실패 시 롤백
          switch_traffic.sh blue
```
---

### Canary Deployment

```yaml
# Canary 배포
jobs:
  deploy-canary:
    runs-on: ubuntu-latest
    steps:
      - name: Deploy Canary (10%)
        run: deploy_canary.sh 10
      
      - name: Monitor
        run: sleep 300  # 5분 모니터링
      
      - name: Increase to 50%
        run: deploy_canary.sh 50
      
      - name: Monitor
        run: sleep 600  # 10분 모니터링
      
      - name: Full rollout
        run: deploy_canary.sh 100
```
---

## 🔄 무중단 배포 (Zero-Downtime)
---

### Rolling Update

```yaml
# Kubernetes Rolling Update
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-app
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    spec:
      containers:
      - name: app
        image: my-app:latest
        readinessProbe:
          httpGet:
            path: /health
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
```
---

### Health Check & Rollback

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Deploy
        id: deploy
        run: |
          VERSION=$(date +%s)
          deploy.sh $VERSION
          echo "version=$VERSION" >> $GITHUB_OUTPUT
      
      - name: Health Check
        run: |
          for i in {1..30}; do
            if curl -f https://example.com/health; then
              echo "Health check passed"
              exit 0
            fi
            sleep 10
          done
          echo "Health check failed"
          exit 1
      
      - name: Rollback on failure
        if: failure()
        run: |
          rollback.sh ${{ steps.deploy.outputs.version }}
```
---

## 📚 실습 과제
---

### 과제 1: GitHub Pages 배포
1. React/Vue 프로젝트 생성
2. GitHub Actions로 자동 배포
3. Custom domain 설정 (선택)
---

### 과제 2: Vercel/Netlify 배포
1. Next.js/Nuxt 프로젝트 생성
2. 환경 변수 설정
3. PR 프리뷰 배포 설정
4. 프로덕션 배포
---

### 과제 3: Docker 컨테이너 배포
1. Dockerfile 작성
2. Docker Compose 설정
3. CI/CD 파이프라인 구축
4. 자동 배포 및 롤백
---

### 과제 4: 클라우드 배포
1. AWS/GCP 계정 생성
2. Serverless 또는 Container 서비스 선택
3. 자동 배포 파이프라인 구축
4. 모니터링 설정
---

## 🔗 참고 자료
---

### 필수 읽기
- [GitHub Pages Docs](https://docs.github.com/pages)
- [Vercel Docs](https://vercel.com/docs)
- [Netlify Docs](https://docs.netlify.com/)
- [Docker Docs](https://docs.docker.com/)
---

### 클라우드 플랫폼
- [AWS Documentation](https://docs.aws.amazon.com/)
- [Google Cloud Docs](https://cloud.google.com/docs)
- [Azure Docs](https://docs.microsoft.com/azure)
---

### 배포 전략
- [Blue-Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)
- [Canary Releases](https://martinfowler.com/bliki/CanaryRelease.html)
---

## 💡 핵심 요약
---

### 기억해야 할 것
1. **플랫폼별 특성 이해하기**
2. **환경별 배포 전략 수립**
3. **무중단 배포 구현**
4. **롤백 계획 필수**
5. **헬스 체크 자동화**
---

### Best Practices
- ✅ 환경별 분리 (dev, staging, prod)
- ✅ 자동화된 헬스 체크
- ✅ 롤백 메커니즘
- ✅ 배포 모니터링
- ✅ 점진적 배포 (Canary)
- ✅ Infrastructure as Code
---

### 다음 단계
- 배포 플랫폼 선택 및 구축
- CI/CD 파이프라인 완성
- 모니터링 및 알림 설정
- 재해 복구 계획 수립


**"Deploy early, deploy often."**

**자주 배포하고, 빠르게 피드백 받으세요! 🚀**

