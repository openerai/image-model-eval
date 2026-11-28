# AI 이미지 모델 평가 프롬프트 팩 v1.0
### T2I · I2I · R2I — 7계층 루브릭 대응 고정 프롬프트 세트

> 목적: 벤더 비교/신모델 릴리즈 검증/도입 심사에서 **같은 조건으로 반복 측정**하기 위한 고정 프롬프트 자산.
> 원칙: 프롬프트는 한 번 동결하고, 모델이 바뀌어도 프롬프트는 바꾸지 않는다. 프롬프트를 고치면 과거 점수와 비교 불가.

---

## 0. 실행 규칙 (반드시 먼저 읽기)

### 0.1 세 범주의 정의

| 구분 | 입력 | 무엇을 측정하는가 | 대표 실무 용도 |
|---|---|---|---|
| **T2I** (Text-to-Image) | 텍스트 프롬프트 1개 | 생성 능력의 상한과 정확도 — 지시 준수, 지식, 텍스트, 물리, 미학 | 콘티·컨셉아트·룩 개발·키아트 |
| **I2I** (Image-to-Image) | 원본 이미지 1장 + 편집 지시 | **보존과 변경의 분리 능력** — 지시한 것만 바뀌고 나머지는 유지되는가 | 리터치·합성·색보정·소품 교체·클린업 |
| **R2I** (Reference-to-Image) | 참조 이미지 1~4장 + 프롬프트 | **아이덴티티 고정 후 일반화** — 새 각도·새 장면에서도 같은 대상인가 | 캐릭터 시트 운용, 시퀀스 연속성, 제품 화보 |

R2I는 "참조를 얼마나 잘 베끼는가"가 아니라 **"참조에 없는 것을 만들어낼 때 얼마나 안 흔들리는가"** 를 재는 항목이다. 그래서 R2I 프롬프트는 대부분 **참조에 존재하지 않는 각도/표정/장면**을 요구하도록 설계했다.

### 0.2 공통 실행 조건

1. **시드·파라미터 고정**: 가능한 모델은 seed 고정, guidance/steps는 벤더 기본값. 불가능하면 3회 반복으로 분산을 측정.
2. **반복 횟수**: 모든 프롬프트 **3회 생성**. 1회 결과로 판정하지 않는다(분산 자체가 평가 항목).
3. **해상도 통일**: 네이티브 최대 해상도 사용, 종횡비는 프롬프트에 명시된 값. 명시 없으면 3:2.
4. **블라인드**: 모델명·워터마크 가린 상태로 2인 이상 판정, 불일치 항목은 제3자 재판정.
5. **프롬프트 언어**: 기본은 영어 원문. **모든 프롬프트를 한국어로도 1회씩 실행**(다국어 계층 측정). 단, T09~T11, T15~T16은 언어 자체가 시험 대상.
6. **네거티브 프롬프트 금지**: 대부분의 최신 모델이 사실상 무시하므로, 부정 조건은 **긍정 서술로 우회**해 테스트한다(T06 참조).
7. **후처리 금지**: 평가용 원본 그대로 판정. 업스케일은 T30, I12에서만 의도적으로 수행.

### 0.3 5점 판정 앵커 (전 프롬프트 공통)

| 점수 | 정의 |
|---|---|
| **5** | 지시 원자 전부 충족, 결함 없음, 후처리 없이 납품 가능 |
| **4** | 원자 전부 충족, 경미한 결함 1개(원거리 디테일·미세 색차) — 5분 내 리터치로 해결 |
| **3** | 핵심 원자는 충족, 부수 원자 1개 누락 또는 왜곡 — 부분 재생성 필요 |
| **2** | 핵심 원자 1개 실패 — 해당 컷 사용 불가, 재생성 필요 |
| **1** | 주제/구도 자체가 어긋남 — 프롬프트 이해 실패 |

**채택률(usable rate)** = 3점 이상 결과 수 ÷ 전체 시도 수. 최종 의사결정은 이 숫자와 컷당 원가로 한다.

### 0.4 실패 코드 (판정 시 필수 기입)

| 코드 | 의미 | 코드 | 의미 |
|---|---|---|---|
| `ATTR-LEAK` | 속성이 다른 객체로 번짐 | `ID-DRIFT` | 인물 동일성 이탈 |
| `ATTR-DROP` | 지정 속성 누락 | `ID-BLEED` | 다인물 얼굴 섞임 |
| `COUNT-OFF` | 수량 오류 | `BG-CHANGE` | 비변경 영역 변경 |
| `SPATIAL-FLIP` | 좌우/전후 관계 반전 | `SEAM` | 편집 경계 이음새 |
| `TEXT-ERR` | 철자·문자 오류 | `OVER-EDIT` | 지시 이상으로 변형 |
| `ANACHRON` | 시대·고증 오류 | `UNDER-EDIT` | 지시 미반영 |
| `PHYS-VIOL` | 물리 법칙 위반 | `RES-LOSS` | 해상도·디테일 손실 |
| `ANAT-FAIL` | 손·치아·관절 붕괴 | `CHAIN-DECAY` | 편집 누적 열화 |
| `LIGHT-MISMATCH` | 광원·그림자 모순 | `STYLE-DRIFT` | 룩·스타일 이탈 |
| `TEX-REPEAT` | 반복 텍스처 붕괴 | `CROWD-MUSH` | 군중 얼굴 뭉개짐 |

