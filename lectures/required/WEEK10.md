# WEEK10 · CanaryRelease 클래스의 stages 배열

`CanaryRelease`의 `stages` 배열을 확인하세요. 다른 배포 예시나 실습 과제의 수치와 구분하세요.

[강의자료 목록](../README.md) · [WEEK10 전체 강의](../WEEK10.md) · [시험 준비 안내](../../README.md)

---

### Canary Release

```javascript
// Canary 배포: 점진적으로 사용자 증가
class CanaryRelease {
  constructor() {
    this.stages = [
      { percentage: 1, duration: '1h' },
      { percentage: 5, duration: '2h' },
      { percentage: 25, duration: '4h' },
      { percentage: 50, duration: '8h' },
      { percentage: 100, duration: 'forever' },
    ];
    this.currentStage = 0;
  }

  isEnabled(userId) {
    const stage = this.stages[this.currentStage];
    const hash = this.hashUserId(userId);
    return hash < stage.percentage;
  }

  promoteToNextStage() {
    if (this.currentStage < this.stages.length - 1) {
      this.currentStage++;
      console.log(`Promoted to stage ${this.currentStage}: ${this.stages[this.currentStage].percentage}%`);
    }
  }

  rollback() {
    this.currentStage = 0;
    console.log('Rolled back to 0%');
  }
}
```
