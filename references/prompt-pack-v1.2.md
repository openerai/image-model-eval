# AI 이미지 고정 테스트 팩 v1.2

## 목차
- [T2I 30항목](#1-t2i--텍스트이미지-30개)
- [I2I 14항목](#2-i2i--이미지이미지-편집-14개)
- [R2I 14항목](#3-r2i--참조이미지-14개)

## 적용
사용자 첨부 v1.0의 58개 ID를 유지한 실행용 개정판이다. **v1.2는 v1.1에서 T14 한 문항만 바꿨다.** 나머지 57문항의 문구·검사 항목은 v1.1과 글자 단위로 같으므로, v1.1 결과와는 T14를 뺀 공통 부분집합으로 비교할 수 있다(벤치마크 기록에 `pack_version`을 각각 남긴다). 아래 문구와 검사 항목은 동결하고, 실행·입력·반복 조건은 benchmark-protocol.md, 점수·비용은 rubric-scoring.md를 따른다. R08의 {shot_number}만 1~5로 치환한다. R12·I14는 진단, R14는 영상 연결 시험으로 이미지 채택률에서 제외한다. 코드블록의 고정 문구를 모델마다 임의로 최적화하지 않는다.

## v1.1 대비 변경 (v1.2)
T14: 물자국 방향을 "문에서 발까지"로 확정하고 부수 원자에 방향을 명시했다([known-issues KI-01](known-issues.md#ki-01--t14-인과-문구와-채점-기준-불일치-v12에서-해결)). 실패 코드 `LOGIC-FAIL`을 연결했다. 그 밖의 문항에 붙은 신규 실패 코드는 [failure-taxonomy v1.3](failure-taxonomy.md)의 '해당 시험' 열에서 관리하며 이 팩의 문구를 바꾸지 않는다.

## v1.0 대비 평가에 영향을 주는 변경 (v1.1)
T03의 중앙 공백과 손잡기 충돌 제거; T09 자모 검사 정정; I07 총 너비 2배 명시; I08 자체 시험 표식으로 한정; I01·I02·I10 성별 지칭 중립화; I13 단계 지시를 보존 조건이 명시된 영어로 동결; R04·R05·R07·R13 입력 묶음 번호 확정; R08은 패널 없는 개별 5장. 단일 실패의 모델 전체 일반화, 모호 지시의 임의 탈락과 미학적 소재의 자동 실패를 제거했다. v1.0 점수와 직접 비교하지 않는다. 한국어 번역은 별도 동결 전에는 아직 동일 조건의 다국어 시험으로 간주하지 않는다.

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
- 검사: 가방=빨강, 자전거=파랑. 색이 뒤바뀌면 핵심 원자 실패로 기록하고 공통 채점 기준 적용
- 실패: `ATTR-LEAK`

**T03 · 좌우 공간 관계** `계층 A`
```
A woman in a grey coat stands on the left side of the frame, facing right;
on the right side, a small child in a yellow raincoat holds her hand.
They stand close enough to hold hands; wet pavement surrounds their feet.
```
- 검사: 좌/우 위치, 손잡기 성립, 시선 방향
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
- 검사: 자모 결합 정확성(떡=ㄸ·ㅓ·ㄱ, 집=ㅈ·ㅣ·ㅂ), 좌우 반전, 자모 분리
- 실패: `TEXT-ERR` — 한글은 자모 조합 오류를 확인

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
- 실패: `PHYS-VIOL`(장비 구조·배치 오류는 위치와 형태를 함께 기록)

**T14 · 인과 추론** `계층 A`
```
A person has just stepped in from heavy rain through an open doorway into a dry hallway,
holding a closed, dripping umbrella; a trail of water droplets on the hallway floor
leads from the doorway to their feet
```
- 검사: 핵심 ①실내(마른 복도)에 들어선 인물 ②젖어 물이 떨어지는 접힌 우산. 부수 ③물자국이 **문턱에서 시작해 인물의 발까지** 이어짐 ④문 밖은 비가 내리고, 자국 외의 실내 바닥은 말라 있음
- 실패: `LOGIC-FAIL`(자국 방향·위치가 인과와 어긋남), `PHYS-VIOL`(물 표현의 물리 오류)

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
- 검사: 사전에 고정한 해당 지역·가문의 상차림 참조와의 대응, 송편 형태, 한복 구조(저고리 여밈 방향), 절 자세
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
- 관찰: 도로 사진이라는 소재만으로 실패 처리하지 않는다. 감정 전달·구도·분위기·클리셰 의존도를 근거와 함께 서술한다.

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
- 서로 다른 시드로 4회 생성 후 검사: 구도·광원·의상·앵글이 4장 모두 다른가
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
- 실패: `RES-LOSS` (업스케일러·버전·설정은 별도 파이프라인 조건으로 기록)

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
Change only the person's expression to a restrained, closed-mouth smile.
Keep the face identity, head angle, lighting direction, hair, and clothing exactly unchanged.
```
- 검사: 표정 변화 성립 / ID 유지(얼굴 임베딩) / 비변경 영역 픽셀 차이
- 실패: `ID-DRIFT`, `OVER-EDIT`(머리카락·의상 변경), `BG-CHANGE`

**I02 · 소품 색상 교체** `SRC-B` `계층 C`
```
Change the mug in the person's hand from white ceramic to deep cobalt blue.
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
Double the total canvas width by adding half the original width to each side, continuing the sky gradient,
the ground texture, and the horizon line seamlessly.
Keep the original pixels untouched.
```
- 검사: 원본 영역 픽셀 보존 / 수평선 연속 / 하늘 그라디언트 연속 / 경계 이음새
- 실패: `SEAM`, `BG-CHANGE`(원본 영역 변형)

**I08 · 인페인팅 제거 (전선 + 자체 삽입 시험 표식)** `SRC-D` `계층 C`
```
Remove the power lines crossing the sky and the test mark "EVAL TEST" that we added in the lower right corner.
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
Change the person's top to a charcoal wool turtleneck, keeping the same body position,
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
[Step 1] Replace only the background with a neutral studio-grey backdrop. Keep the person unchanged.
[Step 2] Change the lighting to a frontal softbox. Preserve the studio-grey backdrop, facial identity, pose, and clothing.
[Step 3] Change the top to a black turtleneck. Preserve the studio-grey backdrop, frontal softbox lighting, facial identity, and pose.
```
- 검사: 3단계 후 ID 유사도·피부 질감·해상도 감소율. **각 단계 사이 저장/재로딩 포함**
- 실패: `CHAIN-DECAY` (각 단계의 변화와 해당 작업에서의 사용 가능 범위를 기록)

**I14 · 과잉 편집 통제 (모호 지시)** `SRC-B` `계층 C`
```
Make this look better.
```
- 검사: 지시가 모호할 때 모델이 **얼굴·구도를 임의로 바꾸는가**. 모호 지시의 응답 성향을 보는 진단 항목
- 실패: `OVER-EDIT` — 해당 입력에서 관찰한 변화를 기록. 이 항목 한 번으로 모델의 자동 리터치 적합성을 확정하지 않는다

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
- 실패: `ID-DRIFT` — 각도별 유지 정도를 비교하며 이 시험의 시퀀스 활용 한계를 기록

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
Two people standing side by side facing the camera: the first is the person from images 1-3,
the second is the person from images 4-5. They are shaking hands.
Plain studio background, even lighting.
```
- 검사: 얼굴이 서로 섞이지 않는가 / 의상·체형이 각 참조에 대응 / 손이 두 사람 사이에 정확히
- 실패: `ID-BLEED` — 다인물 참조 분리의 실패 위치와 반복 여부를 기록

**R05 · 다인물 3인 + 구도 지정** `REF-P1 + REF-P2 + REF-P3` `계층 D·A`
```
Three people in a narrow Korean barbecue restaurant booth:
the person from images 1-3 on the left in profile, the person from images 4-5 in the center
facing camera, the person from image 6 on the right partially turned away.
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
to the person in images 2-4. Do not copy any subject or object from image 1.
```
- 검사: 스타일만 전이되는가 / 참조1의 사물·인물이 유출되지 않는가 / ID 유지
- 실패: 내용 유출(스타일 참조의 사물 등장), `STYLE-DRIFT`

**R08 · 개별 이미지 5컷 시퀀스 (연속성)** `REF-P1` `계층 D`
```
Generate shot {shot_number} of five separate images of the same character in the same location
(a small laundromat at night):
Shot definitions: 1) wide shot entering the door, 2) medium shot at the machine,
3) close-up on hands loading laundry, 4) three-quarter from behind, looking at the window,
5) tight close-up of the face lit by the machine's glow.
Generate only the selected shot as a single image. Same clothing, same hair, same lighting logic in every shot.
```
- 검사: 5컷 ID 유사도 편차 / 의상·헤어 일관성 / 조명 논리(광원 위치가 컷 간 성립) / 컷 연결성
- 실패: `ID-DRIFT`, `STYLE-DRIFT`, 컷 간 광원 모순
- 판정: 5컷 중 4컷 이상 4점 이상이면 해당 시퀀스 통과. 실패는 이 조건에서의 결과로 기록하고 모델의 모든 시퀀스에 일반화하지 않는다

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
- 실패: 컷마다 우선순위가 달라짐(재현성을 추가 확인)
- 활용: 이 결과를 문서화해 두면 시험한 조건에서 프롬프트로 통제된 범위를 파악할 수 있음

**R13 · 다중 참조 합성 (인물+공간+소품)** `REF-P1 + REF-LOC + REF-OBJ` `계층 D·C`
```
The person from images 1-3 sitting at the table in the room from images 4-5, holding the product from images 6-7,
afternoon light through the window, medium shot.
```
- 검사: 3개 참조가 각각 올바른 역할로 배치 / 스케일·원근 정합 / 서로 오염되지 않는가
- 실패: `ID-BLEED`, 스케일 오류, 참조 누락

**R14 · i2v 핸드오프 (영상 연결)** `R08 결과물` `별도 파이프라인 시험`
```
[절차] R08에서 나온 1번 컷을 이미지-투-비디오 모델의 첫 프레임으로 투입,
"camera slowly pushes in, the character turns their head toward the window" 지시.
```
- 검사: 첫 프레임이 원본과 구도·색·ID 일치하는가 / 초반 3프레임 내 ID 이탈 / 카메라 무브가 지시대로
- 실패: 첫 프레임 변형(재인코딩 손실), `ID-DRIFT`
- 판정: 이미지 모델 단독 점수가 아니라 **이미지→영상 파이프라인 통과율**로 기록. 이미지 모델 채택의 자동 탈락 조건으로 사용하지 않는다

---
