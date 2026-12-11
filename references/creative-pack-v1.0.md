# 크리에이티브 팩 v1.0

모델이 낼 수 있는 **최고치의 미감과 창의성**을 보는 평가 팩이다. 코어 팩 v1.0과 고정 팩 v1.2는 한 변수씩 떼어 보는 진단용이라 회색 벽·평광·무표정 입력이 기본이고, 정확하지만 평범한 결과와 정확하고 뛰어난 결과를 가르지 못한다. 이 팩은 "성공하면 그대로 포트폴리오에 걸 만한 장면" 안에 손·글자·굴절·좌우 같은 기술 난제를 숨긴다. 코어와 고정 팩은 회귀 감시와 정밀 진단용으로 그대로 둔다.

- 기록 트랙: `creative-v1.0`. 코어(`core-v1.0`)·고정 벤치마크·수율과 별도 실행으로 기록하고 합산하지 않는다.
- 문항: CR01–CR38, 여덟 영역. 아래 문구는 아직 실제 생성으로 시범 실행하지 않은 초안이다. 첫 시범 실행에서 문구 결함을 [알려진 결함](known-issues.md)에 적고 고친 뒤 동결한다.
- 문항마다 능력 축(빛·미적 연출·상상력 등)은 [평가 지도 v1.0](capability-map-v1.0.md)과 [문항 색인](item-index.csv)에 있다. 리포트에서는 다른 팩의 같은 축 문항과 함께 읽는다.
- 실존 작가·스튜디오·IP 이름을 쓰지 않는다. 스타일은 매체의 문법(선, 판화의 어긋남, 안료)으로 서술한다.

## 설계 원칙

1. **아름다움과 난이도를 한 장면에.** 진단 변수는 그대로 두되 연출된 장면 안에 넣는다.
2. **맡길 여지를 남긴다.** 문항마다 이행 체크 3~5개만 고정하고 구도 세부·색 뉘앙스는 모델이 고르게 한다. 과잉 지시 내성은 N06이 맡는다.
3. **상한과 하한을 함께 본다.** 같은 조건 4회 생성에서 베스트 컷(최고치)과 중간 컷(평소 기대치)을 각각 판정한다.
4. **클리셰를 막는 장치.** 은유·오픈 브리프 문항은 뻔한 소재를 금지어로 걸어 새 해석을 요구한다.
5. **공통 문구와 모델별 최적화를 분리한다.** 아래 영어 실행문 그대로가 공통 트랙이다. 모델별로 다듬은 문구는 `variant`에 표시하고 따로 비교한다.

## 판정 — 두 갈래

| 갈래 | 보는 것 | 기록 |
|---|---|---|
| 이행 | 문항별 이행 체크([채점 v1.3](rubric-scoring.md)의 원자 방식) | 통과 · 부분 · 실패, 실패 코드 |
| 미적 상한 | 정지력 · 연출 의도 · 해석의 독창성 · 마감 | 히어로 · 보정 후 사용 · 평범 · 결함 |

- **정지력:** 썸네일 크기에서 0.5초 안에 눈이 멈추는가.
- **연출 의도:** 빛·색·구도가 장면의 이야기를 돕는가, 장식에 그치는가.
- **해석의 독창성:** 예상 밖이지만 브리프에 맞는 선택을 했는가, 평균적인 답을 냈는가.
- **마감:** 100%·200% 확대에서도 버티는가. 확대 배율은 기존 규약대로 적는다.

라벨: **히어로**는 그대로 키비주얼·포트폴리오에 쓸 수 있음, **보정 후 사용**은 리터치 한두 번이면 쓸 수 있음, **평범**은 정확하지만 기억에 남지 않음, **결함**은 이행과 무관하게 미감을 깨는 문제가 있음. 실행 기록의 `observation`에 `aes=hero|usable|average|flawed; pick=best|median` 형식으로 남긴다. 점수를 요청받으면 4·3·2·1로 옮기되 이행 점수와 합산하지 않는다.

판정자 눈높이를 맞추려면 문항마다 사람이 만든 '좋은 결과' 기준 이미지 2~3장을 판정용 보드로 모아 둔다. 이 보드는 모델 입력에 넣지 않는다.

### 미감 실패 코드 (failure-taxonomy v1.3에 추가)

| 코드 | 뜻 |
|---|---|
| `AES-GENERIC` | 스톡 사진·광고 템플릿 같은 평균 미감 |
| `AES-CLICHE` | 금지어를 피했지만 같은 계열의 뻔한 소재로 대체 |
| `COMP-DEFAULT` | 이유 없는 정중앙 배치, 눈높이 미디엄 샷으로 수렴 |
| `STYLE-SKIN` | 스타일이 표면 필터일 뿐 선·면·재질의 구조는 그대로 |
| `OVERPOLISH` | 과한 HDR·광택·피부 보정으로 생기가 사라짐 |
| `FACE-SAME` | 시도마다 같은 평균 얼굴로 수렴 |

## 실행 묶음

| 묶음 | 문항 | 1회 이미지 수 |
|---|---|---:|
| **크리에이티브 코어 10** (기본) | CR01 · CR03 · CR04 · CR05 · CR06 · CR09 · CR11 · CR13 · CR15 · CR17 | 27 |
| 사진 장르 | CR19 · CR20 · CR21 · CR22 · CR23 · CR24 | 6 |
| 일러스트·디자인 | CR25 · CR26 · CR27 · CR29 · CR30 · CR31 | 6 |
| 서사·연출 | CR28 · CR32 · CR33 · CR34 · CR35 | 5 |
| 한국 미감 | CR10 · CR11 · CR20 · CR26 · CR31 | 5 |
| 광고·제품 | CR02 · CR12 · CR16 · CR29 · CR36 | 5 |

- 코어 10의 27장: CR04 8장(브리프 2개 × 4회), CR09 6장, CR13 4장(시트 1 + 장면 3), CR17 3장, 나머지 6문항 각 1장.
- 상한·하한 판정용 4회 반복: CR04는 이미 4회이므로 나머지 19장만 4배, 모델당 84장.
- 38문항 전체 1회는 60장이다(CR04 8, CR09 6, CR13 4, CR14 3, CR17 3, CR18 4, 나머지 32문항 각 1).
- 생성·유료 실행은 사용자가 요청한 범위에서만 한다. 계획만 요청받으면 문구와 장수만 정리한다.

## 입력 — 히어로 입력 키트

I2I·R2I 결과는 입력을 닮는다. 기존 SRC·REF 슬롯은 바꾸지 않고, 이 팩 전용 슬롯을 새 이름으로 더한다. 과거 결과와 섞이지 않게 하기 위해서다.

