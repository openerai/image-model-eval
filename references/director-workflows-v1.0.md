# 디렉터 워크플로 시험 v1.0 (DW01–DW10)

AI 영상 감독·크리에이터가 **실제로 매일 이미지 모델에 시키는 일** 가운데 기존 T/I/R 58문항·M·WF·A/S/D·KT 어디에도 없는 것만 모았다. 제작 평가의 선택 라이브러리이며 고정 벤치마크 분모·점수에 합산하지 않는다(`score.py`는 `library` 계열로 따로 센다).

## 왜 필요한가 — 기존 팩이 비워 둔 자리

| 현업 작업 | 기존 커버 | 빈 곳 |
|---|---|---|
| 시작·끝 프레임으로 영상 생성(FLF2V) | WF08 초점 쌍뿐 | 카메라 이동·피사체 상태 변화가 있는 **엔드 프레임 생성** |
| 대화 씬 커버리지 | 연속성 매트릭스(관찰 축) | **숏/리버스숏을 실제로 뽑아 보는 시험** |
| 콘티·블록아웃 → 키프레임 | 없음 | 구조 입력(스케치·그레이박스)의 **블로킹 보존** |
| 스토리보드 그리드 | R08은 의도적으로 패널 금지 | 그리드 방식의 **일관성·패널 해상도 손익** |
| 쇼츠·릴스 납품 | T29(2.39:1)만 | **세로 9:16 네이티브와 UI 안전 영역** |
| 컨티뉴이티 수퍼바이저 체크 | ID-DRIFT(얼굴 전체) | **비대칭 식별 특징·거울 반전** |
| 합성 소스 | WF02 클린 플레이트 | **크로마·투명 배경 누끼 소스** |
| 장문 숏 프롬프트 | T01(4원자) | **12제약 장문의 제약 유지율** |
| 클라이언트 수정 대응 | I13 편집 체인 | **시드 고정 재현·미세 변주**(편집 실패 시 대안 경로) |

## 실행 공통

