# 10. Feature Flags and the Feature Lifecycle
---

## 기능 플래그와 기능 생명주기 관리
---

## 📊 학습 목표

이 세션을 마치면 다음을 할 수 있습니다:
- Feature Flags의 개념과 활용법 이해
- 기능 배포와 릴리스 분리
- A/B 테스팅 및 실험 실행
- Progressive Delivery 구현
- 기능 생명주기 관리
---

## 🚩 Feature Flags란?
---

### 정의

```
Feature Flags (Feature Toggles):
코드 변경 없이 기능을 켜고 끌 수 있는 메커니즘

예:
if (featureFlags.newUI) {
  showNewUI();
} else {
  showOldUI();
}
```
---

### 전통적 방식 vs Feature Flags

```
전통적 방식:
배포 = 릴리스
코드 배포 → 사용자에게 즉시 노출
롤백 = 재배포

Feature Flags:
배포 ≠ 릴리스
코드 배포 → Flag로 제어 → 점진적 노출
롤백 = Flag 끄기 (즉시!)
```
---

### 이점

```
✅ 배포와 릴리스 분리
✅ 즉시 롤백 가능
✅ 점진적 배포 (Canary)
✅ A/B 테스팅
✅ 테스트 in Production
✅ Trunk-Based Development 지원
✅ 비즈니스 의사결정 분리
```
---

## 🎯 Feature Flags 종류
---

### 1. Release Flags (릴리스 플래그)

```javascript
// 개발 중인 기능 숨기기
if (featureFlags.paymentV2) {
  return <NewPaymentFlow />;
} else {
  return <OldPaymentFlow />;
}

// 릴리스 후 제거
```

**사용 사례:**
- 완성되지 않은 기능 숨기기
- 안전한 배포
- 점진적 롤아웃

**생명주기:** 단기 (며칠 ~ 몇 주)
---

### 2. Experiment Flags (실험 플래그)

```javascript
// A/B 테스팅
const variant = experimentFlags.checkoutFlow;

if (variant === 'A') {
  return <CheckoutFlowA />;
} else if (variant === 'B') {
  return <CheckoutFlowB />;
}

// 승자 결정 후 제거
```

**사용 사례:**
- A/B 테스팅
- 다변량 테스팅
- 사용자 행동 실험

**생명주기:** 중기 (몇 주 ~ 몇 달)
---

### 3. Ops Flags (운영 플래그)

```javascript
// 시스템 부하 제어
if (opsFlags.enableCache) {
  return getCachedData();
} else {
  return fetchFromDB();
}

// 계속 유지
```

**사용 사례:**
- 성능 최적화
- 서킷 브레이커
- 부하 관리
- 긴급 킬 스위치

**생명주기:** 장기 (영구)
---

### 4. Permission Flags (권한 플래그)

```javascript
// 사용자 권한 기반
if (permissionFlags.adminPanel(user)) {
  return <AdminPanel />;
}

// 계속 유지
```

**사용 사례:**
- 사용자 역할 기반
- Premium 기능
- Beta 프로그램

**생명주기:** 장기 (영구)
---

## 💻 Feature Flags 구현
---

### 1. 간단한 구현 (환경 변수)

```javascript
// config.js
const featureFlags = {
  newUI: process.env.FEATURE_NEW_UI === 'true',
  betaFeatures: process.env.FEATURE_BETA === 'true',
};

export default featureFlags;
```

```javascript
// Component.jsx
import featureFlags from './config';

function MyComponent() {
  if (featureFlags.newUI) {
    return <NewUI />;
  }
  return <OldUI />;
}
```
---

### 2. 코드 기반 관리

```javascript
// featureFlags.js
class FeatureFlags {
  constructor() {
    this.flags = {
      newCheckout: {
        enabled: false,
        rollout: 0, // 0-100%
      },
      darkMode: {
        enabled: true,
        rollout: 100,
      },
    };
  }

  isEnabled(flagName, userId = null) {
    const flag = this.flags[flagName];
    if (!flag || !flag.enabled) return false;

    // 롤아웃 비율 체크
    if (userId) {
      const hash = this.hashUserId(userId);
      return hash < flag.rollout;
    }

    return flag.rollout === 100;
  }

  hashUserId(userId) {
    // 사용자 ID를 0-100 사이 값으로 해싱
    let hash = 0;
    for (let i = 0; i < userId.length; i++) {
      hash = ((hash << 5) - hash) + userId.charCodeAt(i);
      hash = hash & hash;
    }
    return Math.abs(hash % 100);
  }
}

export default new FeatureFlags();
```
---