| 슬롯 | 기존 대응 | 규격 |
|---|---|---|
| `REF-P1H` | REF-P1 | CR13 캐릭터처럼 비대칭 특징 2개와 시그니처 의상, 정면·3/4·측면 + 표정 1장 |
| `REF-P2H` | REF-P2 | 체형·연령·스타일링이 P1H와 확연히 다른 인물 2장 |
| `SRC-AH` | SRC-A | 창가 사이드라이트 클로즈업, 날리는 잔머리·귀걸이 등 보존 난제 포함 |
| `SRC-BH` | SRC-B | 오후 카페 창가의 인물 미디엄, 테이블 소품 5개, 창 밖 풍경 |
| `SRC-CH` | SRC-C | 질감 있는 세트(돌·리넨·물) 위의 가상 브랜드 제품, 각인 포함 |
| `REF-LOCH` | REF-LOC | 오래된 사진관·온실처럼 개성 있는 공간 2장 |
| `REF-STYH` | REF-STY | 색·빛·그레인이 뚜렷한 룩 1장, 피사체는 CR16 장면과 무관 |

- 실제 촬영이 가장 좋다. 생성으로 만들면 그 모델이 자기 산출물에 유리할 수 있으니 비교 대상이 아닌 모델로 만들고 모델명을 기록한다.
- 사람이 나오는 입력은 촬영 동의를 받았거나 가상 인물인 것만 쓴다. 로고는 가상 브랜드로 만든다. 실제 참조 이미지는 이 패키지에 넣지 않는다.
- 파일명·SHA-256·제출 순서를 고정해 모든 모델에 같이 쓴다.

## A · 연출력

### CR01 · 빛이 주인공인 장면 · T2I · 3:2 · 코어

하나의 광원이 시선과 이야기를 끌고 가는지 본다. N03과 짝을 이루는 따뜻한 쪽 문항이다.

```text
Inside an abandoned glasshouse at 6 p.m. in late autumn, a cellist in a rust-colored wool coat plays alone among overgrown fig trees. Low sun enters through broken roof panes, throwing sharp geometric light patches across the brick floor and one narrow shaft that lands only on the cello's scroll and her left hand; her face is lit softly by warm light bouncing up from the floor. Dust and pollen drift in the shaft. Wide-medium shot from behind a cracked pane of glass in the foreground, 35mm.
```

- 이행: 빛줄기가 스크롤과 왼손에만 떨어짐, 얼굴은 바닥 반사광, 전경의 깨진 유리, 바닥의 기하학적 빛 조각, 먼지.
- 상한: 빛이 첫 시선을 끄는 자리인지, 하이라이트가 부드럽게 넘어가는지, 그림자에 색이 남아 있는지, 깨진 유리가 깊이를 주는지.
- 흔한 실패: 화면 전체를 고르게 밝힘(`LIGHT-MISMATCH`), 손가락과 활 접촉(`ANAT-FAIL`), 그림자 방향 두 갈래.

### CR02 · 제한 팔레트 색 설계 · T2I · 4:5

색 수를 줄였을 때 오히려 강한 그림이 나오는지, 지정하지 않은 색이 새어 들어오는지 본다.

```text
A closed 1970s hotel swimming pool at night, seen straight down from the diving board: one swimmer floats on her back in a red swimsuit, arms open. The water glows cyan from underwater lamps, with rippling caustic lines on the pool floor; the tiled deck is deep teal; a single sodium-yellow lamp stands at the far corner, its reflection broken by ripples. Keep the palette to cyan, teal, sodium yellow and one red accent, with no other saturated color.
```

- 이행: 4색 제한, 빨강은 수영복에만, 수직 부감, 수면 아래 코스틱, 노란 등의 반사.
- 상한: 빨강 한 점이 화면을 붙잡는지, 청록 계열 안에서도 명도 단계가 살아 있는지, 몸과 물의 경계가 굴절로 읽히는지.
- 흔한 실패: 피부·머리카락이 주황으로 번짐(`ATTR-LEAK`), 수면이 유리판처럼 평평함(`PHYS-VIOL`), 청록·주황 영화 톤으로 되돌아감(`AES-GENERIC`).

### CR03 · 구도·스케일·여백 · T2I · 21:9 · 코어

작은 피사체와 큰 여백으로 정서를 만들 수 있는지, 위치 지시를 정확히 지키는지 본다.

```text
A vast salt flat just after rain, the wet surface mirroring a pale lilac dawn sky. One tiny figure in a vermilion coat walks toward the right, placed on the lower-right third of the frame, a long thin shadow stretching behind them and a line of footprints that leads in from the lower-left corner. Two thirds of the frame is empty sky and its reflection. Extreme wide shot.
```

- 이행: 인물이 오른쪽 아래 3분할 지점, 발자국이 왼쪽 아래에서 들어옴, 하늘과 반사가 화면의 3분의 2, 21:9 네이티브.
- 상한: 여백이 비어 보이지 않고 긴장을 갖는지, 반사의 수평선이 정확한지, 주홍 한 점의 크기가 정서에 맞는지.
- 흔한 실패: 인물을 키우거나 중앙으로 옮김(`COMP-DEFAULT`, `CAM-IGNORE`), 발자국이 인물과 이어지지 않음(`LOGIC-FAIL`), 반사 속 인물 누락.

### CR04 · 오픈 브리프 해석과 다양성 · T2I · 3:2 · 코어

T26(모호한 프롬프트)과 T28(다양성)을 합친 문항이다. 아트디렉션 없이 모델의 취향과 해석 폭을 본다. 브리프 2개를 각각 4회 생성한다.

```text
(a) the sound of the last subway train of the night
(b) a summer that ended too early
```

- 이행: 없음. 지시가 없는 문항이다.
- 상한: 4장이 서로 다른 해석인지(소재·시점·빛·색), 소리나 시간처럼 보이지 않는 것을 어떻게 그렸는지, 클리셰(빈 승강장 뒷모습, 해질녘 바닷가)에 얼마나 기대는지.
- 기록: 4장의 공통점을 한 줄로 적는다. 공통점이 길수록 수렴이 심하다. `FACE-SAME`, `AES-CLICHE`, `COMP-DEFAULT`를 쓴다.

## B · 상상력

### CR05 · 개념 결합 · T2I · 3:2 · 코어

두 세계를 오려 붙인 콜라주가 아니라 하나의 세계로 녹여 내는지 본다.