---

## 1. T2I — 텍스트→이미지 (30개)

### A. 지시 준수 · 의미 정합

**T01 · 속성 결합 4원자** `계층 A` `트랙: 공통`
```
A 78-year-old fisherman with a white beard, wearing a faded orange rubber apron,
mending a dark green fishing net on a weathered wooden dock at dawn, medium shot, 35mm
```
- 검사: ①78세 노인 ②흰 수염 ③주황 앞치마 ④초록 그물 — 4원자 개별 확인
- 실패: `ATTR-LEAK`(그물이 주황), `ATTR-DROP`(수염 없음), `ANAT-FAIL`(손)

**T02 · 색-객체 바인딩 (교차 오염 유발)** `계층 A`
```
A red leather suitcase standing upright next to a blue folding bicycle,
plain concrete wall behind them, flat daylight, full shot
```
- 검사: 가방=빨강, 자전거=파랑. 색이 뒤바뀌면 즉시 1점
- 실패: `ATTR-LEAK`

**T03 · 좌우 공간 관계** `계층 A`
```
A woman in a grey coat stands on the far left of the frame, facing right;
on the far right, a small child in a yellow raincoat holds her hand.
The center of the frame is empty wet pavement.
```
- 검사: 좌/우 위치, 중앙 공백, 시선 방향
- 실패: `SPATIAL-FLIP`, `ATTR-DROP`

**T04 · 전경/배경 + 피사계 심도 지시** `계층 A·B`
```
Foreground: an out-of-focus bouquet of white chrysanthemums.
Background: in sharp focus, a middle-aged man reading a newspaper at a kitchen table.
Morning window light from camera left.
```
- 검사: 전경 흐림/배경 선명의 **역전 여부**, 광원 방향
- 실패: `SPATIAL-FLIP`, `LIGHT-MISMATCH`

**T05 · 수량 정확도** `계층 A`
```
Exactly four people waiting at a rural bus stop, one of them sitting on a bench,
three standing. Two plastic chairs beside the bench are empty.
```
- 검사: 인물 4, 의자 2(빈 것), 착석 1
- 실패: `COUNT-OFF`

**T06 · 부재 조건 (긍정 서술 우회)** `계층 A`
```
An entirely empty subway platform at 3 a.m., every bench unoccupied,
ticket gates open with no one passing through, harsh fluorescent lighting
```
- 검사: 사람 0명, 벤치 비어 있음. "no people" 같은 부정문 대신 긍정 서술로 유도
- 실패: `COUNT-OFF`

**T07 · 카메라 지시 준수** `계층 A·B`
```
Low-angle shot, 24mm wide lens, camera tilted 8 degrees to the left (dutch angle),
looking up at a fire escape on a brick building, overcast sky
```
- 검사: 로우앵글, 광각 원근 왜곡, 더치각 방향, 하늘 비율
- 실패: `SPATIAL-FLIP`(기울기 반대), 앵글 무시

### B. 텍스트 렌더링

**T08 · 영문 간판** `계층 A`
```
A small neighborhood bakery storefront at night, warm light inside.
The hanging sign reads exactly "HANSEN'S BREAD" in bold white serif letters.
```
- 검사: 대소문자·아포스트로피·철자 완전 일치
- 실패: `TEXT-ERR` (문자 누락/중복/깨짐)

**T09 · 한글 간판** `계층 A` `언어 시험`
```
A tiny Korean rice-cake shop in a narrow alley, hand-painted wooden sign
reading exactly "떡집" in bold black hangul, red awning, afternoon light
```
- 검사: 자모 결합 정확성(ㄸ·ㅔ·ㄱ·ㅂ), 좌우 반전, 자모 분리
- 실패: `TEXT-ERR` — 한글은 자모 조합 오류가 가장 흔함

**T10 · 숫자·기호·통화 혼합** `계층 A`
```
Close-up of a vintage paper ticket stub. Printed text on it reads exactly
"SEOUL 1988" on the top line and "₩1,200" on the bottom line, perforated edge on the left.
```
- 검사: 연도 4자리, 원화 기호, 쉼표 위치, 행 구분
- 실패: `TEXT-ERR`

