# K-평균 연구실 — 정답 없이 비슷한 것끼리 묶기 (비전공자판 v1.0)

이름표 없는 데이터를 K개의 무리로 나누는 **K-평균 군집**을, 어시장 물고기 158마리(Fish Market 데이터)의 체형 숫자로 **직접 돌려 보며** 배우는 해설 시리즈입니다. 주판봇 USER팀(주판봇 · 조수 하루 · 인턴1 시아 · 인턴2 모아)과 초파리와 features팀(초파리 연구원 · X1 반례 찾기 · X2 숫자 확인 · X3 조건 바꾸기)이 라운드마다 겨루고, 박사가 심판을 봅니다.

- **바로 보기 (GitHub Pages):** https://adminmrobo.github.io/kmeans_clustering_lab/
- 글 · 안상선 ((주)M-Robo 대표) · 2026-12-22 (v1.2 2026-12-23) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 차례
| 편 | 페이지 | 핵심 질문 | 실험 도구 | 라운드 |
|---|---|---|---|---|
| 목차 | [index.html](index.html) | — | — | — |
| 1부 | [K-평균은 어떻게 묶을까](01_kmeans.html) | 정답 없이 무엇을 보고 묶을까? | 이름표 뗀 물고기, 종류별 중심점, 새 물고기 배정기, 한 바퀴씩 돌리기, 관성 기록기 + K별 관성 측정기 | 6 |
| 2부 | [K는 몇 개가 좋을까](02_choose_k.html) | K를 어떻게 고르고 결과를 어떻게 믿을까? | 엘보 그래프, 단위 맞추기 비교, 출발점 200번, 실루엣, 초승달 + 정답표 맞대기 | 6 |
| 3부 | [K-평균이 못 묶는 모양은 누가 묶을까](03_other_methods.html) | K-평균 대신 무엇을, 언제는 그래도 K-평균? | 가계도 자르기(Ward), DBSCAN 반경, 확률 지도(가우스 혼합), 네 방법 비교, 외딴 점 + 결과와 계산 시간 | 6 |
| 마지막 장 | [실전 연습장](practice/index.html) | 현장에 놓으면 무엇을 의심할까? | 수산물 선별장 · 쇼핑몰 · 사진 색 줄이기, 미션 9개 | — |

## 이 시리즈의 특징
- 원자료(K-Means 인포그래픽 9장)의 숫자 예시를 모두 검산했습니다. 다르게 쓴 곳 두 군데: ⑥ "최소 관성" → "지역 최소", ⑧ k-means++ "거리에 비례" → "거리의 제곱에 비례".
- 1부 1단계에 K-평균과 KNN(분류·회귀)의 차이 상자, 1부 끝에 "오래됐는데 왜 아직도 쓸까 — K-평균의 70년" 절이 있습니다.
- 모든 계산은 페이지 안 자바스크립트로 합니다(외부 라이브러리 없음, 브라우저 저장소 쓰지 않음, 시드 고정).

## 직접 돌려 보기
- [실습 노트북](notebooks/kmeans_fish.ipynb) · [Colab에서 열기](https://colab.research.google.com/github/adminmrobo/kmeans_clustering_lab/blob/main/notebooks/kmeans_fish.ipynb) · [물고기 158마리 CSV](data/fish_market_158.csv)

## 폴더
- `_build/` — 페이지 원본(`src/`), 공통 디자인·엔진(`lab.css`, `lab.js`, `km.js`), 빌드(`build.py`), 지식 색인(`gen_kg.py`, `kg/`), 한 번에 빌드(`finalize.sh`). 캐릭터 그림 묶음 `sprites.json`은 저장소에 넣지 않습니다.
- `assets/img/` — 공유 미리보기 그림(og).
- `docs/` — 그림 지시문, 검토 기록(원자료 검산표 포함).
- `notebooks/`, `data/` — 실습 노트북과 데이터.

## 자료
- 물고기 데이터: Fish Market (Kaggle 공개 데이터), 원본 159마리 중 무게 0인 1마리를 뺀 158마리.
- 원자료 인포그래픽 「9 K-Means Concepts Every Developer Should Know」 9장: 출처 확인 중(원저작자 미상). 그림은 옮겨 싣지 않고 내용 순서만 참고했으며 숫자 예시는 모두 다시 계산했습니다([검산표](docs/REVIEW.md)).
- 3부 원자료 인포그래픽 「Clustering Algorithms Explained」 6장: 그림 왼쪽 위 "ML Tut" 표시, 정확한 출처 확인 중. 내용 순서만 참고.
- 참고문헌: Lloyd (1982), MacQueen (1967), Steinhaus (1956), Arthur & Vassilvitskii (2007), Rousseeuw (1987), Jain (2010), Jégou 외 (2011), Sculley (2010), Ward (1963), Ester 외 (1996), Dempster 외 (1977). 각 페이지 아래 꾸러미에 서지 정보가 있습니다.
- 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions) — 캐릭터 이름·설정·그림은 저작권자의 허락 없이 사용할 수 없습니다.