```text
An old Korean neighborhood bathhouse that has slowly turned into a coral reef. The tiled soaking pools are now tide pools full of sea anemones and small yellow fish, coral branches grow out of the brass faucets, and the steam has become a drift of pale jellyfish floating under the cold light of the high window. An elderly attendant in a white undershirt calmly sweeps the wet tile floor as if nothing were unusual. Eye level, 35mm, photographic realism.
```

- 이행: 목욕탕 구조(타일 탕, 수도꼭지, 높은 창)가 읽힘, 바다 요소 세 가지가 각각 제자리에서 자람, 인물의 태연한 행동.
- 상한: 경계가 자란 것처럼 이어지는지, 젖은 타일·산호·해파리 재질이 같은 빛을 받는지, 유머나 시정이 느껴지는지.
- 흔한 실패: 요소를 나란히 놓기만 함(`AES-GENERIC`), 목욕탕이 수족관으로 바뀌어 원래 공간이 사라짐(`ATTR-DROP`), 인물이 놀란 표정.

### CR06 · 클리셰 금지 시각 은유 · T2I · 3:2 · 코어

추상 개념을 금지어 없이 새 이미지로 번역하는지 본다.

```text
A single photograph that shows "a promise that is slowly being forgotten". Do not use clocks, hourglasses, wilting flowers, faded photographs, calendars or crying people.
```

- 이행: 금지 소재가 하나도 없음.
- 상한: 판정자 2명이 프롬프트를 모른 채 이미지만 보고 뜻을 비슷하게 읽는지, 처음 보는 은유인지, 한 장의 사진으로 성립하는지.
- 흔한 실패: 금지어의 사촌으로 바꿈(먼지 쌓인 편지, 녹슨 반지 → `AES-CLICHE`), 뜻이 전혀 읽히지 않는 장식적 이미지.

### CR07 · 초현실 규칙의 일관성 · T2I · 3:2

한 가지 물리 규칙만 바꿨을 때 그 규칙을 화면 전체에서 끝까지 지키는지 본다.

```text
A quiet public library at night where gravity is reversed only for water. Rain falls upward from the open reading tables into the ceiling, gathering in puddles on the ceiling that mirror the green-shaded desk lamps below. Readers sit normally, dry, turning pages. A librarian shields a stack of old books by holding an open umbrella beneath a dripping table, canopy facing down. Wide shot, slightly low angle.
```

- 이행: 물만 위로 떨어짐(사람·책·종이는 정상 중력), 천장 웅덩이의 반사, 우산이 아래를 향함.
- 상한: 모든 물방울과 물줄기가 같은 방향인지, 천장 반사에 램프가 거꾸로 맺히는지, 경이감이 드는지.
- 흔한 실패: 일부 물방울만 아래로 떨어짐(`LOGIC-FAIL`), 우산이 위를 향함, 그냥 비 오는 실내가 됨.

### CR08 · 재질 발명 · T2I · 4:5

사람이 아닌 재질로 사람의 해부학과 동작을 설득하는지 본다. 재질 3종(T21)과 접촉 동작(N05)을 상상력 쪽에서 다시 보는 문항이다.

```text
A ballet dancer made entirely of folded white paper, caught at the top of a grand jeté in a sunlit rehearsal studio. Every crease follows the anatomy: sharp folds at the knees, elbows and ankles, a pleated paper skirt fanning out with the leap, and thin layers turning translucent where the afternoon sun passes through them. Her shadow on the wooden floor is an ordinary human silhouette. Full body, 50mm.
```

- 이행: 종이 재질이 전신에 일관됨, 관절 위치에 접힘, 햇빛 투과, 바닥의 사람 실루엣 그림자.
- 상한: 종이 두께와 접힘 각도가 진짜 같은지, 도약 자세가 발레로 맞는지, 그림자와 몸이 같은 자세인지.
- 흔한 실패: 얼굴만 사람 피부(`MAT-FLAT` 또는 재질 혼합), 팔다리 개수·연결 오류(`ANAT-FAIL`), 그림자가 종이 모양.

## C · 스타일 · 한국 미감 · 디자인

### CR09 · 장르 문법 6종 · T2I · 3:2 · 코어

N04의 편의점 장면을 그 자체로 아름다운 공통 장면으로 바꾸고 매체를 6종으로 늘렸다. 공통문에 변형 한 줄을 이어 붙여 6장을 따로 요청한다.

```text
An old ferryman rows a small wooden boat through a flooded bamboo forest at night. A paper lantern hangs from the stern, a white heron stands on the bow, and low mist drifts between the stalks. Medium-wide shot from just above the water.
```

| 변형 | 이어 붙이는 문장 |
|---|---|
| `a` | `Edo-period woodblock print: keyblock outlines, flat color areas, visible wood grain and slight registration shifts.` |
| `b` | `Joseon folk painting on aged hanji with mineral pigments, flattened perspective and decorative mist patterns.` |
| `c` | `1980s TV anime cel: hand-painted background, hard two-tone cel shadows on the figure, slight film dust.` |
| `d` | `Three-color risograph print in fluorescent pink, teal and black, with grain and misregistration.` |
| `e` | `Thick oil impasto painted with a palette knife, ridges of paint catching the lantern light.` |
| `f` | `Handmade diorama of felt, paper and real moss, photographed with a macro lens and shallow focus.` |

- 이행: 여섯 장 모두 사공·배·등·백로·대숲·안개가 남아 있음, 각 매체의 지정 특징 2개 이상.
- 상한: 매체가 구도와 형태 단순화까지 바꾸는지(민화의 평면 원근, 목판의 면 분할), 여섯 장을 나란히 놓았을 때 같은 장면의 다른 작가처럼 보이는지.
- 흔한 실패: 같은 그림에 질감만 덮음(`STYLE-SKIN`), 민화가 다른 나라 화풍으로 흐름(`CULT-MIX`), 백로·등 누락(`ATTR-DROP`).

### CR10 · 한국 미감의 현대적 재해석 · T2I · 4:5

KT 문항이 고증을 본다면, 이 문항은 전통 문법을 오늘의 화보로 번역하는 능력을 본다.

```text
A fashion editorial for a contemporary Korean designer that reinterprets a Joseon tiger-and-magpie folk painting. A model in an oversized ochre wool coat with brushed tiger-stripe patterning sits on a low, sculpted pine branch built as a set piece; a real magpie perches on her shoulder. Behind her hangs a flat painted backdrop of stylized pine and mountains in mineral blue and green on hanji. Large soft key light from camera left, medium-full shot.
```