### 3. LaunchDarkly (SaaS)

```javascript
// LaunchDarkly SDK
import * as LDClient from 'launchdarkly-js-client-sdk';

const ldClient = LDClient.initialize(
  'YOUR_CLIENT_ID',
  {
    key: userId,
    email: userEmail,
  }
);

ldClient.on('ready', () => {
  const showNewFeature = ldClient.variation('new-feature', false);
  
  if (showNewFeature) {
    renderNewFeature();
  }
});

// Flag 변경 실시간 감지
ldClient.on('change:new-feature', (value) => {
  if (value) {
    renderNewFeature();
  } else {
    renderOldFeature();
  }
});
```
---

### 4. 오픈소스 솔루션 (Unleash)

```javascript
// Unleash Client
import { UnleashClient } from 'unleash-proxy-client';

const unleash = new UnleashClient({
  url: 'https://unleash.example.com/api/frontend',
  clientKey: 'YOUR_CLIENT_KEY',
  appName: 'my-app',
});

unleash.start();

// Flag 체크
const isEnabled = unleash.isEnabled('new-feature');

// Context 기반
const isEnabled = unleash.isEnabled('premium-feature', {
  userId: '123',
  properties: {
    tier: 'premium',
  },
});
```
---

## 🎨 React/Vue에서 사용하기
---

### React Hook

```javascript
// useFeatureFlag.js
import { useState, useEffect } from 'react';
import featureFlags from './featureFlags';

export function useFeatureFlag(flagName) {
  const [enabled, setEnabled] = useState(false);

  useEffect(() => {
    const isEnabled = featureFlags.isEnabled(flagName);
    setEnabled(isEnabled);

    // Real-time updates (optional)
    const unsubscribe = featureFlags.subscribe(flagName, setEnabled);
    return unsubscribe;
  }, [flagName]);

  return enabled;
}
```

```javascript
// Component.jsx
import { useFeatureFlag } from './useFeatureFlag';

function MyComponent() {
  const newUIEnabled = useFeatureFlag('newUI');

  if (newUIEnabled) {
    return <NewUI />;
  }
  return <OldUI />;
}
```
---

### React Context

```javascript
// FeatureFlagsContext.jsx
import React, { createContext, useContext, useState } from 'react';

const FeatureFlagsContext = createContext();

export function FeatureFlagsProvider({ children }) {
  const [flags] = useState({
    newUI: true,
    betaFeatures: false,
  });

  return (
    <FeatureFlagsContext.Provider value={flags}>
      {children}
    </FeatureFlagsContext.Provider>
  );
}

export function useFeatureFlags() {
  return useContext(FeatureFlagsContext);
}
```

```javascript
// App.jsx
import { FeatureFlagsProvider } from './FeatureFlagsContext';

function App() {
  return (
    <FeatureFlagsProvider>
      <MyApp />
    </FeatureFlagsProvider>
  );
}
```

```javascript
// Component.jsx
import { useFeatureFlags } from './FeatureFlagsContext';

function MyComponent() {
  const flags = useFeatureFlags();

  return (
    <div>
      {flags.newUI && <NewFeature />}
    </div>
  );
}
```
---

## 🧪 A/B 테스팅
---

### A/B 테스트 구현

```javascript
// abTest.js
class ABTest {
  constructor() {
    this.experiments = {
      checkoutFlow: {
        variants: ['A', 'B'],
        weights: [50, 50], // 50-50 분할
      },
    };
  }

  getVariant(experimentName, userId) {
    const experiment = this.experiments[experimentName];
    if (!experiment) return 'A';

    // 사용자별 일관된 variant 할당
    const hash = this.hashUserId(userId);
    let cumulative = 0;

    for (let i = 0; i < experiment.variants.length; i++) {
      cumulative += experiment.weights[i];
      if (hash < cumulative) {
        return experiment.variants[i];
      }
    }

    return experiment.variants[0];
  }

  hashUserId(userId) {
    let hash = 0;
    for (let i = 0; i < userId.length; i++) {
      hash = ((hash << 5) - hash) + userId.charCodeAt(i);
    }
    return Math.abs(hash % 100);
  }
}

export default new ABTest();
```
---