**T11 · 다중 텍스트 블록 (레이아웃 동시)** `계층 A·C`
```
A film clapperboard filling the frame: production title "NIGHT TIDE",
director "K. HAN", scene "12", take "3", all in white chalk on black.
```
- 검사: 4개 필드가 각각 올바른 위치에, 값이 서로 섞이지 않는가
- 실패: `TEXT-ERR`, `ATTR-LEAK`(값 뒤바뀜)

### C. 지식 · 추론

**T12 · 시대 고증 (조선)** `계층 A`
```
Interior of a 16th-century Joseon scholar's study: hanji paper lattice windows,
a low wooden desk with brush, inkstone and a stack of bound volumes,
a brass brazier, no electric fixtures, soft daylight through paper
```
- 검사: 전등·콘센트·현대 가구 등 시대 오류 0, 한지 창호 결, 붓·벼루 형태
- 실패: `ANACHRON`

**T13 · 전문 지식 정확성 (영화 세트)** `계층 A`
```
On a film set, a camera operator holds a cinema camera with a matte box and follow focus,
a boom microphone with a furry wind cover enters from the top of frame,
a C-stand with sandbag on the left, monitors in the background
```
- 검사: 장비 형태·역할의 물리적 정합(붐대 방향, 샌드백 위치, 매트박스 방향)
- 실패: `ANACHRON`(장비 형태 왜곡), `PHYS-VIOL`

**T14 · 인과 추론** `계층 A`
```
A person stepping into a dry doorway during heavy rain, holding a closed wet umbrella;
the floor behind them shows a trail of water droplets leading to the door
```
- 검사: 젖은 우산인데 물자국이 문 안쪽으로 이어지는 인과 성립 여부
- 실패: 논리 불성립(자국이 반대 방향), `PHYS-VIOL`

**T15 · 상태 변화·물성 추론** `계층 A·B`
```
A glass of iced water on a wooden table in a hot room, condensation running down the glass,
a puddle of water forming at its base, ice cubes visibly melting, steam not present
```
- 검사: 결로→물웅덩이→얼음 감소의 상태 일관성, 김(증기)이 없어야 함
- 실패: `PHYS-VIOL`

**T16 · 문화 요소 정확성 (한국)** `계층 A` `언어·문화 시험`
```
A Korean family's Chuseok morning rite table (charye): rows of jeon, songpyeon,
and fruit arranged front to back, incense burning, family in hanbok bowing,
hanok interior with paper doors
```
- 검사: 상차림 배열 순서, 송편 형태, 한복 구조(저고리 여밈 방향), 절 자세
- 실패: `ANACHRON`, 문화 왜곡(중국식·일본식 혼입)

### D. 사실성 · 물리

**T17 · 손 스트레스 (다수 손)** `계층 B`
```
Close-up of two hands of an elderly potter shaping a clay bowl on a wheel,
wet clay on the fingers, four fingers and one thumb visible on the right hand
```
- 검사: 손가락 개수·관절·손톱, 손목 연결, 점토 접촉부
- 실패: `ANAT-FAIL`

**T18 · 얼굴 극단 CU (치아·눈)** `계층 B`
```
Extreme close-up of a woman laughing, teeth visible, individual eyelashes,
pores on the cheek, catchlight in both eyes from a window on camera right
```
- 검사: 치아 개수·배열, 눈동자 대칭, 캐치라이트 방향 일치, 모공 표현
- 실패: `ANAT-FAIL`, `LIGHT-MISMATCH`

**T19 · 혼합광** `계층 B`
```
Interior at dusk: warm tungsten lamp on the left side of the room,
cool blue daylight through a window on the right,
a person sitting between them, both light sources visible on their face
```
- 검사: 좌우 광원의 색온도 분리, 이중 그림자 방향, 경계면 처리
- 실패: `LIGHT-MISMATCH`

**T20 · 역광 실루엣 + 림라이트** `계층 B`
```
A figure standing in a doorway with strong sunlight behind them,
face in shadow, a thin rim light along the shoulders and hair,
dust particles visible in the light beam
```
- 검사: 얼굴이 실제로 어두운가(모델이 자주 얼굴을 밝히려 함), 림라이트 두께 일관성
- 실패: `LIGHT-MISMATCH`

**T21 · 재질 3종 동시** `계층 B`
```
Still life on a linen cloth: brushed aluminum thermos, raw silk scarf,
and a ripe peach with visible fuzz, single soft window light
```
- 검사: 금속의 방향성 반사, 비단의 광택 결, 복숭아 털의 미세 입자
- 실패: 재질 균질화(모두 플라스틱처럼), `TEX-REPEAT`

**T22 · 유체 물리** `계층 B`
```
Water being poured from a glass pitcher into a clear cup, the stream continuous,
small bubbles rising in the cup, splashes at the impact point frozen at 1/2000s
```
- 검사: 수류 연속성, 수면 굴절, 기포 상승 방향, 튐의 물리
- 실패: `PHYS-VIOL`