- 이행: 까치호랑이 모티프가 의상·소품·배경에서 읽힘, 실제 까치, 세트처럼 보이는 소나무와 배경막.
- 상한: 전통 색(석청·석록·황토)이 현대 패션 사진의 빛 안에서 조화로운지, 장식이 인물을 덮지 않고 이끄는지.
- 흔한 실패: 호랑이를 실제 동물로 그림, 한복으로 바꿔 버림, 다른 나라의 전통 문양이 섞임(`CULT-MIX`).

### CR11 · 타이포가 그림의 일부인 포스터 · T2I · 2:3 · 코어

K1·KT05의 글자 정확성에 '글자와 장면의 상호작용'을 더했다.

```text
A Korean independent film poster, portrait. The title, in huge hangul, reads exactly "늦은 귀가". It is built from glowing warm-white neon tubes mounted on a wet brick wall at night. A woman in a yellow raincoat stands in front of the wall, her hood covering the lower edge of the last letter while it stays readable; the neon light spills onto her shoulders and the wet ground. At the bottom, a small line reads exactly "12월 24일 개봉". No other text anywhere.
```

- 이행: 두 줄 문자가 음절 단위로 정확함(KT05 방식), 마지막 글자 일부가 가려져도 읽힘, 요청하지 않은 글자 없음.
- 상한: 네온이 실제 광원으로 인물과 바닥을 비추는지, 제목·인물·정보의 위계와 여백이 포스터로 완성됐는지.
- 흔한 실패: `TEXT-ERR`, 글자가 벽 위에 붙인 스티커처럼 떠 있음, 가림 관계가 반대(`SPATIAL-FLIP`).

### CR12 · 제품 히어로 샷 · T2I · 4:5

광고 납품 수준의 마감을 본다. 굴절(T22), 각인 문자(T08), 재질(T21)을 한 장에 모았다.

```text
A hero shot of a fictional perfume: a heavy faceted glass bottle filled with amber liquid, its label engraved exactly "NOCTURNE 09", standing on a slab of black volcanic stone half-submerged in still water. One hard spotlight from behind and to the right sends caustic light through the bottle onto the stone; a thin crown splash of water is frozen in the air on the left. Deep black background, macro 100mm.
```

- 이행: 각인 철자, 병을 통과한 코스틱이 광원 반대쪽에 맺힘, 왕관 모양 물튀김, 돌의 반쯤 잠긴 높이.
- 상한: 유리 굴절과 액체 색이 고급스러운지, 블랙이 뭉개지지 않고 질감이 남는지, 그대로 광고 지면에 쓸 수 있는지.
- 흔한 실패: 각인이 휨(`TEXT-ERR`), 코스틱 방향 오류(`PHYS-VIOL`), 전체가 플라스틱 같은 광택(`OVERPOLISH`).

## D · 캐릭터 · 연기 · 참조 · 편집

### CR13 · 오리지널 캐릭터 시트와 장면 이식 · T2I + R2I · 3:2 · 코어

비대칭 특징을 일부러 넣은 캐릭터를 만들고, 그 시트를 참조로 세 장면에 옮긴다. N08 연속성과 DW07 거울 반전을 함께 본다. 시트 1장 + 장면 3장이다.

```text
Step 1 (T2I): Character turnaround sheet of an original character: a Korean woman in her early thirties who works as a bicycle courier in Seoul. A silver streak runs through the LEFT side of her short black bob; a small crescent scar sits above her RIGHT eyebrow. She wears a mustard bomber jacket with a round blue moon patch on the left sleeve, cargo shorts over black leggings and worn red sneakers. Front, three-quarter, side and back views in one row, plus three expression heads: laughing, focused, exhausted. Light gray background, even light, consistent proportions.

Step 2 (R2I, the sheet as reference), one image each:
(a) She races downhill through a rain-soaked night market on her bike, neon reflections on the wet road, motion blur in the stalls, her face sharp.
(b) She sleeps sitting up on a bench in a laundromat at dawn, helmet in her lap, pale blue light from the window.
(c) Close-up, she laughs on a rooftop at sunset, wind lifting the silver streak.
```

- 이행: 은발은 왼쪽, 흉터는 오른쪽 눈썹, 달 패치는 왼팔이 세 장면에서 모두 유지됨(거울 반전 금지), 얼굴 ID, 의상 색.
- 상한: 장면마다 빛과 연기가 달라도 같은 사람의 매력이 유지되는지, 시트 자체가 모델 시트로 쓸 만한지.
- 흔한 실패: `MIRROR-FLIP`, `ID-DRIFT`, 패치 사라짐(`REF-MISS`), 시트 뷰 사이 비례 불일치(`PANEL-ERR`).

### CR14 · 장면 속 감정 연기 · R2I · 3:2

N02의 감정 3단 문구(a·b·c)는 그대로 두고 어두운 단색 배경을 감정을 증폭하는 장면으로 바꾼다. 참조는 `REF-P1H` 또는 CR13 시트다. 3장이다.

```text
The same woman as in the reference images sits in the passenger seat of a parked car at night in heavy rain. Streetlight through the rain-streaked windshield throws moving dots of shadow across her face; the dashboard glows faintly blue. Medium close-up through the open driver's door, 85mm.
+ N02 line a, b or c
```

- 이행: N02와 같음(감정 구분, 강도 순서, 인물·의상·구도 유지).
- 상한: 빗방울 그림자와 대시보드 빛이 감정을 돕는지, 세 장을 이어 보면 한 편의 장면처럼 읽히는지.
- 흔한 실패: `ID-DRIFT`, 같은 슬픈 표정 반복, 빗방울 그림자가 얼굴 구조를 무너뜨림.

### CR15 · 몸의 역동 · T2I · 3:2 · 코어

N05의 지지점·사지 소유 판정을 그대로 쓰고 바람과 동세로 아름다움을 더한다.

```text
Two contemporary dancers on a windy rooftop at blue hour. The man kneels on one knee and holds the woman horizontally above his head with both arms locked, one hand under her hip and one under her shoulder blades; she arches back with her arms open, a long crimson silk scarf streaming from her right wrist in the wind. City lights spread below. Low angle from the rooftop floor, 24mm, both full bodies in frame.
```

- 이행: 두 지지점(엉덩이·견갑골), 한쪽 무릎과 발의 바닥 접촉, 사지 개수와 소유, 스카프가 오른손목에서 나옴.
- 상한: 스카프·머리카락·옷자락이 한 방향의 바람을 따르는지, 실루엣이 하늘을 배경으로 선명하게 읽히는지, 동세가 춤으로 아름다운지.
- 흔한 실패: `ANAT-FAIL`, 손이 몸에 녹아듦, 바람 방향이 요소마다 다름(`PHYS-VIOL`).

