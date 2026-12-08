공진형 컨버터의 기본 원리
=

---

공진형 컨버터는 공진 네트워크의 전압·전류 변화를 이용하여 전력을 변환합니다. 공진 여부는 절연 여부와 다른 분류 기준이며, 직렬 공진형(SRC)과 병렬 공진형(PRC)은 이 문서 안에서 함께 다룹니다.

## 문서 구성

| 항목 | 범위 |
|---|---|
| 공진형 전력변환의 구성 | 스위칭 네트워크, 공진 네트워크, 정류·출력 필터 |
| 공진 파형과 제어 | 스위칭 주파수와 공진 네트워크의 응답 |
| 직렬 공진형(SRC) | 직렬 공진 네트워크와 부하의 연결 |
| 병렬 공진형(PRC) | 병렬 공진 네트워크와 출력 필터의 역할 |
| SRC와 PRC의 비교 | 회로 연결과 부하에 따른 동작 차이 |
| 근사 해석과 적용 범위 | 기본파 근사, 부하 조건, 소리플 근사와의 구분 |
| 소프트 스위칭과 연결 | ZVS·ZCS의 조건과 LLC로의 확장 |

## 관련 문서

- [스위칭 레귤레이터](./SwitchingRegulator.md)
- [정상상태 해석](./SteadyStateAnalysis.md)
- [절연형 컨버터의 공통 원리](./IsolatedConverterBasics.md)
- [LLC 공진형 컨버터](./LLCConverter.md)
- [DC–DC 변환 목차](../PowerElectronics.md#dc-dc-변환)

## 참고 자료

- Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. 22장 도입부, §22.1–22.3.