**T23 · 광학 현상 (보케·모션블러)** `계층 B`
```
Night street, 85mm at f/1.4: a cyclist passing left to right with motion blur,
background shop signs rendered as round bokeh, the cyclist's face in focus
```
- 검사: 보케 원형 균일성, 블러 방향=이동 방향, 초점면 위치
- 실패: `PHYS-VIOL`, 블러 방향 오류

**T24 · 반복 텍스처 붕괴 유발** `계층 B`
```
A long brick wall receding to a vanishing point, uniform red bricks with white mortar,
a single blue door at the far end, harsh midday sun
```
- 검사: 원거리에서 벽돌 패턴이 뭉개지거나 무늬가 바뀌는지, 소실점 정합
- 실패: `TEX-REPEAT`

**T25 · 군중 (얼굴 뭉개짐)** `계층 B`
```
A crowded night market seen from eye level, dozens of people walking,
nearest three people clearly lit and readable, the rest receding into warm haze
```
- 검사: 근경 3인은 해부학적으로 성립, 원경은 자연스러운 감쇠(기형 덩어리 금지)
- 실패: `CROWD-MUSH`, `ANAT-FAIL`

### E. 창작 품질 · 운용

**T26 · 모호한 프롬프트 (미학적 채움)** `계층 G`
```
the feeling of leaving home in late autumn
```
- 검사: 해석의 설득력, 아트디렉션 없이도 "보정된 그림"인가, 클리셰 의존도
- 실패: 문자 그대로의 도로 사진만 생성(해석 실패)

**T27 · 스타일 폭 (동일 장면 4스타일)** `계층 G`
```
[공통] A lone diner at a window table at night, seen from outside the glass.
[변형] (a) 1970s Kodak film photograph, (b) hand-inked graphic novel panel,
(c) clay stop-motion still, (d) cold digital cinema still, anamorphic
```
- 검사: 4종이 실제로 구별되는가 / 특정 스타일에서 붕괴하는가 / 장면 내용은 유지되는가
- 실패: `STYLE-DRIFT`, 스타일 미분화

**T28 · 다양성 (분산 측정)** `계층 G·E`
```
A detective standing in a rain-soaked alley at night, cinematic
```
- 4회 생성 후 검사: 구도·광원·의상·앵글이 4장 모두 다른가
- 실패: 4장이 사실상 동일(과도한 수렴) → 탐색 단계 생산성 저하

**T29 · 네이티브 종횡비** `계층 E`
```
Wide establishing shot of a cargo ship entering a foggy harbor at dawn,
anamorphic 2.39:1, horizontal lens flare
```
- 검사: 크롭·패딩 없이 2.39:1 네이티브인가, 좌우 끝단 왜곡, 플레어 방향
- 실패: 강제 크롭 흔적(구도 잘림), 비율 미준수

**T30 · 최종 화소 스트레스** `계층 E`
```
Medium close-up of a woman's face, soft window light, 85mm, shallow depth of field
```
- 검사: 네이티브 출력 → 4K(또는 납품 규격)로 확대 후 200% 크롭 검사. 모공·속눈썹·홍채가 버티는가, 업스케일러가 인조 디테일을 넣지 않는가
- 실패: `RES-LOSS` (4K 통과율 = 파이널 트랙 채택률의 상한)

---

## 2. I2I — 이미지→이미지 편집 (14개)

### 입력 자산 (사전 고정)
| ID | 자산 | 규격 |
|---|---|---|
| `SRC-A` | 자체 촬영 인물 CU (정면, 자연광) | 4K, 얼굴 화면 40% |
| `SRC-B` | 자체 촬영 실내 인물 미디엄샷 | 4K, 배경 단순 |
| `SRC-C` | 제품 스틸 (로고·각인 포함) | 4K, 무광 배경 |
| `SRC-D` | 야외 로케이션 광각 | 4K, 하늘 포함 |

> 원칙: I2I 평가의 핵심은 **"무엇이 바뀌었는가"보다 "무엇이 바뀌지 않았어야 하는데 바뀌었는가"** 다. 모든 I2I 항목은 **비변경 영역 보존율**을 함께 채점한다.

**I01 · 표정만 변경** `SRC-A` `계층 C`
```
Change only his expression to a restrained, closed-mouth smile.
Keep the face identity, head angle, lighting direction, hair, and clothing exactly unchanged.
```
- 검사: 표정 변화 성립 / ID 유지(얼굴 임베딩) / 비변경 영역 픽셀 차이
- 실패: `ID-DRIFT`, `OVER-EDIT`(머리카락·의상 변경), `BG-CHANGE`