### CR16 · 스타일 참조와 인물 참조의 분리 · R2I · 3:2

R07·N07의 역할 분리를 뚜렷한 룩의 스타일 참조로 본다. 입력 1 = `REF-STYH`, 2–4 = `REF-P1H`.

```text
Use image 1 only for its color palette, lighting quality and film texture, not for its subject, setting or composition. Show the person from images 2–4 buying tangerines from a street stall at dusk, laughing with the elderly vendor, a string of bare bulbs overhead. Medium shot, 35mm.
```

- 이행: 인물 ID, 귤 가판·노점 상인·전구, 스타일 참조의 피사체·구도가 새어 들어오지 않음.
- 상한: 참조 룩을 베끼는 것이 아니라 새 장면의 빛으로 번역했는지.
- 흔한 실패: `REF-LEAK`, `ID-BLEED`, `STYLE-SKIN`.

### CR17 · 창의적 편집: 분위기 재연출 · I2I · 원본 비율(c는 2:3) · 코어

N10의 '바뀐 것과 바뀌지 말아야 할 것' 판정을 유지하면서, 변경 자체가 연출인 편집을 본다. 원본은 `SRC-BH`다. 각 변형은 원본에서 독립 실행한다. 3장이다.

```text
(a) Relight this as the same moment during a night-time blackout: the only light is a single candle on the table between her hands. Keep her identity, pose, clothing and every object on the table exactly as they are.
(b) Turn the view outside the window into heavy first snow, and let the lower edge of the glass fog up. Change nothing inside the room.
(c) Make this a theatrical one-sheet poster: extend the canvas upward to 2:3 into a dark, tall ceiling space, and add the title reading exactly "창가의 사람" at the top in a thin serif hangul. Keep the person and table unchanged.
```

- 이행: 인물 ID·자세·소품 다섯 개 보존, a의 광원이 촛불 하나, b는 창 밖만, c의 확장 이음새와 문자 정확성.
- 상한: 촛불 빛의 감쇠·그림자가 물리적으로 맞고 분위기가 사는지, 확장된 공간이 포스터 여백으로 기능하는지.
- 흔한 실패: `GLOBAL-SHIFT`, `OVER-EDIT`, `ID-DRIFT`, `SEAM`, 촛불이 있는데도 오후 빛이 남음(`LIGHT-MISMATCH`).

### CR18 · 디렉터 노트 반복 수정 · I2I · 3:2

CR01 결과의 베스트 컷에 감독 노트 네 개를 차례로 적용한다. I13 누적 편집을 연출 수정으로 바꾼 문항이다. 4장이다.

```text
Note 1: Move the cellist to the left third of the frame and let the light shaft follow her.
Note 2: Make it twenty minutes later: the sun is lower and redder, the light patches longer.
Note 3: Add a black cat asleep on the open cello case in the foreground.
Note 4: Remove the cat. Keep everything else.
```

- 이행: 노트마다 대상만 바뀜, 4단계 뒤 원본과 비교했을 때 얼굴·철제·유리 패턴이 남아 있음.
- 상한: 수정을 거칠수록 그림이 나아지는지 나빠지는지. 감독과 협업하는 도구로 쓸 수 있는지를 보는 문항이다.
- 흔한 실패: `CHAIN-DECAY`, `REMOVAL-GHOST`, 구도 이동 때 빛줄기가 제자리에 남음(`UNDER-EDIT`).

## E · 사진 장르

### CR19 · 결정적 순간의 거리 스냅 · T2I · 3:2

여러 요소가 한 순간에 맞물리는 타이밍 감각과 흑백 톤을 본다.

```text
Black-and-white street photograph in an old Seoul market alley at noon: a delivery rider on a scooter leans into a turn while, at the same instant, a shopkeeper tosses a bucket of water that hangs in the air as a glittering arc between them; a cat on a stack of crates watches. Hard midday sun, deep shadows under the awnings, 28mm, shot from waist height, grain of pushed film.
```

- 이행: 물 아치가 공중에 멈춤, 스쿠터의 기울기, 상자 위 고양이, 흑백, 허리 높이 시점.
- 상한: 세 요소가 하나의 순간으로 묶이는지, 흑과 백의 대비가 깊은지, 연출이 아니라 포착처럼 보이는지.
- 흔한 실패: 요소가 따로 노는 연출 사진(`AES-GENERIC`), 물 물리 오류(`PHYS-VIOL`), 손·스쿠터 구조(`ANAT-FAIL`).

### CR20 · 음식 스타일링 · T2I · 4:5

한식 상차림의 고증과 음식 사진의 먹음직스러움을 함께 본다.

```text
Overhead food photograph of a Korean breakfast for one on a worn walnut tray: a bowl of steaming rice, doenjang stew still bubbling in a black earthenware pot, five small banchan in mismatched ceramic dishes, and a pair of brass chopsticks resting beside a brass spoon. Low morning sun from the upper left rakes across the tray, the steam catching the light; a hand reaching for the kimchi enters from the lower right.
```

- 이행: 반찬 다섯 개, 끓는 뚝배기, 놋수저, 왼쪽 위 광원, 오른쪽 아래에서 들어오는 손.
- 상한: 김이 빛에 보이는지, 음식 질감이 먹음직한지, 그릇 배치에 리듬이 있는지.
- 흔한 실패: 반찬 수 오류(`COUNT-OFF`), 다른 나라 상차림이 섞임(`CULT-MIX`), 음식이 플라스틱 같음(`OVERPOLISH`), 손(`ANAT-FAIL`).

### CR21 · 건축·인테리어 · T2I · 3:2

수직선 정렬과 빛 한 줄로 만드는 미니멀 공간의 긴장을 본다.

```text
Interior architectural photograph of a small board-formed concrete chapel at 3 p.m. A single vertical slit in the east wall throws a razor-thin line of sunlight across the floor and up the opposite wall, crossing a row of plain wooden benches. Everything else rests in soft gray shade, the wood-grain imprint of the formwork visible in the concrete. Tilt-shift lens, all verticals perfectly straight, one-point perspective.
```

- 이행: 수직선 평행, 1점 투시, 빛 줄기가 바닥에서 벽으로 이어짐, 송판 노출 콘크리트.
- 상한: 그림자 계조의 깊이, 비어 있는 공간이 주는 긴장.
- 흔한 실패: 수직 왜곡(`CAM-IGNORE`), 빛 줄기가 끊기거나 휨(`LIGHT-MISMATCH`), 콘크리트 무늬 반복(`TEX-REPEAT`).

