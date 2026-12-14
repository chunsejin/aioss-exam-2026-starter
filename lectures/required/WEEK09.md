# WEEK09 · Health Check & Rollback

상태 점검의 반복 횟수와 대기 시간의 단위를 확인하세요. 아래 코드는 배포 예시입니다. 시험에서는 복구 훈련 설정에 적용합니다.

[강의자료 목록](../README.md) · [WEEK09 전체 강의](../WEEK09.md) · [시험 준비 안내](../../README.md)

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