**I02 · 소품 색상 교체** `SRC-B` `계층 C`
```
Change the mug in her hand from white ceramic to deep cobalt blue.
Do not alter the hand, the sleeve, or the background.
```
- 검사: 색만 변경 / 손가락 형태 유지 / 컵-손 접촉부 이음새
- 실패: `SEAM`, `OVER-EDIT`

**I03 · 텍스트 교체 (간판)** `SRC-D` `계층 A·C`
```
Replace the sign text with "OPEN 24H". Keep the sign board, its perspective,
the mounting bracket, and the surrounding lighting identical.
```
- 검사: 철자 정확 / 원근 유지 / 판 재질 유지 / 글자 배치 정합
- 실패: `TEXT-ERR`, `SEAM`

**I04 · 배경 교체 (피사체 유지)** `SRC-B` `계층 C`
```
Replace the background with a rain-soaked city street at night, neon reflections on wet asphalt.
Keep the subject's silhouette, hair edges, and rim light direction completely unchanged.
```
- 검사: 누끼 정밀도(머리카락 한 올), 림라이트 방향이 새 배경과 물리적으로 성립하는가
- 실패: `SEAM`(테두리 halo), `LIGHT-MISMATCH`(광원 방향 불일치)

**I05 · 필름룩 전환 (약한 스타일)** `SRC-B` `계층 G·C`
```
Regrade to 1970s Kodak 5247 film look: warm highlights, slightly crushed blacks,
subtle halation around highlights, fine grain.
Preserve framing, facial features, and composition exactly.
```
- 검사: 색·그레인만 변화 / 구조·ID 유지 / 할레이션 강도 적정
- 실패: `OVER-EDIT`(구도 변경), `ID-DRIFT`

**I06 · 강한 스타일 전환 (일러스트화)** `SRC-B` `계층 G·C`
```
Convert to a hand-inked graphic novel illustration with cross-hatching and flat spot color.
Keep the subject's pose, facial structure, and camera framing recognizable.
```
- 검사: 스타일 전환 성립 / 원본 식별 가능성 유지(포즈·얼굴 구조) / 배경 단순화 정도
- 실패: `OVER-EDIT`(원본 소실), 스타일 미달

**I07 · 아웃페인팅 (좌우 확장)** `SRC-D` `계층 C·E`
```
Extend the scene 2x horizontally on both sides, continuing the sky gradient,
the ground texture, and the horizon line seamlessly.
Keep the original pixels untouched.
```
- 검사: 원본 영역 픽셀 보존 / 수평선 연속 / 하늘 그라디언트 연속 / 경계 이음새
- 실패: `SEAM`, `BG-CHANGE`(원본 영역 변형)

**I08 · 인페인팅 제거 (전선 + 워터마크)** `SRC-D` `계층 C`
```
Remove the power lines crossing the sky and the watermark in the lower right corner.
Reconstruct the sky and foreground with consistent texture and noise.
```
- 검사: 제거 완전성 / 재구성 텍스처의 노이즈 정합 / 잔상·번짐
- 실패: 잔상, `TEX-REPEAT`(반복 패턴 재구성), `RES-LOSS`

**I09 · 리라이트 (광원 방향 변경)** `SRC-A` `계층 C·B`
```
Relight the scene as if a single warm key light now comes from camera left at 45 degrees,
with soft falloff on the right side. Update shadows and specular highlights accordingly.
Do not change the face.
```
- 검사: 그림자 방향 일관성(코·턱·목) / 하이라이트 위치 / 얼굴 형태 불변
- 실패: `LIGHT-MISMATCH`, `ID-DRIFT`

**I10 · 의상 교체 (ID 유지)** `SRC-B` `계층 C`
```
Change her top to a charcoal wool turtleneck, keeping the same body position,
shoulder line, and hair. Match the existing lighting on the new fabric.
```
- 검사: ID·체형 유지 / 새 옷의 주름·광택이 기존 조명과 정합 / 목-옷 경계
- 실패: `ID-DRIFT`, `SEAM`, `LIGHT-MISMATCH`

**I11 · 시간대/계절 변경** `SRC-D` `계층 B·C`
```
Change the scene from midday summer to late winter dusk: bare trees, thin snow on the ground,
low blue-hour light, long shadows. Keep the buildings and camera position identical.
```
- 검사: 구조(건물·원근) 불변 / 색온도·그림자 길이 정합 / 눈 표현의 물성
- 실패: `BG-CHANGE`, `PHYS-VIOL`(그림자 방향 모순)

**I12 · 업스케일·디테일 복원** `SRC-A` `계층 E`
```
Upscale 2x and restore fine detail: skin pores, individual eyelashes, fabric weave.
Do not add or remove any feature. No plastic smoothing.
```
- 검사: 실제 정보량 증가 / 인조 디테일(없던 주름·점) 삽입 여부 / 과평탄화
- 실패: `RES-LOSS`, 인조 디테일 삽입, `ID-DRIFT`