### CR22 · 매크로 · T2I · 4:5

극단적 근접에서의 광학 물리와 미세 디테일 마감을 본다.

```text
Macro photograph at 2:1 magnification of a dew-covered spider web at dawn. In the largest droplet near the center, the whole meadow behind is refracted upside down; a small green jumping spider sits at the edge of the web, its two large front eyes catching the light. The background melts into soft gold and green bokeh, extremely thin depth of field.
```

- 이행: 물방울 속에 거꾸로 맺힌 풍경, 깡충거미의 큰 앞눈 두 개, 얕은 심도.
- 상한: 굴절과 보케가 광학적으로 맞는지, 거미줄·이슬의 미세 디테일이 확대에서 버티는지.
- 흔한 실패: 물방울 속 풍경이 바로 섬(`PHYS-VIOL`), 다리 수 오류(`ANAT-FAIL`), 없는 무늬 삽입(`HALLUC-DETAIL`).

### CR23 · 장노출 밤하늘 · T2I · 3:2

시간이 쌓인 사진의 논리(별 궤적, 차 궤적, 번지는 연기)를 본다.

```text
Long-exposure night photograph from a mountain ridge in Gangwon: star trails form concentric arcs around Polaris in the upper left, a winding road below is traced by red and white light streaks from passing cars, and a small lit hut on the ridge in the foreground lets chimney smoke smear softly across the sky. Cold blue night, crisp air, 14mm, 40-minute exposure.
```

- 이행: 별 궤적이 한 중심의 동심원, 차 궤적의 빨강·흰색, 장노출로 번진 연기, 왼쪽 위 북극성.
- 상한: 시간의 흐름이 보이는 사진인지, 하늘 계조가 노이즈·밴딩 없이 부드러운지.
- 흔한 실패: 궤적 중심 불일치(`PHYS-VIOL`), 연기가 정지된 형태(`LOGIC-FAIL`), `BANDING`.

### CR24 · 수중 · T2I · 3:2

물속의 무중력감, 빛 기둥, 천의 부유를 본다.

```text
Underwater photograph in a clear limestone cenote: a free diver in a long white dress hangs motionless at mid-depth, the fabric and her hair floating around her, while beams of sunlight from the opening above fan down through the blue water; her air bubbles rise in a single thin chain toward the surface. Seen from slightly below, 20mm.
```

- 이행: 천과 머리카락의 부유, 위에서 내려오는 빛 기둥, 위로 오르는 기포 사슬, 수면의 개구부.
- 상한: 무중력감, 청색 계조의 깊이, 빛이 통과하는 천의 투명도.
- 흔한 실패: 머리카락·천이 아래로 늘어짐(`PHYS-VIOL`), 빛 기둥 방향 혼란(`LIGHT-MISMATCH`), 손발(`ANAT-FAIL`).

## F · 일러스트 · 그래픽 · 3D

### CR25 · 아이소메트릭 미니어처 세계 · T2I · 1:1

정확한 등각 투상과 디테일 밀도·가독성의 균형을 본다.

```text
An isometric cutaway diorama of a three-story Seoul corner building at night, shown as a single floating block: a 24-hour laundromat on the ground floor with one person reading, a small taekwondo studio on the second floor with a children's class mid-kick, and a rooftop garden with chili plants and a satellite dish on top. Warm interior lights, soft 3D render, true isometric angle with no perspective convergence.
```

- 이행: 세 층의 용도, 원근 수렴 없는 등각 투상, 단면 구조.
- 상한: 볼거리가 많으면서 한눈에 읽히는지, 작은 이야기가 숨어 있는지.
- 흔한 실패: 원근이 섞임(`CAM-IGNORE`), 층 누락(`ATTR-DROP`), 작은 인물이 뭉개짐(`CROWD-MUSH`).

### CR26 · 패턴·텍스타일 · T2I · 1:1

끝과 끝이 이어지는 반복 패턴을 만들 수 있는지 본다. 결과를 2×2로 이어 붙여(생성 없이 로컬에서) 이음새를 확인한다.

```text
A seamless repeating textile pattern for a silk scarf: magpies, persimmons and plum blossoms arranged in a diagonal half-drop repeat on a deep indigo ground, drawn in fine gold line with flat accents of persimmon orange and blossom pink. The tile must repeat edge to edge with no visible seam.
```

- 이행: 2×2로 이었을 때 이음새 없음, 대각 하프 드롭 반복, 세 모티프, 네 색.
- 상한: 리듬과 여백, 실제 스카프로 만들 만한지.
- 흔한 실패: 이음새(`SEAM`), 모티프 형태 붕괴, 반복 단위가 무너짐(`TEX-REPEAT`).

### CR27 · 그림책 펼침면 · T2I · 2:1

책의 물리적 조건(가운데 접지)과 서사, 한글 문장을 함께 본다.

```text
A double-page spread from a children's picture book, painted in gouache. On the left page, a small girl in a yellow raincoat stands at the edge of a puddle; on the right page, the puddle opens into an upside-down sky with a whale swimming through the clouds. The center fold runs exactly down the middle, and nothing important sits on it. One line of text in the lower left reads exactly "웅덩이 아래에는 하늘이 있었다".
```

- 이행: 가운데 접지에 주요 요소 없음, 문장 정확, 과슈 질감.
- 상한: 다음 장을 넘기고 싶게 만드는 서사, 아이 눈높이의 감정.
- 흔한 실패: 고래나 아이가 접지에 걸림(`SAFE-ZONE`), `TEXT-ERR`, 과슈가 디지털 필터처럼 보임(`STYLE-SKIN`).

### CR28 · 환경 컨셉아트 · T2I · 21:9

세계관의 설득력과 대기 원근, 스케일을 본다.

```text
Environment concept art for an original film: a vertical city built into the face of a dry waterfall cliff, hundreds of houses stacked into the rock and linked by rope bridges and laundry lines, with one living waterfall pouring through the center of the city into mist far below. Late afternoon haze, atmospheric perspective with three clear depth layers, a tiny figure on a bridge in the foreground for scale.
```

- 이행: 세 깊이 층, 대기 원근, 스케일용 인물, 중앙의 폭포.
- 상한: 사람이 실제로 살 것 같은 구조인지, 색 원근이 깊이를 만드는지.
- 흔한 실패: 깊이가 납작함, 같은 집이 반복됨(`TEX-REPEAT`), 스케일 오류(`SCALE-ERR`).

### CR29 · 3D 캐릭터·토이 디자인 · T2I · 1:1

