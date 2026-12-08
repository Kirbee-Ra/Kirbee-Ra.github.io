하프브리지 컨버터
=

---

하프브리지 컨버터는 두 스위치로 구성한 브리지와 변압기를 이용하는 절연형 회로입니다. 먼저 교재의 분할 커패시터를 갖는 기본 PWM 회로를 기준으로 전력 전달과 자속 평형을 살펴봅니다.

## 문서 구성

| 항목 | 범위 |
|---|---|
| 기본 회로와 기준 | 주 스위치, 분할 커패시터, 권선 극성 |
| 구간별 동작 | 1차 여자와 2차 정류·환류 |
| 정상상태 해석 | 권선 전압, 출력 필터, 직류 변환 |
| 자속 평형과 스위칭 | 커패시터 전압과 동시 도통 방지 |
| 관련 하프브리지 구조 | 기본 PWM 회로와 비대칭·공진형 구조의 구분 |

## 관련 문서

- [절연형 컨버터의 공통 원리](./IsolatedConverterBasics.md)
- [푸시풀 컨버터](./PushPullConverter.md)
- [풀브리지 컨버터](./FullBridgeConverter.md)
- [LLC 공진형 컨버터](./LLCConverter.md)
- [DC–DC 변환 목차](../PowerElectronics.md#dc-dc-변환)

## 참고 자료

- Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. §6.3.1(기본 PWM 하프브리지).
