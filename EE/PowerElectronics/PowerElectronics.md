전력전자
=

---

**전력전자(Power Electronics)**는 전자 소자를 이용하여 전력을 변환하고 그 흐름을 제어하는 분야입니다. 이 문서는 전력변환의 필요성과 대표적인 응용을 소개하고, 소자·회로·모델링·제어·설계에 관한 문서를 연결합니다.

## 목차

- [전력변환의 필요성과 응용](#applications-intro)
- [소자와 구성요소](#소자)
- [전력변환 회로](#conversion-circuits)
- [컨버터 모델링과 해석](#lti-시스템-구축)
- [제어와 성능 평가](#컨버터-제어)
- [설계와 구현](#design)
- [응용 시스템과 확장 주제](#systems)
- [참고 자료](#references)

---

## 전력변환의 필요성과 응용 {#applications-intro}

전원을 공급하는 장치와 전력을 사용하는 기기는 서로 다른 전기적 조건을 가집니다. **전력변환**은 이러한 요구에 맞춰 전압·전류의 형태와 크기, 주파수 등을 바꾸고 전력의 흐름을 조절하는 과정입니다. 충전기는 교류를 직류로 변환하고, 전동기 구동 장치는 운전 상태에 맞는 전압과 전류를 공급하며, 계통 연계 변환기는 발전원이나 저장장치의 전력을 전력계통에 전달합니다.[^e][^m]

전력전자는 가전·조명과 휴대기기부터 전기차·전기철도, 재생에너지·에너지저장장치, 데이터센터와 송배전 설비까지 폭넓게 사용됩니다. 응용에 따라 요구되는 출력과 제어 목표가 달라지므로, 효율·발열·크기·전력품질·신뢰성 등을 고려하여 전력변환 회로와 제어 방식을 구성합니다.

응용별 전력변환장치의 역할과 주요 설계 요구는 [전력전자의 응용](./Applications.md)에서 살펴봅니다.

---

## 소자와 구성요소 {#소자}

전력변환 회로는 전력의 흐름을 바꾸는 반도체 소자와 에너지를 저장하거나 전달하는 수동·자기 소자로 구성됩니다. 각 소자의 기본 특성을 이해한 뒤 실제 회로에서의 역할을 살펴봅니다.

### 전력 반도체의 기초

- [전력 반도체](./PowerSemiconductors.md)

### 전력 반도체 소자

- [전력 다이오드](./PowerDiode.md)
- [BJT]
- [전력 MOSFET](./PowerMOSFET.md)
- [IGBT]

### 수동 소자와 자기 소자

- [축전기]
- [인덕터](../CircuitTheory/Inductor.md)
- [변압기]

---

## 전력변환 회로 {#conversion-circuits}

전력변환 회로는 입력과 출력이 직류인지 교류인지에 따라 DC–DC, AC–DC, DC–AC, AC–AC로 구분할 수 있습니다. 하나의 전력변환 시스템에는 여러 종류의 변환 회로가 연결될 수 있습니다.[^e][^m]

### DC–DC 변환 {#dc-dc-변환}

직류 전원을 다른 크기의 직류 전원으로 변환합니다. 전압 레귤레이션과 선형·스위칭 방식의 차이, 공통 동작 원리를 살펴본 뒤 개별 컨버터 회로를 다룹니다.

#### 기본 개념과 공통 동작 원리

- [전압 레귤레이션](./DC-DC/VoltageRegulation.md)
- [선형 레귤레이터](./DC-DC/LinearRegulator.md)
- [스위칭 레귤레이터](./DC-DC/SwitchingRegulator.md)
- [PWM과 듀티비](./DC-DC/PWM.md)
- [정상상태 해석](./DC-DC/SteadyStateAnalysis.md)
- [컨버터의 동작 모드](./DC-DC/OperationModes.md)
- [SMPS](./DC-DC/SMPS.md)

#### 비절연형 컨버터

입력단과 출력단 사이에 전기적 절연을 제공하지 않는 컨버터입니다.

- [벅 컨버터](./DC-DC/BuckConverter.md)
- [부스트 컨버터](./DC-DC/BoostConverter.md)
- [반전형 벅–부스트 컨버터](./DC-DC/BuckBoostConverter.md)
- [Ćuk 컨버터](./DC-DC/CukConverter.md)
- [SEPIC](./DC-DC/SEPIC.md)

#### 절연형 컨버터

입력단과 출력단 사이에 전기적 절연을 제공하는 컨버터입니다. 공통 원리를 먼저 살펴본 뒤 개별 회로의 전력 전달과 자기 소자의 동작을 구분합니다.

- [절연형 컨버터의 공통 원리](./DC-DC/IsolatedConverterBasics.md)
- [플라이백 컨버터](./DC-DC/FlybackConverter.md)
- [포워드 컨버터](./DC-DC/ForwardConverter.md)
- [푸시풀 컨버터](./DC-DC/PushPullConverter.md)
- [하프브리지 컨버터](./DC-DC/HalfBridgeConverter.md)
- [풀브리지 컨버터](./DC-DC/FullBridgeConverter.md)
- [DAB 컨버터](./DC-DC/DABConverter.md)

#### 공진형 컨버터 {#공진형-컨버터}

공진형은 공진 현상을 이용한다는 동작 원리에 따른 분류이며, 위의 절연 여부에 따른 분류와는 기준이 다릅니다. SRC와 PRC는 기본 원리 문서에서 함께 다룹니다.

- [공진형 컨버터의 기본 원리](./DC-DC/ResonantConverter.md)
- [LLC 공진형 컨버터](./DC-DC/LLCConverter.md)

### AC–DC 변환 {#ac-dc-변환}

교류를 직류로 변환합니다. 정류 회로와 함께 입력 전류의 파형 및 역률을 개선하는 회로를 다룹니다.

- [정류 회로]
- [역률 개선 회로]

### DC–AC 변환 {#dc-ac-변환}

직류를 교류로 변환합니다. 전동기 구동과 전력계통 연계 등에서 필요한 교류 전압과 전류를 만드는 인버터를 다룹니다.

- [인버터]

### AC–AC 변환 {#ac-ac-변환}

교류 전원의 전압 크기나 주파수 등을 바꾸는 변환을 다룹니다.

- [사이클로 컨버터]

---

## 컨버터 모델링과 해석 {#lti-시스템-구축}

컨버터의 동작을 회로와 수학적 모델로 표현하고, 입력·부하·제어 입력의 변화에 대한 응답을 해석합니다. 모델마다 표현할 수 있는 현상과 적용 범위가 다르므로 해석 목적에 맞는 모델을 선택해야 합니다.

- [컨버터 모델링](./ConverterModeling.md)
- [컨버터의 평균화 모델](./AveragedModel.md)
- [컨버터의 소신호 모델](./ConverterSmallSignalModel.md)
- [파워 스테이지의 전달 함수](./ConverterTransferFunction.md)
- [추가 요소 정리](./EET.md)

---

## 제어와 성능 평가 {#컨버터-제어}

전원과 부하가 변할 때도 필요한 출력을 유지하도록 제어기를 설계하고, 응답과 안정도를 평가합니다. 기존 문서에서는 DC–DC 컨버터를 중심으로 전압 모드 제어와 전류 모드 제어를 다룹니다.

- [컨버터의 성능](./ConverterDynamics.md)
- [컨버터의 전압 모드 제어](./ConverterVMC.md)
- [컨버터의 전류 모드 제어](./ConverterCMC.md)

---

## 설계와 구현 {#design}

실제 전력변환장치를 구현할 때는 소자 정격, 손실, 발열, 크기와 함께 기생 성분에 따른 영향을 고려해야 합니다. 회로의 동작 조건에 맞춰 부품과 스위칭 조건을 선정하는 방법을 다룹니다.

### 설계 고려 사항

- [전력 변환 장치 설계 고려 사항](./PracticalDesign.md)

### 스너버와 클램프 {#스너버-회로}

스위칭 과정에서 발생하는 과도 전압과 진동 등을 다루는 회로를 살펴봅니다.

- [RC 스너버]
- [RCD 클램프]
- [능동 클램프]
- [LC 스너버](./LCSnubber.md)

### 효율 개선과 스위칭 동작 {#컨버터의-효율-개선}

- [동기 정류](./SynchronousRectification.md)
- [소프트 스위칭](./SoftSwitching.md)

---

## 응용 시스템과 확장 주제 {#systems}

전력변환 회로가 전동기·발전기 등의 장치와 연결되어 수행하는 역할과 확장 응용을 다룹니다.

### 전동기

전기 에너지를 기계적 에너지로 변환하는 전동기의 기초와 구동 제어를 살펴봅니다.

- [전동기의 기초](./MotorBasic.md)
- [직류 전동기](./DCMotor.md)
- [직류 전동기의 제어](./DCMotorControl.md)
- [교류 전동기]

### 발전기

기계적 에너지를 전기 에너지로 변환하는 발전기의 기초와 전력변환장치의 연결을 다룹니다.

### 대화형 전력 변환

전력변환장치의 동작을 이용하여 정보를 전달하는 응용을 다룹니다.

- [대화형 전력 변환]

---

## 참고 자료 {#references}

[^e]: Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. §1.1 「Introduction to Power Processing」, §1.2 「Several Applications of Power Electronics」. 전력변환의 개념, 컴퓨터 전원, 전기차 및 분산 전원 구조를 참고했습니다.
[^m]: Ned Mohan, Tore M. Undeland, William P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3판. §1-1·1-3·1-4(전력전자 시스템과 변환 분류), §10-1·10-3(스위칭 전원장치), §12-1(전동기 구동), §16-2-1(냉난방), §16-2-3(유도가열 조리), §17-4-1·17-4-4(태양광·에너지저장장치의 계통 연계)를 참고했습니다.