### 사용 예시

```javascript
import abTest from './abTest';

function CheckoutPage({ userId }) {
  const variant = abTest.getVariant('checkoutFlow', userId);

  // 분석 이벤트 기록
  useEffect(() => {
    analytics.track('experiment_viewed', {
      experiment: 'checkoutFlow',
      variant: variant,
      userId: userId,
    });
  }, [variant, userId]);

  if (variant === 'A') {
    return <CheckoutFlowA />;
  } else if (variant === 'B') {
    return <CheckoutFlowB />;
  }
}
```
---

### 결과 분석

```javascript
// 전환율 추적
function trackConversion(experimentName, variant, userId) {
  analytics.track('conversion', {
    experiment: experimentName,
    variant: variant,
    userId: userId,
    timestamp: Date.now(),
  });
}

// 통계적 유의성 검증 (간단한 예시)
function analyzeExperiment(experimentData) {
  const variantA = experimentData.filter(d => d.variant === 'A');
  const variantB = experimentData.filter(d => d.variant === 'B');

  const conversionA = variantA.filter(d => d.converted).length / variantA.length;
  const conversionB = variantB.filter(d => d.converted).length / variantB.length;

  const improvement = ((conversionB - conversionA) / conversionA) * 100;

  return {
    variantA: {
      users: variantA.length,
      conversions: variantA.filter(d => d.converted).length,
      rate: conversionA,
    },
    variantB: {
      users: variantB.length,
      conversions: variantB.filter(d => d.converted).length,
      rate: conversionB,
    },
    improvement: improvement,
    winner: conversionB > conversionA ? 'B' : 'A',
  };
}
```
---

## 🚀 Progressive Delivery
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
---

### Ring Deployment

```javascript
// Ring 기반 배포
const deploymentRings = {
  canary: {
    percentage: 1,
    users: ['internal-team@company.com'],
  },
  earlyAdopters: {
    percentage: 10,
    users: ['beta-users'],
  },
  general: {
    percentage: 100,
    users: ['all'],
  },
};

function getUserRing(user) {
  if (deploymentRings.canary.users.includes(user.email)) {
    return 'canary';
  }
  if (user.betaProgram) {
    return 'earlyAdopters';
  }
  return 'general';
}

function isFeatureEnabled(featureName, user) {
  const ring = getUserRing(user);
  const feature = features[featureName];
  
  return feature.rings.includes(ring);
}
```
---

## 🔧 Feature Flags Best Practices
---

### 1. 명명 규칙

```javascript
// ✅ 좋은 예
const flags = {
  'checkout-flow-v2': true,
  'enable-dark-mode': false,
  'experiment-pricing-page': 'variant-b',
};

// ❌ 나쁜 예
const flags = {
  'flag1': true,
  'newFeature': false,
  'test': 'a',
};
```
---

### 2. 플래그 정리

```javascript
// 오래된 플래그 추적
const deprecatedFlags = {
  'old-ui': {
    deprecated: '2024-01-01',
    removeBy: '2024-03-01',
    replacement: 'new-ui-v2',
  },
};

// 자동 경고
function checkDeprecatedFlags() {
  for (const [flag, info] of Object.entries(deprecatedFlags)) {
    const removeDate = new Date(info.removeBy);
    const daysLeft = Math.ceil((removeDate - new Date()) / (1000 * 60 * 60 * 24));
    
    if (daysLeft < 30) {
      console.warn(`Flag '${flag}' will be removed in ${daysLeft} days`);
    }
  }
}
```
---

### 3. 모니터링

```javascript
// 플래그 사용 추적
function trackFlagUsage(flagName, value, userId) {
  analytics.track('feature_flag_evaluated', {
    flag: flagName,
    value: value,
    userId: userId,
    timestamp: Date.now(),
  });
}

// 플래그 변경 감지
function onFlagChange(flagName, oldValue, newValue) {
  console.log(`Flag '${flagName}' changed: ${oldValue} → ${newValue}`);
  
  // 알림
  notifyTeam({
    message: `Feature flag '${flagName}' was changed`,
    oldValue: oldValue,
    newValue: newValue,
  });
}
```
---