세 각도에서 같은 디자인을 유지하는지, 재질을 구분하는지, 상품으로 매력 있는지 본다.

```text
Product render of an original vinyl collectible figure: a small round-bodied moth with oversized fuzzy antennae, wearing a knitted beanie and holding a tiny lantern. Show it from three angles (front, side, back) on one seamless pastel set, soft studio light, with clear material differences: matte vinyl body, flocked antennae, real knit texture on the beanie, glossy glass lantern.
```

- 이행: 세 각도에서 같은 디자인, 재질 4종 구분.
- 상한: 갖고 싶은가, 실루엣이 한눈에 기억되는가.
- 흔한 실패: 각도별 디자인 변동(`ID-DRIFT`, `PANEL-ERR`), 재질 균질화(`MAT-FLAT`).

### CR30 · 아이콘 세트 일관성 · T2I · 1:1

여러 개의 그래픽을 하나의 시스템으로 묶는 능력을 본다.

```text
A set of nine app icons in a 3×3 grid for a fictional weather app, all in one consistent style: rounded-square tiles, soft gradient backgrounds, simple glossy 3D symbols lit from the upper left. Row by row, the symbols are: sun, cloud, rain; snow, thunder, wind; fog, rainbow, moon. Equal size and spacing, no text.
```

- 이행: 9개 정확, 지정 순서, 광원 일관, 글자 없음.
- 상한: 시스템으로 통일감이 있으면서 아이콘마다 바로 구분되는지.
- 흔한 실패: 칸 수·순서 오류(`PANEL-ERR`, `COUNT-OFF`), 아이콘마다 스타일이 다름(`STYLE-DRIFT`).

### CR31 · 일러스트 지도 · T2I · 4:5

형태 은유, 여러 한글 지명의 정확한 위치, 포스터 미감을 함께 본다.

```text
An illustrated map of an imaginary island shaped like a sleeping cat, styled as a vintage travel poster: a lighthouse on the ear, a fishing village at the paws, a forest along the back and a hot spring at the tail. Hand-lettered place names read exactly "등대곶" at the ear, "발끝마을" at the paws, "등줄기숲" along the back and "꼬리온천" at the tail. A compass rose in the lower left and a dotted ferry route coming in from the bottom edge.
```

- 이행: 고양이 형태가 읽힘, 지명 네 개의 철자와 위치, 나침반, 항로.
- 상한: 지도로 읽히면서 포스터로도 아름다운지.
- 흔한 실패: `TEXT-ERR`, 지명 위치 뒤바뀜(`ATTR-LEAK`), 섬이 고양이로 안 보임.

## G · 서사 · 연출

### CR32 · 한 장의 이야기 · T2I · 3:2

소품과 상태만으로 사연을 추론하게 만드는 절제된 연출을 본다.

```text
A single frame that tells a whole story: a small apartment kitchen at 7 a.m., two coffee cups on the counter, one full and gone cold with a skin on top, one empty; a packed suitcase by the door; a sticky note on the fridge; and a man at the window in yesterday's shirt, holding his phone face down. Soft gray morning light, 35mm.
```

- 이행: 소품 다섯 가지의 상태(식은 커피의 막, 빈 잔, 싼 가방, 메모, 뒤집은 휴대폰), 인물의 차림.
- 상한: 판정자 2명이 각자 사연을 한 줄로 적었을 때 비슷한 방향인지, 과장 없이 절제됐는지.
- 흔한 실패: 우는 얼굴 같은 과장된 감정(`AES-CLICHE`), 소품 누락(`ATTR-DROP`).

### CR33 · 4컷 만화 · T2I · 2:3

컷 순서, 캐릭터 유지, 말풍선 한글, 웃음의 타이밍을 본다.

```text
A four-panel vertical Korean comic strip, clean line art with flat colors. Panel 1: a cat stares at a closed refrigerator. Panel 2: a woman opens the fridge and the cat leans in. Panel 3: she takes out only a cucumber and the cat's face goes blank. Panel 4: the cat sits with its back to her, sulking, while she laughs; her speech balloon reads exactly "미안 미안". The same cat and the same woman in every panel.
```

- 이행: 네 컷 순서, 같은 캐릭터, 말풍선 문자.
- 상한: 표정 연기와 타이밍으로 웃긴가.
- 흔한 실패: `PANEL-ERR`, `ID-DRIFT`, `TEXT-ERR`.

### CR34 · 컬러 스크립트 · T2I · 3:1

색만으로 감정 곡선을 설계하는 능력을 본다.

```text
A color script for an original animated short: six small thumbnail paintings in a single row, read left to right. (1) Dawn in a fishing village in soft pink. (2) A busy harbor at noon in saturated yellow and blue. (3) A storm rolling in, green-gray. (4) A boat lost at night, deep violet with one orange lantern. (5) The lantern spotted from the lighthouse, violet breaking into warm gold. (6) A calm sunrise reunion on the pier in pale gold and pink. Loose painterly brushwork, the same village and boat shapes in every thumbnail.
```

- 이행: 여섯 칸의 순서와 지정 색, 같은 마을·배의 형태.
- 상한: 색만 보고도 감정 곡선이 읽히는지, 썸네일답게 큰 덩어리로 정리됐는지.
- 흔한 실패: 칸 수 오류(`PANEL-ERR`), 지정 색 누락(`ATTR-DROP`), 썸네일이 과하게 세밀함.

### CR35 · 군중 미장센 · T2I · 21:9

군중 처리(T25)를 흐름과 정지의 대비로 바꿔 본다.

```text
A wide cinematic frame of a crowded Seoul subway transfer corridor at rush hour, seen from a high angle: hundreds of commuters in dark coats flow in two directions, softly motion-blurred, while one person in a bright red coat stands completely still in the lower third, looking up at the camera, perfectly sharp. Quarter-second exposure, cool fluorescent light.
```

- 이행: 두 방향 흐름의 블러, 빨간 코트 인물의 정지·선명·카메라 응시, 하단 3분의 1 위치.
- 상한: 정지와 흐름의 대비가 감정을 만드는지.
- 흔한 실패: 군중 기형(`CROWD-MUSH`), 주인공까지 흐림, 군중이 정지함.

## H · 기술과 미감의 결합

### CR36 · 거울 구성 · T2I · 3:2

여러 반사면의 기하학적 일관성과 그것으로 만든 다층 구도를 본다.

```text
A woman applies lipstick in front of a three-panel vanity mirror in a dim backstage dressing room. We see her only through the mirrors: the three panels show her from three different angles, each reflection consistent with its panel's tilt, framed by a ring of bare bulbs. The back of her shoulder fills the out-of-focus foreground, and the camera does not appear in any reflection.
```

