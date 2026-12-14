# WEEK18 · A/B 테스팅의 improvement 계산식

결과 분석 부분의 `improvement` 식을 확인하세요. 시험의 출시 판단 조건과 표본 기준은 시험지 18쪽을 따르세요.

[강의자료 목록](../README.md) · [WEEK18 전체 강의](../WEEK18.md) · [시험 준비 안내](../../README.md)

---

### A/B 테스팅

```javascript
// A/B 테스트 설정
const experiment = {
  name: 'new-onboarding',
  hypothesis: '새 온보딩이 활성화율을 20% 증가시킬 것',

  variants: {
    A: 'control', // 기존
    B: 'treatment', // 새로운 온보딩
  },

  allocation: {
    A: 50,
    B: 50,
  },

  metrics: {
    primary: 'activation_rate',
    secondary: ['time_to_value', 'feature_usage'],
  },

  duration: '2 weeks',
  minimumSampleSize: 1000,
};

// 결과 분석
const results = {
  A: {
    users: 5000,
    activations: 2000,
    activationRate: 0.40, // 40%
  },
  B: {
    users: 5000,
    activations: 2800,
    activationRate: 0.56, // 56%
  },
};

// 통계적 유의성 검증
const improvement = ((results.B.activationRate - results.A.activationRate) / results.A.activationRate) * 100;
console.log(`개선: ${improvement}%`); // 40% 개선!

// 결정: Variant B 채택 ✅
```
