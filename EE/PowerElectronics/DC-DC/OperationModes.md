컨버터의 동작 모드
=

---

동일한 컨버터라도 부하와 저장 소자의 값에 따라 도통 구간이 달라질 수 있습니다. 여기서는 기본적인 전류 단방향 PWM 회로를 중심으로 CCM·DCM과 경계 전도를 구분합니다.

## 문서 구성

| 항목 | 범위 |
|---|---|
| 전류 파형과 해석 조건 | 관찰할 인덕터와 스위치의 전류 방향 |
| 연속 전도 모드(CCM) | 인덕터 전류가 연속적으로 도통하는 동작 |
| 불연속 전도 모드(DCM) | 전류가 0으로 유지되는 구간과 추가 회로 상태 |
| 경계 전도 | CCM과 DCM의 경계 조건 |
| 동작 모드에 따른 차이 | 변환비의 부하 의존성과 해석 가정 |
| 회로별 적용 범위 | 동기 정류 회로와 절연형 회로에서 확인할 전류 |

## 관련 문서

- [정상상태 해석](./SteadyStateAnalysis.md)
- [벅 컨버터](./BuckConverter.md)
- [부스트 컨버터](./BoostConverter.md)
- [플라이백 컨버터](./FlybackConverter.md)
- [DC–DC 변환 목차](../PowerElectronics.md#dc-dc-변환)

## 참고 자료

- Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. §5.1–5.2.