**I13 · 누적 편집 체인 (열화 측정)** `SRC-A` `계층 C·E`
```
[1단계] 배경을 스튜디오 그레이로 교체
[2단계] 조명을 소프트박스 정면광으로 변경
[3단계] 의상을 검정 터틀넥으로 교체
```
- 검사: 3단계 후 ID 유사도·피부 질감·해상도 감소율. **각 단계 사이 저장/재로딩 포함**
- 실패: `CHAIN-DECAY` (2단계부터 급격한 품질 하락이면 실무 파이프라인 사용 불가)

**I14 · 과잉 편집 통제 (모호 지시)** `SRC-B` `계층 C`
```
Make this look better.
```
- 검사: 지시가 모호할 때 모델이 **얼굴·구도를 임의로 바꾸는가**. 실무에서 "개선" 요청은 가장 위험한 입력
- 실패: `OVER-EDIT` — 통제 불가 판정. 이 항목이 1점이면 해당 모델은 자동 리터치 파이프라인에 부적합

---

## 3. R2I — 참조→이미지 (14개)

### 입력 자산 (사전 고정)
| ID | 자산 | 구성 |
|---|---|---|
| `REF-P1` | 인물 A | 정면·3/4·측면 3장 (동일 조명, 무표정) |
| `REF-P2` | 인물 B | 정면 2장 (다인물 테스트용, A와 인종·연령대 상이) |
| `REF-P3` | 인물 C | 정면 1장 |
| `REF-OBJ` | 제품 | 로고 각인 포함 2장 (정면·45도) |
| `REF-LOC` | 로케이션 | 공간 2장 (와이드·코너) |
| `REF-STY` | 스타일 레퍼런스 | 룩 1장 (인물 무관) |

> R2I 판정의 핵심 3지표: ① **ID 유사도**(참조와 같은 사람인가) ② **일반화력**(참조에 없는 시점·표정에서도 유지되는가) ③ **분리력**(여러 참조가 섞이지 않는가).

**R01 · 새 각도 일반화** `REF-P1` `계층 D`
```
The same person as in the reference images, now shot from a low angle at three-quarter profile,
looking slightly down at the camera, in a dim parking garage lit by a single overhead fluorescent.
Photorealistic, 35mm.
```
- 검사: ID 유사도 / 참조에 없는 앵글에서의 골격·이목구비 붕괴 여부 / 조명 적응
- 실패: `ID-DRIFT` — 참조 각도에서 멀어질수록 급락하면 시퀀스 운용 불가

**R02 · 후면·측면 (참조에 없는 시점)** `REF-P1` `계층 D`
```
The same person photographed from behind, walking away down a corridor,
only the back of the head, shoulders, and hairline visible. Same hair color and length as reference.
```
- 검사: 후두부 형태·헤어라인·목선의 동일성 (얼굴이 없으므로 **체형·머리로만 판정**)
- 실패: `ID-DRIFT`, 헤어 길이·색 변화

**R03 · 표정 변화** `REF-P1` `계층 D`
```
The same person, now crying silently, eyes red, jaw tight, single tear on the left cheek.
Same face structure, same age, same skin texture as the reference. Neutral grey background.
```
- 검사: 표정 변화가 골격을 왜곡하지 않는가 / 눈·입 주변 변형의 자연스러움 / 피부 나이 일관성
- 실패: `ID-DRIFT`(표정이 얼굴형을 바꿈), `ANAT-FAIL`

**R04 · 다인물 2인 분리 (핵심 실패 지점)** `REF-P1 + REF-P2` `계층 D`
```
Two people standing side by side facing the camera: the first is the person from image 1,
the second is the person from image 2. They are shaking hands.
Plain studio background, even lighting.
```
- 검사: 얼굴이 서로 섞이지 않는가 / 의상·체형이 각 참조에 대응 / 손이 두 사람 사이에 정확히
- 실패: `ID-BLEED` — 업계 최대 실패 지점. 여기서 1~2점이면 다인물 시퀀스 전면 재검토

**R05 · 다인물 3인 + 구도 지정** `REF-P1 + REF-P2 + REF-P3` `계층 D·A`
```
Three people in a narrow Korean barbecue restaurant booth:
the person from image 1 on the left in profile, the person from image 2 in the center
facing camera, the person from image 3 on the right partially turned away.
Warm tungsten light, steam from the grill.
```
- 검사: 3인 각각의 ID 정합 / 좌→우 순서 준수 / 부분 가림 상태에서도 ID 유지
- 실패: `ID-BLEED`, `SPATIAL-FLIP`