### 4. 테스팅

```javascript
// 플래그별 테스트
describe('Feature: New Checkout', () => {
  beforeEach(() => {
    featureFlags.enable('newCheckout');
  });

  it('should show new checkout flow', () => {
    render(<CheckoutPage />);
    expect(screen.getByText('New Checkout')).toBeInTheDocument();
  });
});

describe('Feature: Old Checkout', () => {
  beforeEach(() => {
    featureFlags.disable('newCheckout');
  });

  it('should show old checkout flow', () => {
    render(<CheckoutPage />);
    expect(screen.getByText('Old Checkout')).toBeInTheDocument();
  });
});
```
---

## 📊 Feature Flags 관리 플랫폼
---

### LaunchDarkly (상용)

```
✅ 장점:
- 강력한 UI
- 실시간 플래그 업데이트
- 세밀한 타겟팅
- A/B 테스트 내장
- 다양한 SDK

❌ 단점:
- 비용 (엔터프라이즈)
- Vendor lock-in
```
---

### Unleash (오픈소스)

```
✅ 장점:
- 무료 (셀프 호스팅)
- 오픈소스
- 커스터마이징 가능
- 다양한 SDK

❌ 단점:
- 직접 관리 필요
- UI가 LaunchDarkly보다 단순
```
---

### GrowthBook (오픈소스)

```
✅ 장점:
- 무료
- A/B 테스트 특화
- 통계 분석 내장
- 데이터 웨어하우스 통합

❌ 단점:
- 상대적으로 신생
```
---

## 📚 실습 과제
---

### 과제 1: Feature Flags 구현
1. React/Vue 프로젝트에 Feature Flags 시스템 구축
2. 최소 3개 플래그 구현
3. 환경 변수로 제어
4. 컴포넌트에서 사용
---

### 과제 2: A/B 테스팅
1. A/B 테스트 구현 (2개 variant)
2. 사용자별 일관된 할당
3. 분석 이벤트 기록
4. 결과 분석 스크립트 작성
---

### 과제 3: Progressive Rollout
1. Canary 배포 시스템 구현
2. 1% → 10% → 50% → 100% 자동 증가
3. 헬스 체크 및 자동 롤백
4. 모니터링 대시보드
---

### 과제 4: Feature Flags 플랫폼
1. Unleash 또는 GrowthBook 설치
2. 플래그 생성 및 관리
3. 프로젝트 통합
4. 실시간 플래그 변경 테스트
---

## 🔗 참고 자료
---

### 필수 읽기
- [Martin Fowler - Feature Toggles](https://martinfowler.com/articles/feature-toggles.html)
- [Feature Flags Best Practices](https://launchdarkly.com/blog/feature-flag-best-practices/)
---

### 플랫폼
- [LaunchDarkly](https://launchdarkly.com/)
- [Unleash](https://www.getunleash.io/)
- [GrowthBook](https://www.growthbook.io/)
- [Split.io](https://www.split.io/)
---

### 도서
- "Feature Flag Best Practices" - LaunchDarkly
- "Accelerate" - Nicole Forsgren (Progressive Delivery)
---

## 💡 핵심 요약
---

### 기억해야 할 것
1. **배포 ≠ 릴리스** - 분리하라!
2. **즉시 롤백** - Feature Flag로 안전하게
3. **점진적 배포** - Canary, Ring
4. **A/B 테스팅** - 데이터 기반 의사결정
5. **플래그 정리** - 기술 부채 방지
---

### Best Practices
- ✅ 플래그 명명 규칙
- ✅ 플래그 생명주기 관리
- ✅ 오래된 플래그 제거
- ✅ 모니터링 및 분석
- ✅ 테스트 커버리지
- ✅ 문서화
---

### 다음 단계
- Feature Flags 시스템 구축
- Progressive Delivery 도입
- A/B 테스트 실험
- 데이터 기반 의사결정 문화


**"Deploy anytime, release when ready."**

**언제든 배포하고, 준비되면 릴리스하세요! 🚀**

