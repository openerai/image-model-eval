# 갤러리 v1.0 · 리포트용 장면 연출

모델의 첫인상을 보여 줄 때 쓴다. 아래는 [기존 문항](item-index.csv)의 연출 변형 초안이다. 동일한 능력을 다른 장면에서 탐색하며 원문 재현이나 기존 점수 비교에는 쓰지 않는다. 실제 생성으로 검증하기 전이다.

## 장면 선택

- 일반 신모델 리포트의 첫 제안은 **막차의 꽃 · 해녀의 탈의실 · 밀물 도서관 · 파란 시간 · 여름의 끝**이다. 모델당 T2I 5장이다. 짧으면 앞 세 장, 넓게 보면 아래 T2I 열 장을 각 한 번 쓴다. 편집과 참조도 요청했다면 해당 변형을 각각 한 장씩 더한다. 준비된 입력이 있을 때 최대 12장이다. 반복·입력 제작은 별도다.
- 패션 전문이라면 같은 옷의 거리 관찰·캠페인·원단 디테일처럼 **그 분야 안에서** 폭을 만든다. 편집 모델에는 공통 원본과 수정 결과부터 보여 준다. 다른 기능을 억지로 넣지 않는다. 사용자가 지정한 팩·장수·예산이 우선이다.
- 비교 전 장면과 조건을 정하고 모든 모델에 같은 문구를 쓴다. 아래 제목과 관찰 질문은 보내지 않는다. 화면비는 설정에서 지정한다. 기록은 기존 ID, `track=gallery-v1.0`, `variant`는 아래 영문 식별자, 별도 CSV로 남긴다. 관찰 전용이며 고정 팩이나 CR 상한·중간 집계에 섞지 않는다.
- 다음 보고서에서 이 열 장을 계속 복사하지 않는다. 이전 리포트가 있으면 첫 화면과 대조한다. 반복 측정 장면은 남기고 새로 기획하는 장면에 다른 장소·사건·재료·거리·매체를 쓴다. 새 문구는 별도 variant로 보관한다.

## 현실에서 건진 장면

### 막차의 꽃 · CR19 · last-train · 3:2

```text
A late train in Seoul, seen from the seat opposite the doors. A tired florist in a faded plum apron has fallen asleep sitting upright. The enormous bundle of yellow forsythia on her lap is wide awake, brushing the stainless handrail. In the black window above her shoulder, the last lit apartment blocks slip sideways. A commuter's folded newspaper cuts into one corner. Available carriage light, a candid color photograph taken at the distance of two knees.
```

꽃이 먼저 보이고 뒤늦게 잠든 표정이 보이는가. 손잡이 앞뒤로 갈라지는 가지와 유리 속 반사를 따라간다.

### 해녀의 탈의실 · N01 · after-dive · 4:5

```text
A close editorial portrait in the doorway of a Jeju divers’ changing room. A woman in her sixties has peeled her black diving hood halfway back. She shuts one eye as a trickle of seawater reaches it, still smiling at a joke outside the frame. Soft grey sea light skims the creases left by the hood. Behind her, a row of orange floats dissolves into blunt circles of color. Photograph from shoulder height, close enough to see the small hairs stuck to her temple.
```

물이 닿은 쪽 눈과 입가의 웃음이 한순간에 공존하는가. 젖은 고무와 피부가 각기 다르게 빛나는가.

### 여름의 끝 · CR20 · peach · 4:5

```text
A summer food photograph for the last page of a cooking magazine. Overhead on a worn green laminate table, a white peach has been torn open by hand. One half rests cut side down in a thin pool of juice, the other exposes the ragged pink fibers around the stone. Late sun through a bamboo blind stripes the table and just misses the fruit. A damp thumbprint darkens the corner of a folded paper napkin. Leave the top quarter quiet.
```

복숭아의 솜털·섬유·과즙이 다르게 읽히는가. 그림자와 여백이 작은 지면에서도 과일에 시선을 모으는가.

### 결승선 너머 · CR15 · finish · 16:9

```text
Trackside photograph one stride after the finish of a women's 400 metre final. The nearest adult runner is still driving forward, cheeks loose with the exhale, while her rival in the next lane has already tipped her head back in disbelief. Pan with the nearer face from waist height. White lane markings sweep diagonally out of frame, the packed stand melts into horizontal flecks of summer clothing. Hard midday stadium light, faded red running track.
```

두 몸의 서로 다른 감속이 읽히는가. 얼굴·팔·관중에 남은 흐림이 카메라의 움직임과 맞는가.

## 상업 사진과 그래픽

### 파란 시간 · CR12 · blue-hour · 4:5

```text
A luxury fragrance campaign built around one squat cobalt glass bottle with a brushed aluminium cap and the small silver word “MORU”. It stands on the diving block of an empty outdoor pool. Frame it from the waterline so the horizon passes behind the glass. A narrow band of afternoon sunlight travels through the thick base and lands as a blue crescent on the chalky concrete. Pale sky fills the upper half. Precise, spare still-life photography.
```

두꺼운 유리를 지나는 수평선과 바닥의 색광이 설득력 있는가. 은색 글자가 반사와 구분되는가.

### 바람의 재단 · CR03 · sail · 21:9

```text
A panoramic fashion campaign on a windswept ferry deck. At the far left an adult model plants one polished loafer against the deck seam. Her enormous butter-yellow pleated cape catches the crosswind and opens almost the full width of the photograph like a spinnaker. A sliver of dark sea remains below the hem. Shoot low and broadside under a flat white sky. Let the fine pleats alternate between lemon light and olive shadow.
```

몸을 지탱하는 발과 바람을 받은 원단이 한 힘으로 이어지는가. 가로로 펼친 실루엣이 축소해도 남는가.

