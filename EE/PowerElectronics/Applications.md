전력전자의 응용
=

---

전력변환장치는 전원과 부하가 요구하는 전기적 조건을 연결하고, 필요한 전력을 공급하거나 회수합니다. 이 문서는 생활 속 기기에서 전력계통 설비에 이르기까지 각 응용에서 전력변환장치가 수행하는 역할과 주요 설계 요구를 소개합니다.

[전력전자 개요로 돌아가기](./PowerElectronics.md#applications-intro)

## 목차

- [휴대전화·노트북 충전기](#chargers)
- [PC 전원장치](#pc-power-supply)
- [가전의 전동기 구동](#appliance-motor-drives)
- [인덕션·IH 밥솥](#induction-heating)
- [전기차의 충전과 구동](#electric-vehicles)
- [태양광 발전과 에너지저장장치](#solar-and-storage)
- [AI 데이터센터](#ai-data-centers)
- [LED 조명](#led-lighting)
- [보조배터리](#power-banks)
- [무정전전원장치](#ups)
- [전기철도](#electric-railways)
- [인버터 용접기](#inverter-welding)
- [의료용 X선 장비](#medical-x-ray)
- [풍력발전](#wind-power)
- [수소 수전해](#hydrogen-electrolysis)
- [HVDC 송전과 전력품질 제어](#hvdc-and-power-quality)
- [참고 자료](#references)

---

## 휴대전화·노트북 충전기 {#chargers}

휴대전화와 노트북은 배터리에 저장된 에너지로 동작하며, 배터리를 충전하려면 적절한 직류 전원이 필요합니다. 충전기는 콘센트에서 공급되는 교류를 기기에 필요한 직류로 변환합니다. 기기 내부의 전력변환 회로는 이 전력을 배터리 충전과 각 부품의 동작에 필요한 조건으로 조절합니다.

휴대용 충전기는 크기와 무게가 작아야 하며, 사용 중 발생하는 열도 관리해야 합니다. 따라서 필요한 출력을 공급하는 능력과 함께 변환 효율, 발열, 소형화가 중요한 설계 요소가 됩니다.[^e][^m]

## PC 전원장치 {#pc-power-supply}

PC의 전원장치는 콘센트의 교류 전원을 메인보드, 저장장치, 그래픽카드 등에 필요한 직류 전원으로 변환합니다. 각 부품이 요구하는 전압이 다르므로 하나의 PC 안에서도 여러 단계의 전력변환이 이루어집니다.

전원장치에서 공급한 직류는 메인보드와 그래픽카드의 DC–DC 컨버터를 거쳐 각 부품에 필요한 전압으로 조절됩니다. CPU와 같은 부품은 수행하는 작업에 따라 소비 전류가 달라지므로, 전력변환장치는 부하 전류가 변할 때도 출력 전압을 허용 범위 안에 유지해야 합니다. 이 과정에서 회로의 전력 공급 능력과 제어 성능이 함께 중요해집니다.[^e][^m]

## 가전의 전동기 구동 {#appliance-motor-drives}

에어컨과 냉장고의 압축기, 세탁기의 드럼, 각종 팬과 펌프는 전동기로 구동됩니다. 이러한 장치는 필요한 냉난방 능력이나 기계적 동작에 따라 전동기의 속도와 토크를 조절해야 합니다.

인버터형 가전에서는 전력변환장치가 전동기에 공급하는 전압·전류·주파수를 조절합니다. **인버터**는 직류를 교류로 변환하는 장치이며, 전동기에 필요한 교류를 만들어 운전 상태를 제어하는 데 사용됩니다.

예를 들어 에어컨에서는 냉방 부하에 맞춰 압축기 전동기의 속도를 조절할 수 있습니다. 이처럼 전력변환장치는 전동기의 전기적 조건을 조절하여 기계적 출력을 제어하고, 운전 조건에 맞는 에너지 사용을 가능하게 합니다.[^e][^m]

## 인덕션·IH 밥솥 {#induction-heating}

인덕션과 IH 밥솥은 전자기 유도를 이용하여 금속 용기를 가열합니다. 전력변환장치는 콘센트의 교류 전원을 고주파 교류로 변환하고, 이를 가열 코일에 공급합니다.

코일에 흐르는 고주파 전류는 시간에 따라 변하는 자기장을 만듭니다. 이 자기장에 의해 금속 용기에 전류가 유도되고, 용기에서 열이 발생합니다. 전력변환장치는 코일에 공급하는 전력을 조절하여 가열 출력을 제어합니다.

따라서 이 응용에서는 고주파 전력을 효율적으로 만드는 회로와 제어가 중요합니다. 전력변환 회로의 손실과 발열도 함께 고려해야 합니다.[^m]

## 전기차의 충전과 구동 {#electric-vehicles}

전기차에는 충전과 주행, 차량 내부의 전원 공급을 위한 여러 전력변환장치가 사용됩니다.

충전할 때는 외부 전원을 배터리 충전에 필요한 직류로 변환해야 합니다. 교류 충전에서는 차량에 탑재된 충전기가 이 역할을 수행하고, 직류 급속충전에서는 외부 충전 설비의 전력변환장치가 차량에 직류 전력을 공급합니다.[^doe]

주행할 때는 배터리의 직류 전력을 인버터가 전동기 구동에 필요한 교류로 변환합니다. 전동기에 공급하는 전압과 전류를 제어하여 차량의 구동 토크와 속도를 조절합니다. 또한 DC–DC 컨버터는 배터리 전압을 차량의 제어기와 각종 전장 부품에 필요한 직류 전압으로 변환합니다.

이처럼 전기차에서는 하나의 배터리를 중심으로 서로 다른 역할의 전력변환장치가 연결되어 동작합니다.[^e]

## 태양광 발전과 에너지저장장치 {#solar-and-storage}

태양전지는 빛을 받아 직류 전력을 생산합니다. 태양전지에서 얻을 수 있는 전력은 일사량과 온도, 운전 조건에 따라 달라집니다. 전력변환장치는 태양전지의 운전점을 조절하여 발전 전력을 이용하고, 전력계통에 연결하는 인버터는 직류를 계통에 공급할 수 있는 교류로 변환합니다.

**에너지저장장치(ESS)**는 에너지를 저장했다가 필요한 시점에 공급하는 시스템입니다. 배터리를 사용하는 ESS에서는 충전할 때 전력을 배터리에 저장하고, 방전할 때 저장된 에너지를 부하나 전력계통에 공급합니다. 전력변환장치는 각 동작에 필요한 전압과 전류를 조절하며, 충전과 방전에 따른 양방향 전력 흐름을 제어합니다.

태양광 발전과 ESS를 함께 구성하면 발전한 전력을 바로 사용하거나 저장한 뒤 나중에 사용할 수 있습니다. 이때 전력변환장치는 발전원, 배터리, 부하와 전력계통 사이에서 전력 전달을 담당합니다.[^e][^m]

## AI 데이터센터 {#ai-data-centers}

AI 데이터센터에는 연산을 수행하는 다수의 서버와 가속기가 설치됩니다. 전력계통에서 공급받은 전력은 배전과 여러 단계의 전력변환을 거쳐 각 서버와 연산 장치에 전달됩니다. 칩 근처의 DC–DC 컨버터는 연산 장치에 필요한 낮은 전압을 만들어 공급합니다.

AI 연산 장치는 큰 전류를 요구하며, 연산 상태에 따라 부하가 빠르게 변할 수 있습니다. 따라서 전력변환장치는 큰 전류를 공급하면서도 출력 전압을 정밀하게 유지하고, 급격한 부하 변화에 대응해야 합니다.

또한 제한된 공간에 많은 장치가 설치되므로 변환장치의 크기와 발열을 함께 고려해야 합니다. 개별 컨버터의 효율과 제어 성능에 더해, 전력계통에서 칩까지 이어지는 전체 전력 공급 구조의 손실과 신뢰성도 중요한 설계 대상입니다.[^pels]

## LED 조명 {#led-lighting}

LED 조명에서는 LED에 흐르는 전류를 조절하여 밝기를 제어합니다. 전력변환장치는 입력 전원을 LED 구동에 필요한 전압으로 변환하고, LED에 흐르는 전류를 설정한 값으로 유지합니다.

밝기 조절은 전류의 크기를 바꾸거나 LED에 전류를 공급하는 시간을 조절하여 구현할 수 있습니다. 따라서 이 응용에서는 전류 제어의 정확도와 밝기 조절 범위, 다양한 운전 조건에서의 효율과 발열이 중요한 설계 요소가 됩니다.[^led]

## 보조배터리 {#power-banks}

보조배터리는 외부 직류 전원으로 내부 배터리를 충전하고, 저장한 에너지를 휴대기기에 공급합니다. 배터리 전압은 충전 상태에 따라 변하므로, 전력변환장치는 이를 기기가 요구하는 직류 전압으로 조절해야 합니다.

입력 전압과 배터리 전압의 관계에 따라 승압과 강압이 필요하며, 하나의 전력변환 회로가 충전과 전원 공급을 번갈아 수행하는 양방향 구조도 사용됩니다. 이때 전력변환장치는 전력의 전달 방향과 동작 상태를 관리해야 하며, 변환 효율과 대기전력, 크기와 발열이 사용 가능한 에너지와 편의성에 영향을 줍니다.[^power-bank]

## 무정전전원장치 {#ups}

**무정전전원장치(UPS, Uninterruptible Power Supply)**는 입력 전원이 끊기거나 변동할 때도 부하에 필요한 전력을 공급하는 장치입니다. 서버와 통신 장비 등 전원 공급의 연속성이 중요한 기기에 사용됩니다.

대표적인 온라인 이중변환형 UPS에서는 정류기가 입력 교류를 직류로 변환하고, 인버터가 이를 다시 부하에 공급할 교류로 변환합니다. 정전이 발생하면 배터리가 인버터에 필요한 전력을 공급하여 출력을 유지합니다.

이 응용에서는 출력 전압과 주파수의 안정성, 정전과 복전 과정의 과도 응답, 배터리 운전 시간과 시스템 신뢰성이 중요합니다. 정상 운전 중에도 전력변환이 계속 이루어지는 구조에서는 변환 손실과 냉각 요구도 함께 고려해야 합니다.[^ups]

## 전기철도 {#electric-railways}

지하철과 전기철도에서는 전동기로 차량을 구동합니다. 전력변환장치는 외부에서 공급받은 전력을 전동기 구동에 필요한 형태로 변환하고, 전압·전류·주파수를 조절하여 운전 상태를 제어합니다.

회생제동이 가능한 시스템에서는 감속할 때 전동기를 발전기로 동작시켜 차량의 기계적 에너지를 전기에너지로 회수합니다. 회수한 전력은 설비 구성과 운전 조건에 따라 전력망이나 저장장치 등으로 전달됩니다. 따라서 전기철도에서는 큰 전력을 처리하는 능력과 함께 구동·제동에 따른 전력 흐름의 제어가 중요합니다.[^traction][^rail-regeneration]

## 인버터 용접기 {#inverter-welding}

인버터 용접기는 전력변환장치를 이용하여 용접에 필요한 전압과 전류를 공급합니다. 대표적인 직류 출력 구조에서는 입력 전원을 정류한 뒤 고주파로 스위칭하고, 변압기와 출력 정류·필터 회로를 거쳐 용접에 필요한 전원을 만듭니다.

고주파 변환을 이용하면 상용주파수 변압기를 사용하는 방식보다 자기 소자를 작게 구성할 수 있습니다. 또한 용접 방식과 작업 상태에 맞춰 출력을 조절해야 하므로, 대전류 전력변환과 출력 제어, 소자의 손실과 발열 관리가 중요한 설계 요소가 됩니다.[^welding]

## 의료용 X선 장비 {#medical-x-ray}

의료용 X선 장비에는 X선관을 구동하기 위한 고전압 전원과 필라멘트 전원 등이 필요합니다. 전력변환장치는 하나의 입력 전원으로부터 서로 다른 역할의 전원을 만들고, 장비의 동작 조건에 맞게 공급합니다.

촬영 방식에 따라 출력의 인가 시간과 반복 동작도 달라질 수 있으므로, 전원장치는 요구되는 출력에 정확하게 대응해야 합니다. 이 응용에서는 고전압 변환과 절연, 출력의 정확도와 응답, 여러 전원부를 포함하는 시스템의 신뢰성이 중요합니다.[^x-ray]

## 풍력발전 {#wind-power}

가변속 풍력발전에서는 바람의 조건에 따라 발전기의 회전 속도와 전기적 운전 상태가 달라집니다. 전력변환장치는 발전기의 운전 상태와 전력 흐름을 조절하고, 생산한 전력을 전력계통의 요구에 맞춰 전달하는 역할을 합니다.

발전기와 전력변환장치의 연결 구조는 발전 방식에 따라 달라집니다. 따라서 발전기에서 전력을 얻는 과정과 계통에 전력을 공급하는 과정을 함께 고려해야 합니다. 이 응용에서는 변화하는 풍속에 대한 대응, 변환 효율, 계통 연계 조건과 장기간 운전 신뢰성이 중요합니다.[^wind]

## 수소 수전해 {#hydrogen-electrolysis}

수전해는 전기에너지를 이용하여 물로부터 수소를 생산하는 과정입니다. 전력변환장치는 전력계통이나 재생에너지원에서 공급받은 전력을 수전해 장치가 요구하는 직류 전압과 전류로 변환합니다.

계통의 교류를 정류하고, 필요한 경우 후단 DC–DC 컨버터를 통해 수전해 장치에 공급하는 전력을 조절할 수 있습니다. 구체적인 구성은 입력 전원과 수전해 장치의 전기적 조건에 따라 달라집니다. 이 응용에서는 넓은 운전 범위에서의 전력 조절과 변환 효율, 대용량 전력 처리 및 계통 연계 특성이 중요합니다.[^hydrogen]

## HVDC 송전과 전력품질 제어 {#hvdc-and-power-quality}

**고압직류송전(HVDC, High-Voltage Direct Current)**은 전력을 높은 직류 전압으로 송전하는 방식입니다. 교류 계통 사이를 연결하는 대표적인 구성에서는 송전 측 변환소가 교류를 직류로 변환하고, 수전 측 변환소가 직류를 다시 교류로 변환합니다. 전력변환장치는 이 과정에서 전달되는 전력을 제어합니다.[^hvdc]

전력계통에는 전압과 전력품질을 조절하기 위한 전력전자 장치도 사용됩니다. **정지형 동기보상기(STATCOM, Static Synchronous Compensator)**는 전력변환장치를 이용하여 무효전력을 조절하고, 부하와 계통 상태의 변화에 따른 전압 변동을 완화합니다.[^statcom]

이러한 응용에서는 개별 부하에 전원을 공급하는 기능을 넘어, 전력계통 전체의 전력 전달과 전압 유지가 제어 대상이 됩니다. 따라서 대용량 전력변환 능력과 함께 계통과 연계된 동작 및 전력품질을 고려해야 합니다.

---

## 참고 자료 {#references}

[^e]: Robert W. Erickson, Dragan Maksimović, *Fundamentals of Power Electronics*, 3판. §1.1 「Introduction to Power Processing」, §1.2 「Several Applications of Power Electronics」. 전력변환의 개념, 컴퓨터 전원, 전기차 및 분산 전원 구조를 참고했습니다.
[^m]: Ned Mohan, Tore M. Undeland, William P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3판. §1-1·1-3·1-4(전력전자 시스템과 변환 분류), §10-1·10-3(스위칭 전원장치), §12-1(전동기 구동), §16-2-1(냉난방), §16-2-3(유도가열 조리), §17-4-1·17-4-4(태양광·에너지저장장치의 계통 연계)를 참고했습니다.
[^doe]: U.S. Department of Energy, [「Power Electronics Research and Development」](https://www.energy.gov/cmei/vehicles/power-electronics-research-and-development), 2026년 5월 29일 갱신. 「On-Board Chargers」 부분을 전기차 충전 방식의 보충 자료로 참고했습니다.
[^pels]: Marco Liserre, Kishan Joshi, Arkadeb Sengupta, [「Data Center: from the Grid to the Chip」](https://resourcecenter.ieee-pels.org/education/webinars/pels_edu_web_liserre_070926), IEEE PELS, 2026년 7월 9일. 공식 강연 소개의 AI 연산 장치 전원 요구와 전력계통에서 칩까지의 전력 공급 구조에 관한 설명을 보충 자료로 참고했습니다.
[^led]: Texas Instruments, [「PMP30439: 230 V in to 180 V out at 200 mA constant-current LED driver reference design」](https://www.ti.com/tool/PMP30439). 정전류 구동과 PWM 밝기 조절, 변환 효율 및 소형화에 관한 설명을 참고했습니다. 전류 크기와 공급 시간을 이용한 밝기 조절은 Mike Wang, [「Power and Dimming LED With TPS54200 and TPS54201」](https://www.ti.com/lit/an/slva881/slva881.pdf), SLVA881, 2017년 4월, §3, 인쇄/PDF 12쪽을 참고했습니다.
[^power-bank]: Texas Instruments, [「PMP40441: Multi-cell buck-boost battery charger system reference design for USB PD PPS」](https://www.ti.com/tool/PMP40441), 「Overview」. 보조배터리의 승강압 변환과 동일한 전력 경로를 이용한 충전·전원 공급 동작을 참고했습니다.
[^ups]: Infineon Technologies, [「Online UPS」](https://www.infineon.com/applications/solutions/power-conversion/ac-dc-power-conversion/uninterruptible-power-supply-ups/online-ups), 「Highest protection levels with double conversion」, 「Modularity improves reliability, scalability, and carbon footprint」. 이중변환 구조, 정전 시 배터리 전원 공급과 효율·신뢰성 요구를 참고했습니다.
[^traction]: Hitachi Energy, [「Traction」](https://www.hitachienergy.com/uk-ie/en/products-and-solutions/semiconductors/traction). 철도용 전력변환과 전동기 구동에 관한 설명을 참고했습니다.
[^rail-regeneration]: Hitachi Energy, [「Powering Switzerland's Rail Network for More Than a Century」](https://www.hitachienergy.com/fr/fr/news-and-events/customer-stories/powering-switzerlands-rail-network-for-more-than-a-century). 회생제동 에너지의 전력망 전달 사례를 참고했습니다.
[^welding]: Infineon Technologies, [「650 V TRENCHSTOP™ 5 D²Pak IGBT: Improving performance of a portable welding machine power supply using SMD on IMS」](https://www.infineon.com/assets/row/public/documents/24/42/infineon-650v-trenchstop-5-d2pak-igbt-applicationnotes-en.pdf), AN2018-23, V2.0, 2020년 1월 17일, §1.1·Fig. 3, 인쇄/PDF 4–5쪽. 인버터 용접기 구조와 고주파화에 따른 자기 소자 소형화를 참고했습니다.
[^x-ray]: Spellman High Voltage Electronics, [「MMB Medical Monoblock X-Ray Source」](https://www.spellmanhv.com/en/Products/MMB). 고전압 전원·필라멘트 전원·제어부의 구성과 펄스 촬영 응용을 참고했습니다.
[^wind]: Infineon Technologies, [「Wind power」](https://www.infineon.com/applications/industrial/wind), 「Overview」. 가변 풍속에서의 발전기 제어, 전력 흐름과 계통 요구, 효율·신뢰성에 관한 설명을 참고했습니다.
[^hydrogen]: Infineon Technologies, [「Hydrogen electrolysis」](https://www.infineon.com/applications/industrial/hydrogen-electrolyzer). 수전해용 AC–DC 변환과 후단 DC–DC 변환 구성을 참고했습니다.
[^hvdc]: Infineon Technologies, [「We make power infrastructure future-proof」](https://www.infineon.com/industry-insights/power-infrastructure-renewables). HVDC 송전에서의 AC–DC 및 DC–AC 변환을 참고했습니다.
[^statcom]: Hitachi Energy, [「STATCOM」](https://www.hitachienergy.com/in/en/products-and-solutions/facts/statcom). 전압원 컨버터를 이용한 무효전력 제어, 전압 안정화와 전력품질 개선을 참고했습니다.