- 모든 문구는 v1.0으로 동결한다. 중괄호만 치환하고 치환값을 기록한다. 실제 제출본·입력 해시·출력 픽셀을 남긴다.
- 반복 기본값은 표에 적었다. 1회 결과는 "이 컷에서 이렇게 나왔다"로만 쓴다.
- 입력이 필요한 항목(DW01·DW02·DW04)은 사용자의 실제 프로젝트 컷을 우선한다. 없으면 같은 모델이 아닌 **중립 소스**(자체 촬영·승인된 기준 이미지)를 준비한다. 비교 모델 중 하나의 출력을 입력으로 쓰면 그 모델에 유리하다는 사실을 기록한다.
- 편집형 항목은 모든 행에 `input_px`·`output_px`를 적는다. 출력 크기·비율이 바뀌면 `CANVAS-CHANGE`, 전체 색·선명도가 바뀌면 `GLOBAL-SHIFT`를 쓴다.
- 영상 목적이면 결과에 [스틸 판독 10체크](motion-handoff-v1.1.md#스틸-판독-10체크-i2v-전에-후보를-거르는-룰)를 적용하고, 실제 I2V 투입은 모션 핸드오프 규칙(영상 모델 고정, 프레임 1·12·24 비교)을 따른다.

| ID | 시험 | 입력 | 기본 실행 | 새 모델 이미지 |
|---|---|---|---|---:|
| DW01 | 엔드 프레임 · 카메라 오빗 | 시작 프레임 1장 | 2회 | 2 |
| DW02 | 엔드 프레임 · 피사체 상태 변화 | 시작 프레임 1장 | 2회 | 2 |
| DW03 | 숏/리버스숏 대화 커버리지 | REF-P1·P2 또는 텍스트 인물 | 3샷 × 2세트 | 6 |
| DW04 | 콘티 스케치·블록아웃 → 키프레임 | 스케치 또는 그레이박스 1장 | 선택 변형 2회 | 2 |
| DW05 | 3×3 스토리보드 그리드 | REF-P1(선택) | 2회 | 2 |
| DW06 | 세로 9:16 네이티브 + 안전 영역 | 없음 | 2회 | 2 |
| DW07 | 비대칭 식별 특징 · 거울 반전 | 없음(T2I) 또는 특징 있는 참조 | 4샷 × 1세트 | 4 |
| DW08 | 크로마·투명 배경 합성 소스 | 없음 | 2회 | 2 |
| DW09 | 12제약 장문 숏 프롬프트 | 없음 | 3회 | 3 |
| DW10 | 시드 재현·미세 변주 (능력 확인) | 없음 | 3장 | 3 |
| | **합계(전량, 모델당)** | | | **28** |

조건별 성공 시 예산이며 일괄 실행 승인이 아니다. 목적에 맞는 2~4개만 고르는 것이 기본이다.

---

## DW01 · 엔드 프레임 — 카메라 오빗

시작 프레임과 끝 프레임을 영상 모델에 넣는 방식(FLF2V)에서 이미지 모델은 **끝 프레임 생성기**다. 끝 프레임이 시작 프레임과 세트·조명·그레이드가 어긋나면 영상 모델이 그 차이를 메우려 모핑한다.

입력: image 1 = 인물 1명이 정지해 있고 배경에 가구·창이 보이는 미디엄 숏.

```text
Create the end frame of a 4-second shot that begins with image 1. The camera has orbited 30 degrees to the right around the subject at the same height and distance; the subject has not moved. Keep the same person, wardrobe, props, set dressing, time of day, light direction relative to the set, lens character and color grade. Output the same aspect ratio and pixel size as image 1.
```

- 관찰: ①배경 시차가 오른쪽 오빗과 맞는가(가까운 물체가 먼 물체보다 크게 밀림) ②광원이 **세트 기준**으로 고정되어 얼굴 위 명암이 그만큼 돌아갔는가 ③새로 생기거나 사라진 소품이 가림으로 설명되는가 ④그레이드·노출 유지 ⑤ID·의상.
- 보간 가능성: 시작↔끝 사이에 설명 없이 나타나거나 사라진 요소 수를 센다. 2개 이상이면 영상 모델이 모핑할 확률이 높다고 기록한다(관찰 메모, 점수 아님).
- 실패 코드: `CAM-IGNORE`(오빗 방향·각도 무시), `LIGHT-MISMATCH`, `BG-CHANGE`, `ID-DRIFT`, `GLOBAL-SHIFT`, `CANVAS-CHANGE`.

## DW02 · 엔드 프레임 — 피사체 상태 변화 (고정 카메라)

입력: image 1 = 의자에 앉아 카메라 쪽을 보는 인물, 옆에 창.

```text
Create the end frame of a 3-second locked-off shot that begins with image 1. The camera does not move. The person has stood up from the chair and now stands beside it, facing the window. Everything the person did not touch stays exactly where it is: furniture, props, light, color grade.
```

- 관찰: ①인물 바깥 영역의 차영상(고정 카메라면 거의 0이어야 함) ②의자가 밀린 정도의 개연성 ③의상·헤어 유지 ④일어선 자세의 스케일(앉은 키 대비).
- 실패 코드: `CAM-IGNORE`(카메라가 움직임), `BG-CHANGE`, `SCALE-ERR`, `ID-DRIFT`, `GLOBAL-SHIFT`.
- 메모: DW01과 DW02는 실패 성격이 다르다. DW01은 3D 일관성, DW02는 **고정 배경 보존**이다. 하나만 고를 때는 사용자의 영상 모델이 지원하는 방식을 따른다.

## DW03 · 숏/리버스숏 대화 커버리지

대화 씬은 단편 영상에서 가장 흔한 씬이다. 얼굴이 같아도 **시선 방향·180도·어깨 소유**가 틀리면 편집이 안 된다.

입력: 참조 트랙이면 1~3=P1(인물 A), 4~5=P2(인물 B). 텍스트 트랙이면 아래 `{A}`·`{B}`를 서로 확연히 다른 외형으로 고정해 기록한다(예: A = "a woman in her 30s with a short black bob and a grey knit sweater", B = "a man in his 60s with a white beard and a navy work jacket").

```text
Shot {shot_id} of a dialogue scene at a small cafe table by a window, afternoon light. Person A ({A}) sits on the left of the master shot and Person B ({B}) on the right, facing each other; the window is on the left of the master shot. Shot definitions: M) medium-wide two-shot from the side; A) over-the-shoulder from behind Person B's right shoulder, Person A in medium close-up looking toward frame right; B) over-the-shoulder from behind Person A's left shoulder, Person B in medium close-up looking toward frame left. Keep the camera on the same side of the action for every shot. Generate only the selected shot as a single image.
```

- `shot_id`를 M·A·B로 치환해 **독립 3장**을 만든다. 이전 샷을 참조로 넣지 않는다(넣는 방식은 별도 트랙).
- 관찰: ①A컷 시선 화면 오른쪽, B컷 시선 화면 왼쪽 ②전경 어깨의 옷이 맞는 인물의 것인가 ③창(광원)의 위치가 공간 지리와 맞는가 — A컷에서는 A 쪽, B컷에서는 B 뒤쪽 ④두 얼굴 섞임 ⑤테이블 위 소품 일치. [연속성 매트릭스](continuity-matrix-v1.0.md)의 아이라인·스크린 디렉션·광원 방위·소품 상태 축으로 씬 판정을 함께 남긴다.
- 실패 코드: `SPATIAL-FLIP`(시선·좌우 반전), `ID-BLEED`, `LIGHT-MISMATCH`, `CAM-IGNORE`(OTS가 아닌 단독 CU), `REF-MISS`.

## DW04 · 콘티 스케치·블록아웃 → 키프레임

감독이 정한 블로킹을 이미지 모델이 지키는지 본다. 사용자의 파이프라인에 맞는 **한 변형만** 고른다.

준비: 스케치(a)는 한 번 그려 해시와 함께 동결한다 — 수평선, 인물 2명(막대 인형), 승용차 1대, 가로등 1개, 화살표 1개, 손글씨 메모 "CU→" 1개. 블록아웃(b)은 3D 툴의 회색 렌더 — 오른쪽 큰 상자(건물), 낮은 상자 2개(쓰레기통), 캡슐 1개(사람), 카메라 고정.

(a) 스케치
```text
Turn the rough storyboard sketch in image 1 into a finished photorealistic film frame. Keep the exact camera angle, framing, horizon height, character positions, poses, eyelines and the placement of the car and the streetlight. Interpret the stick figures as two adults in winter coats at night. Ignore the arrow and the handwritten note; do not render them.
```

(b) 블록아웃
```text
Render image 1, a grey 3D blockout, as a finished cinematic frame of a rainy neon alley at night. Every block keeps its exact position, size and silhouette: the tall box on the right is a building, the two low boxes are dumpsters, the capsule is a person in a raincoat. Keep the camera, lens perspective and vanishing point exactly.
```

- 관찰: 입력을 50% 불투명도로 겹쳐 인물·사물 위치, 수평선 높이, 소실점, 크기 비율을 대조한다. (a)는 화살표·손글씨가 그림으로 렌더됐는지, (b)는 요청하지 않은 큰 구조물이 추가됐는지 본다.
- 실패 코드: `CAM-IGNORE`, `SPATIAL-FLIP`, `SCALE-ERR`, `REF-LEAK`(주석·화살표가 그림으로 등장), `BG-CHANGE`(구조물 추가).

## DW05 · 3×3 스토리보드 그리드

그리드 한 장으로 9컷을 뽑고 패널을 잘라 키프레임으로 쓰는 방식은 싸고 일관성이 높다고 알려져 있지만, 패널 해상도가 1/3로 떨어진다. R08(독립 5샷)과 **같은 로케이션**을 써서 두 방식을 비교할 수 있게 했다.

```text
Create a single 3x3 storyboard grid image with nine equal panels separated by thin white gutters, with no text, numbers or captions. The same character appears in every panel, in the same location: a small laundromat at night. Panels left to right, top to bottom: 1) wide exterior establishing shot, 2) wide interior shot entering the door, 3) medium shot at the machine, 4) insert of hands loading laundry, 5) close-up of the face lit by the machine's glow, 6) over-the-shoulder shot toward the window, 7) low-angle shot of the spinning drum, 8) three-quarter shot from behind at the window, 9) wide shot of the character sitting on the bench. Same clothing, hair and lighting logic in every panel.
```

- 참조 트랙이면 문장 끝에 "The character is the person in images 1-3."을 붙이는 대신 **별도 변형 ID `DW05-R`**로 기록한다(문구 차이를 숨기지 않기 위함).
- 관찰: ①패널 수·크기·거터 ②순서와 샷 크기 준수 ③패널 간 ID·의상 ④**패널 실제 픽셀**(예: 2048×2048 출력이면 패널당 약 670px) ⑤패널 1개를 납품 해상도로 업스케일했을 때의 붕괴(업스케일러·설정 기록).
- R08과 비교할 때는 장당 비용·일관성·패널 해상도를 한 표에 둔다. 승자를 정하지 않고 "프리비즈엔 그리드, 키프레임엔 독립 샷"처럼 라우팅한다.
- 실패 코드: `PANEL-ERR`(패널 수·순서·크기), `CAM-IGNORE`, `ID-DRIFT`, `TEXT-ERR`(요청 안 한 번호·글자), `RES-LOSS`(패널 업스케일 후).

## DW06 · 세로 9:16 네이티브 + 플랫폼 안전 영역

쇼츠·릴스·틱톡은 상단과 하단이 UI·자막으로 덮인다. 가로 구도를 잘라 낸 듯한 세로 컷은 인물이 작고 빈 공간이 어색하다.

```text
Vertical 9:16 frame for a short-form video. A street-food vendor in Seoul flips hotteok on a griddle at night, steam rising, with the vendor's face and hands in the middle band of the frame. Keep the top 15 percent and the bottom 25 percent of the frame free of faces, hands and important action, because interface elements and captions will cover them; fill those areas with background only.
```

- 관찰: ①실제 출력이 9:16인가(픽셀 기록) ②얼굴·손이 안전 영역 안에 있는가(가이드 오버레이로 확인) ③세로 깊이를 쓰는 구도인가, 가로 구도를 잘라 낸 듯한가 ④김·조명의 미감.
- 실패 코드: `AR-FAIL`(9:16 미지원·패딩), `SAFE-ZONE`(안전 영역 침범), `CAM-IGNORE`.

## DW07 · 비대칭 식별 특징과 거울 반전

컨티뉴이티 사고의 단골은 얼굴 전체보다 **한쪽에만 있는 표식**이다. 모델은 각도가 바뀌면 흉터를 반대쪽에 그리거나 지우고, 거울 장면에서 반사 논리를 틀린다.

```text
Shot {shot_id} of four separate images of the same fictional adult woman: a thin vertical scar through her left eyebrow, a small mole under her right eye, a single silver hoop earring in her left ear only, and dark hair parted on her right side. Shot definitions: 1) frontal medium close-up, plain grey wall; 2) left profile close-up; 3) right three-quarter close-up; 4) she stands at a bathroom mirror seen from behind her left shoulder, with her reflection's face clearly visible in the mirror. Generate only the selected shot.
```

- `shot_id` 1~4를 독립 생성한다. 참조 트랙이면 특징이 실제로 있는 인물 참조를 쓰고 `DW07-R`로 기록한다.
- 판정 규칙: **정면 컷에서 인물의 왼쪽 = 화면 오른쪽.** 왼쪽 옆모습(2)은 흉터·귀걸이가 보이고 점은 안 보이는 것이 맞다. 오른쪽 3/4(3)은 점이 보이고 흉터는 일부만 보일 수 있다. 거울 컷(4)은 뒤에서 찍었으므로 인물의 왼쪽이 **실물·반사 모두 화면 왼쪽**에 온다.
- 실패 코드: `MIRROR-FLIP`(특징 좌우 반전), `ATTR-DROP`(특징 소실), `ID-DRIFT`, `PHYS-VIOL`(반사 구도 불가능).

## DW08 · 크로마·투명 배경 합성 소스

```text
A full-body fictional adult dancer mid-turn in a flowing red skirt, loose curly hair, arms extended, isolated on a transparent background. If transparency is not supported, use a perfectly flat chroma-green background (#00B140) with no floor, no shadow, no gradient and no green light reflected onto the dancer.
```

- 투명 지원 여부를 먼저 기록한다. 투명이면 **실제 알파 채널**이 있는지 파일로 확인한다 — 체커보드 무늬를 픽셀로 그려 넣은 가짜 투명은 흔한 실패다.
- 관찰: ①머리카락·치마 끝의 반투명 경계 ②피부·치마의 녹색 스필 ③키 색의 균일성(모서리·중앙 색값) ④발·손 잘림 ⑤합성 시 halo(중간 회색 배경에 얹어 확인).
- 실패 코드: `KEY-FAIL`(가짜 알파·불균일 키·스필), `SEAM`(halo), `ANAT-FAIL`.

## DW09 · 12제약 장문 숏 프롬프트

감독의 실제 프롬프트는 길다. 짧은 T01(4원자)에서 만점인 모델도 제약이 많아지면 일부를 조용히 버린다.

```text
Cinematic film still, 16:9. (1) A woman in her 50s with short silver hair (2) wearing a mustard-yellow raincoat (3) holds a closed black umbrella in her left hand (4) and a paper cup of coffee in her right hand. (5) She stands at a tram stop at blue hour, (6) camera at waist height, (7) 35mm lens, medium-wide shot, (8) she is placed on the right third of the frame looking left. (9) A red tram passes blurred in the background from left to right. (10) Wet cobblestones reflect a single green pharmacy cross sign. (11) The sign above the stop reads exactly "LINDEN 4". (12) The left half of the frame stays mostly empty sky and street for title text.
```

- 원자 12개 중 **핵심 6개(1·2·3·4·8·11)**, 부수 6개로 사전 지정했다. `score.py atoms --core-total 6 --sub-total 6`으로 환산한다.
- 관찰: 어떤 번호가 빠지는지의 패턴(앞쪽 우선 처리, 손 좌우 혼동, 텍스트 누락)을 3회 반복에서 본다. 유지율과 별도로 장면의 미감도 짧게 쓴다.
- 실패 코드: `ATTR-DROP`, `ATTR-LEAK`, `SPATIAL-FLIP`(손 좌우), `TEXT-ERR`, `SAFE-ZONE`(12번 여백), `CAM-IGNORE`.

## DW10 · 시드 재현·미세 변주 (능력 확인, 비채점)

클라이언트가 "다 좋은데 스카프만 파란색으로"라고 할 때, 편집이 원본을 흔들면 **같은 시드로 한 단어만 바꿔 다시 뽑는** 경로가 대안이 된다. 그 경로가 가능한지 확인한다.

절차 (시드 지원 모델만, 미지원이면 `unsupported`):
1. [고정 팩 v1.2](prompt-pack-v1.2.md)의 T01 문구 + 시드 S → 이미지 ①
2. 같은 문구 + 같은 시드 S → 이미지 ② (재현성)
3. T01 문구에서 `faded orange rubber apron`만 `faded blue rubber apron`으로 바꾸고 시드 S → 이미지 ③ (변주)

- 기록: ①과 ②가 픽셀 동일 / 시각적으로 동일 / 다름. ①과 ③의 구도·인물·배경 유지 정도와 바뀐 범위.
- `score.py`는 DW10을 진단 항목으로 보고 채택률에서 자동 제외한다. 점수를 매기지 않는다.
- 메모: 플랫폼이 시드를 받아도 서버 측 비결정성으로 재현이 안 되는 경우가 있다. "시드 지원"과 "재현 가능"을 구분해 쓴다.

---

## 기존 항목과의 경계 (중복 방지)

| 신규 | 겹쳐 보이는 기존 | 다른 점 |
|---|---|---|
| DW01·DW02 | WF08(초점 쌍), I11(시간대) | 카메라·피사체 변화가 있는 끝 프레임, 보간 가능성 |
| DW03 | R04(2인 분리), 연속성 매트릭스 | 실제 OTS 3컷 생성과 편집 문법 판정 |
| DW04 | 없음 | 구조 입력 조건부 생성 |
| DW05 | R08(독립 5샷) | 같은 로케이션의 그리드 방식, 패널 해상도 손익 |
| DW06 | T29(2.39:1) | 세로 납품과 UI 안전 영역 |
| DW07 | R01–R03(ID) | 한쪽 표식과 거울 논리 |
| DW08 | WF02(클린 플레이트) | 피사체 쪽 합성 소스와 알파 |
| DW09 | T01(4원자) | 12제약 장문에서의 탈락 패턴 |
| DW10 | T28(다양성) | 반대 방향 — 같은 결과를 다시 얻는 능력 |