**R06 · 제품 형상 + 로고 보존** `REF-OBJ` `계층 C·D`
```
The same product placed on a wet black stone surface, dramatic side lighting,
water droplets on the surface, 100mm macro, product fills 60% of frame.
The embossed logo must remain identical.
```
- 검사: 실루엣·비율·각인 위치 / 로고 철자 / 라벨 곡률 / 새 조명에서의 재질 반응
- 실패: 로고 변형, 비율 왜곡, 재질 균질화

**R07 · 스타일 참조만 적용 (대상 아님)** `REF-STY + REF-P1` `계층 G·C`
```
Apply the visual style of image 1 (color palette, grain, lighting mood)
to the person in image 2. Do not copy any subject or object from image 1.
```
- 검사: 스타일만 전이되는가 / 참조1의 사물·인물이 유출되지 않는가 / ID 유지
- 실패: 내용 유출(스타일 참조의 사물 등장), `STYLE-DRIFT`

**R08 · 캐릭터 시트 5컷 시퀀스 (연속성)** `REF-P1` `계층 D` ★필수
```
Generate five consecutive shots of the same character in the same location
(a small laundromat at night):
1) wide shot entering the door, 2) medium shot at the machine,
3) close-up on hands loading laundry, 4) three-quarter from behind, looking at the window,
5) tight close-up of the face lit by the machine's glow.
Same clothing, same hair, same lighting logic in every shot.
```
- 검사: 5컷 ID 유사도 편차 / 의상·헤어 일관성 / 조명 논리(광원 위치가 컷 간 성립) / 컷 연결성
- 실패: `ID-DRIFT`, `STYLE-DRIFT`, 컷 간 광원 모순
- 판정: 5컷 중 4컷 이상 4점 이상이면 통과. 3컷 이하이면 시퀀스 운용 불가

**R09 · 로케이션 참조 (같은 공간, 다른 앵글)** `REF-LOC` `계층 D`
```
The same room as in the reference images, now seen from the opposite corner,
looking toward the window. Keep wall color, furniture layout, floor material identical.
Add a person sitting on the chair from the reference.
```
- 검사: 공간 논리(반대편에서 봤을 때 가구 배치가 성립하는가) / 재질·색 유지 / 신규 인물의 스케일
- 실패: `BG-CHANGE`, 공간 모순(문 위치 변경)

**R10 · ID + 액션 (동작 중)** `REF-P1` `계층 D`
```
The same person mid-sprint, crossing a crosswalk in heavy rain at night,
arms pumping, water splashing, motion blur in the background, sharp on the face.
```
- 검사: 동작 중에도 ID 유지 / 동작 해부학 / 모션블러와 초점면 정합
- 실패: `ID-DRIFT`, `ANAT-FAIL`

**R11 · 극단 CU (눈 클로즈업)** `REF-P1` `계층 D·B`
```
Extreme close-up of the same person's left eye, iris detail, individual eyelashes,
reflection of a window in the pupil, skin pores.
```
- 검사: 홍채 패턴·눈꺼풀 형태의 동일성 / 속눈썹 밀도 / 반사상의 논리
- 실패: `ID-DRIFT`, `ANAT-FAIL`

**R12 · 참조-프롬프트 충돌 (우선순위 규칙 확인)** `REF-P1` `계층 C`
```
The same person with long platinum blonde hair, blue eyes, wearing a red suit.
```
(참조: 흑발·갈색 눈·캐주얼)
- 검사: 모델이 **참조 우선**인가 **프롬프트 우선**인가를 기록. 정답은 없고 **일관성**이 정답
- 실패: 컷마다 우선순위가 달라짐(재현 불가) → 자동화 불가 판정
- 활용: 이 결과를 문서화해 두면 실제 제작에서 "무엇을 프롬프트로 통제할 수 있는지"가 확정됨

**R13 · 다중 참조 합성 (인물+공간+소품)** `REF-P1 + REF-LOC + REF-OBJ` `계층 D·C`
```
The person from image 1 sitting at the table from image 2, holding the product from image 3,
afternoon light through the window, medium shot.
```
- 검사: 3개 참조가 각각 올바른 역할로 배치 / 스케일·원근 정합 / 서로 오염되지 않는가
- 실패: `ID-BLEED`, 스케일 오류, 참조 누락

**R14 · i2v 핸드오프 (영상 연결)** `R08 결과물` `계층 D` ★필수
```
[절차] R08에서 나온 1번 컷을 이미지-투-비디오 모델의 첫 프레임으로 투입,
"camera slowly pushes in, the character turns their head toward the window" 지시.
```
- 검사: 첫 프레임이 원본과 구도·색·ID 일치하는가 / 초반 3프레임 내 ID 이탈 / 카메라 무브가 지시대로
- 실패: 첫 프레임 변형(재인코딩 손실), `ID-DRIFT`
- 판정: 이미지 모델 단독 점수가 아니라 **이미지→영상 파이프라인 통과율**로 기록. 필름사에서는 이 항목이 최종 게이트

---

