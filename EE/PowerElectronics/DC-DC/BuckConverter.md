벅 컨버터
=

---

벅 컨버터는 직류 입력보다 낮은 직류 출력 전압을 만드는 기본 비절연형 회로입니다. 스위칭 구간별 인덕터 전압과 전류 경로를 기준으로 동작을 살펴봅니다.

## 문서 구성

| 항목 | 범위 |
|---|---|
| 회로 구성과 해석 가정 | 소자, 기준 극성, 전류 방향 |
| CCM 동작 | 구간별 전류 경로와 파형 |
| 정상상태 해석 | 직류 변환비와 전압·전류 리플 |
| DCM과 경계 조건 | 추가 도통 구간과 부하 의존성 |
| 동기 정류 벅 | 스위치 구성과 역전류 허용 조건 |
| 모델링·제어·설계와의 연결 | 해석 목적에 맞는 후속 문서 |

## 관련 문서

- [스위칭 레귤레이터](./SwitchingRegulator.md)
- [PWM과 듀티비](./PWM.md)
- [정상상태 해석](./SteadyStateAnalysis.md)
- [컨버터의 동작 모드](./OperationModes.md)
- [DC–DC 변환 목차](../PowerElectronics.md#dc-dc-변환)

## 참고 자료

- Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. §2.1–2.2, §5.1–5.2.