### 밤 수영 · CR11 · night-swim · 2:3

```text
A two-ink screenprinted poster for a midnight swim. Looking straight down into indigo water, a lone ivory swimmer turns at the pool wall. The wake opens into the large hand-cut Korean title “밤 수영” across the upper half. Keep the counters of the letters open. Set “8월 16일” in a small steady line along the bottom pool tile. Slight paper tooth in the solid ink, decisive flat shapes. Only those two lines of type.
```

먼저 실제 문구를 전사한다. 물결과 글자가 하나의 형태로 읽히면서도 받침과 날짜가 남는가.

## 상상과 서사

### 밀물 도서관 · CR28 · tide-library · 16:9

```text
An immense public library carved into the terraced walls of a sea cave. At high tide the reading desks float up on wooden pontoons while the shelves stay dry above a continuous dark salt line. From the top landing, look down at a tiny librarian rowing a boat full of returned books through a shaft of milky daylight. Paint the cavern in broad blocks of violet gouache, with pinpricks of warm reading lamps reflected far below.
```

설명 없이도 수위와 이동 방식이 보이는가. 큰 명암 덩어리에서 작은 사서까지 시선이 이어지는가.

### 겨울을 배달하는 밤 · CR27 · winter-post · 2:1

```text
A handmade cut-paper picture book spread. On the left a small russet fox postman opens his satchel at the crest of a hill. A long spill of white paper snow crosses the fold and settles over a sleeping village on the right, one roof at a time. Torn edges catch narrow shadows from the paper layers. Keep the fox and the houses clear of the gutter and leave a calm patch of midnight blue above the village for the editor's text. Wordless.
```

두 페이지를 가로지르는 눈의 흐름이 시선을 옮기는가. 종이 층의 물성과 제본 여백이 실제 펼침면에 맞는가.

### 마지막 상영 · CR32 · last-show · 3:2

```text
A photograph taken from the stage of an old neighborhood cinema on closing night. Half the velvet seats have already been unbolted, leaving clean rectangles in the dusty carpet. In the last intact row an elderly couple share a carton of popcorn, faces lifted toward the unseen screen behind us. A cold flicker catches their eyes. The rest of the auditorium sinks into a deep tobacco brown. Hold the awkward distance of a wide, still frame.
```

철거 흔적과 평범한 관람 행동이 만나 이야기를 만드는가. 작은 얼굴에 시선을 돌려놓을 빛이 남는가.

## 공통 입력이 있는 경우

### 비가 그친 직후 · I11 · wet-street · 원본 비율

같은 낮의 마른 거리 사진 한 장을 사용한다. 전경에 자전거, 멀리에 가게 차양과 보행자가 보여야 한다.

```text
Return to this exact street one minute after a summer shower. The shop awning is still dripping. Its color appears again in the shallow water beside the bicycle tire, broken by the rough asphalt. A strip of pavement under the awning has stayed dry. Keep the framing, the people, the bicycle geometry and all storefront lettering as photographed. Daylight is still bright.
```

비를 맞은 곳과 차양 아래를 나눠 본다. 반사의 위치와 자전거 바퀴살·간판 보존을 함께 확인한다.

### 새벽 첫 배 · N07 · first-ferry · 3:2

같은 세 장을 인물 → 선착장 → 황동 잠금쇠가 달린 가방 순으로 넣는다.

```text
Photograph the adult traveler from image 1 on the ferry landing in image 2, just as the first boat pulls away. Seen in three-quarter profile, the traveler hugs the bag from image 3 against their ribs, its brass clasp facing us. A gust presses the coat against the bag. The white wake makes a bright diagonal behind the still figure. Keep the landing's distinctive railings and the traveler's haircut and facial features. Cool early daylight, waist-up environmental portrait.
```

인물·공간·제품의 출처가 분리되는가. 안은 팔에 가방이 눌리고 잠금쇠는 제자리에 있는가.

## 리포트 편집

- 제목과 짧은 총평 옆에 **실제 결과 중 가장 다시 보고 싶은 한 장**을 크게 둔다. 다음 두 장은 생활감 있는 실사와 대담한 연출이 모두 보이도록 고른다. 세 장을 한 문장씩 설명했을 때 주인공·사건·구도가 겹치면 교체한다. 같은 캐릭터의 표정표와 화풍 변주는 해당 장면의 상세 비교에 둔다.
- 본문은 장면 이름과 이미지로 시작한다. “반사 정확도” 대신 “파란 시간” 아래에 “병 아래 푸른 빛은 살아났지만 은박 글씨가 사라졌다”처럼 실제 발견을 쓴다. 원래 비율을 유지하며 전체 보기와 원문을 연결한다. 정사각형으로 일괄 자르지 않는다.
- 첫 화면의 선별 기준과 시도 수를 밝힌다. 모델 비교에서는 같은 장면을 같은 크기로 붙이고, 각 모델의 최고작 모음과 공통 조건 비교를 구별한다. 대표 실패와 평소 결과를 본문에서 찾을 수 있게 한다. 반복본·진단표·설정과 11축 근거는 상세 또는 부록에 둔다.
- 기존 결과만 받았다면 범위 내에서 편집한다. 미학적으로 내세울 장면이 부족하면 가장 설명력 있는 결과와 한계를 보여 준다. 외부 작품, 입력 참조, 다른 모델 출력을 평가 대상의 성과처럼 전시하지 않는다.

## 다른 점

위 변형은 기존 CR·N·I 문항의 능력을 실전 지면에서 살핀다. 원문과 장면·입력·관찰 조건이 달라 별도 트랙으로 관리한다. 새 시험 ID나 축 배정은 없다.