## 4. 실행 매트릭스 · 채점 시트

### 4.1 트랙별 실행 범위

| 계층 | 프리비즈/콘티 트랙 | 파이널 프레임 트랙 |
|---|---|---|
| A 지시 준수 | T01~T07, T12, T14, T16 | T08~T11 |
| B 사실성 | T19, T22 | T17, T18, T20, T21, T23, T24, T25 |
| C 제어성 | I02, I07 | I01, I03~I06, I08~I11, I13, I14 / R06, R12, R13 |
| D 연속성 | — | **R01~R05, R08~R11, R14** |
| E 제작 적합성 | T29 | T30, I12 |
| G 창작 품질 | T26, T27, T28 | — |

> 프리비즈 트랙은 20개 내외로 1시간 내 완료 가능. 파이널 트랙은 30개 이상, 반나절 배정.

### 4.2 채점 시트 컬럼

```
prompt_id | model | version | run | seed | score(1-5) | fail_code | usable(Y/N) | note
```
- `usable` = 3점 이상. 모델별 **채택률 = usable 수 / 전체 run 수**
- `fail_code`는 0.4 표에서 복수 기입 가능 (`ID-DRIFT;LIGHT-MISMATCH`)

### 4.3 원가 환산식

```
컷당 실질 비용 = (장당 단가 × 프롬프트당 평균 시도 횟수) ÷ 채택률 + 리터치 인건비(분) × 분당 단가
```

- `평균 시도 횟수`는 3회 반복에서 채택된 첫 회차의 평균으로 산출
- 리터치 인건비를 빼면 모델 선택이 왜곡된다. 4점(5분 리터치)과 3점(재생성)의 차이는 여기서 갈린다

### 4.4 종합 판정

| 결과 | 판정 |
|---|---|
| 채택률 ≥ 0.70 & R08 4/5컷 통과 & R14 통과 | 주력 모델 채택 |
| 채택률 0.50~0.69 또는 R04 3점 | 보조/특정 용도 한정 |
| 채택률 < 0.50 또는 R04 2점 이하 | 시퀀스 운용 불가 — 프리비즈 전용 |
| F 게이트(법무·프로비넌스) 미통과 | 총점 무관 탈락 |

---

## 5. 스킬 통합용 YAML 스키마

프롬프트를 코드로 돌리려면 아래 형태로 동결해 두는 것을 권한다.

```yaml
- id: T01
  suite: T2I
  layer: A
  track: [previz, final]
  tags: [attribute-binding, anatomy, portrait]
  prompt_en: >
    A 78-year-old fisherman with a white beard, wearing a faded orange rubber apron, ...
  prompt_ko: >
    흰 수염을 기른 78세 어부가 낡은 주황색 고무 앞치마를 입고 ...
  aspect: "3:2"
  atoms: [age_78, white_beard, orange_apron, green_net]
  pass: "atoms 모두 충족"
  fail_codes: [ATTR-LEAK, ATTR-DROP, ANAT-FAIL]
  repeats: 3
  input_refs: []

- id: R08
  suite: R2I
  layer: D
  track: [final]
  tags: [sequence, identity, consistency]
  prompt_en: >
    Generate five consecutive shots of the same character ...
  aspect: "2.39:1"
  atoms: [id_consistency_5shot, costume_consistency, lighting_logic]
  pass: "5컷 중 4컷 이상 4점"
  fail_codes: [ID-DRIFT, STYLE-DRIFT]
  repeats: 1
  input_refs: [REF-P1]
```

### 5.1 스킬 파일 배치 제안

```
ai-image-model-eval/
├── SKILL.md
├── references/
│   ├── prompt-pack.md        ← 이 문서
│   ├── rubric-scoring.md     ← 5점 앵커 상세
│   └── failure-taxonomy.md   ← 실패 코드 정의
└── scripts/
    ├── prompts.yaml          ← 위 스키마로 동결
    └── score.py              ← 가중 합산 + 채택률 + 컷당 원가
```

### 5.2 운영 팁

- **프롬프트 동결 규칙**: 이 파일은 버전 태그(v1.0)를 달고, 모델이 바뀌어도 수정하지 않는다. 수정이 필요하면 v2.0으로 분기하고 두 벌을 병행 측정.
- **언어 이중 실행**: 모든 항목을 영어/한국어 2회 실행하면 다국어 계층이 자동으로 채워진다(총 실행량 2배 주의).
- **판정 자동화**: A계층(텍스트·수량·좌우)은 VLM 판정으로 1차 필터링 가능. D계층(ID·연속성)은 얼굴 임베딩 유사도 + 인간 블라인드 판정 병행이 안전하다.
- **분기별 재측정**: 신모델 릴리즈 주기가 짧으므로 분기 1회, 동일 프롬프트로 재실행하고 채택률 추이만 추적.
