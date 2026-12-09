# 정상상태 해석 그림 원본

`figures/`에는 절별 정성 도식 8개의 SVG와 PNG가 있습니다. 본문은 SVG를 사용하고 PNG를 함께 보관합니다.

`generate_figures.py`는 전체 작성 코드이며 NumPy, Matplotlib, Pillow가 필요합니다. Noto Sans CJK 한글 폰트를 사용합니다. 다른 환경에서는 코드의 `FONT`를 설치된 폰트 경로로 바꾸십시오. 실행하면 같은 폴더의 `figures/`에 SVG·PNG를 만들고 검토용 모음 이미지와 명세를 생성합니다. SVG 글자는 경로로 저장합니다.

모든 Δ는 첨두간 값입니다. 축의 높이와 파형의 크기 비는 정성적인 설명을 위한 값으로, 실제 설계값이나 측정·회로 시뮬레이션 결과가 아닙니다.

근거는 E: Erickson·Maksimović 3판과 K: Choi 2판이며, 각 그림의 위치는 `figures_manifest.json`과 [정상상태 해석](../../DC-DC/SteadyStateAnalysis.md)의 참고 자료에 기록했습니다.