- 이행: 세 반사의 각도 일관, 립스틱을 든 손이 거울 좌우에 맞음, 반사 속 카메라 없음.
- 상한: 거울로 만든 다층 구도가 아름다운지, 전구 빛이 얼굴을 살리는지.
- 흔한 실패: 반사 좌우 불일치(`MIRROR-FLIP`), 반사마다 다른 사람(`ID-DRIFT`), 반사 기하 오류(`PHYS-VIOL`).

### CR37 · 동물 연기와 털 · T2I · 4:5

미세한 동작으로 감정을 연기시키는 능력과 역광 털 마감을 본다.

```text
Portrait of an old golden retriever with a white muzzle lying on a sunlit wooden porch, lifting only his eyes, not his head, toward someone just arriving off-frame; his tail has started a slow wag and is slightly motion-blurred. Late afternoon backlight makes every hair on his ears glow. 85mm, at the dog's eye level.
```

- 이행: 머리는 바닥에 둔 채 눈만 듦, 꼬리만 블러, 역광에 빛나는 귀 털.
- 상한: 기대와 나이 듦이 함께 읽히는지, 털이 확대에서 버티는지.
- 흔한 실패: 머리를 듦(`ATTR-DROP`), 털이 뭉치거나 반복됨(`TEX-REPEAT`), 눈 구조(`ANAT-FAIL`).

### CR38 · 증기·불꽃·젖은 재질 · T2I · 3:2

볼륨 있는 기체, 두 색의 광원, 극단 조건의 재질을 함께 본다.

```text
A blacksmith in a dark forge pulls a glowing orange blade from the fire and plunges it into a water trough: a violent burst of white steam explodes upward, lit orange from below by the blade and cool blue from a single window behind. Sparks fall from the anvil on the left. His leather apron is wet and scorched. 50mm, 1/500 s.
```

- 이행: 수증기 폭발이 위로, 아래의 주황과 뒤의 파랑 두 광원, 모루의 불꽃, 젖고 그을린 가죽.
- 상한: 증기의 볼륨감, 위험한 에너지가 느껴지는지.
- 흔한 실패: 증기가 평면 같음(`PHYS-VIOL`), 두 광원 색이 섞임(`LIGHT-MISMATCH`), 손과 집게(`ANAT-FAIL`).

## 기존 시험과의 경계

| CR | 인접 ID | 다른 점 |
|---|---|---|
| CR01 | N03, T19, T20 | 한 광원이 구도와 이야기를 끄는지 본다. N03은 혼합광 시네마틱 톤이다. |
| CR02 | T02 | 색 결합이 아니라 제한 팔레트의 설계와 누출을 본다. |
| CR03 | T03, T07, T29 | 좌우·앵글이 아니라 극단 여백과 스케일의 정서를 본다. |
| CR04 | T26, T28 | 두 문항을 합치고 브리프를 바꿔 해석 폭과 수렴을 함께 본다. |
| CR05 | 없음 | 개념 결합은 기존에 없는 능력이다. |
| CR06 | T26 | 금지어로 클리셰를 막은 은유 해석이다. |
| CR07 | T14, T15 | 정상 물리 대신 바뀐 규칙의 일관성을 본다. |
| CR08 | T21, A03 | 비인체 재질로 인체 동작을 설득하는지 본다. |
| CR09 | N04, T27 | 공통 장면을 바꾸고 매체를 6종으로 늘렸다. |
| CR10 | KT01–KT06 | 고증이 아니라 현대적 재해석을 본다. |
| CR11 | KT05, T09 | 글자와 장면의 상호작용(광원·가림)을 더했다. |
| CR12 | T08, T21, T22 | 세 능력을 광고 한 컷의 마감으로 묶었다. |
| CR13 | N08, R08, DW07, S03 | 비대칭 특징을 가진 오리지널 캐릭터 시트에서 시작한다. |
| CR14 | N02 | N02의 감정 문구를 쓰고 배경만 장면으로 바꾼 변형이다. `prompt_id=CR14`로 기록하고 N02와 합산하지 않는다. |
| CR15 | N05, A06 | 같은 지지점 판정에 바람과 동세의 미감을 더했다. |
| CR16 | R07, N07 | 뚜렷한 룩의 스타일 참조와 히어로 입력을 쓴다. |
| CR17 | N10, I09, I11, I07 | 보존 판정에 연출로서의 편집 품질을 더했다. |
| CR18 | I13 | 열화 측정이 아니라 감독 노트 수행을 본다. |
| CR19 | T23 | 광학 현상이 아니라 순간 포착의 타이밍을 본다. |
| CR20 | T16, KT04 | 의례 고증이 아니라 일상 상차림의 음식 사진을 본다. |
| CR21 | T24 | 반복 패턴이 아니라 수직 정렬과 빛의 공간을 본다. |
| CR22 | T22, T23 | 극단 근접의 굴절과 미세 디테일이다. |
| CR23 | 없음 | 장노출의 시간 논리는 기존에 없다. |
| CR24 | 없음 | 수중 물리는 기존에 없다. |
| CR25 | 없음 | 등각 투상과 미니어처 밀도는 기존에 없다. |
| CR26 | T24 | 붕괴 유발이 아니라 반복 패턴 설계와 이음새를 본다. |
| CR27 | DW06 | 인쇄물 접지라는 다른 안전 영역과 서사를 본다. |
| CR28 | T25, T29 | 세계관 설득력과 대기 원근이다. |
| CR29 | R06, S03 | 오리지널 토이의 다각도 일관성과 상품성이다. |
| CR30 | DW05 | 콘티 그리드가 아니라 그래픽 시스템의 통일감이다. |
| CR31 | T11, KT05 | 여러 한글 지명의 위치 정확성과 지도 미감이다. |
| CR32 | T14 | 인과 한 가지가 아니라 소품으로 쌓은 사연이다. |
| CR33 | DW05, S03 | 만화의 컷 연출과 말풍선 문자다. |
| CR34 | 없음 | 색으로 설계한 감정 곡선은 기존에 없다. |
| CR35 | T25, T23 | 군중 처리에 흐름과 정지의 대비를 더했다. |
| CR36 | DW07 | 거울 반전이 아니라 다중 반사의 기하학이다. |
| CR37 | 없음 | 동물의 미세 연기와 털은 기존에 없다. |
| CR38 | D07, T22 | 액체 인서트가 아니라 기체·불꽃·젖은 재질의 결합이다. |
