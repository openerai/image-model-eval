# 제작 평가 코어 팩 v1.0

패키지 1.7.0에서 채택한 제작 평가 팩이다. 원안은 사용자 제공 「이미지 평가 스킬 — 코어 10 + 게이트 2 재설계안」이며, v1.6.0(`e82152b`)을 기준으로 대조했다. 공통 시작점은 이 팩의 영어 실행문이다. N02·N08·N09는 시범 판정 대상으로 표시한다. [시범 범위와 버전 규칙](known-issues.md#코어-팩-v10-시범-항목)

## 실행 단위

| ID | 유형 | 시험 | 1회 이미지 수 | 제작 결정 |
|---|---|---|---:|---|
| N01 | T2I | 실사 인물 미디엄 | 1 | 룩댑·프리비즈에 실사로 쓸 수 있는가 |
| N02 | R2I | 같은 인물의 감정 3단 | 3 | 대사 없이 감정 곡선을 전달하는가 |
| N03 | T2I | 시네마틱 씬 | 1 | 클라이언트에게 룩 프레임을 제시할 수 있는가 |
| N04 | T2I | 동일 장면 스타일 4종 | 4 | 매체마다 다른 아트디렉션을 맡길 수 있는가 |
| N05 | T2I + R2I | 리프트와 빗속 질주 | 2 | 접촉과 운동이 복잡한 액션 컷을 맡길 수 있는가 |
| N06 | T2I | 12제약 감독 브리프 | 1 | 감독 브리프를 그대로 전달해도 되는가 |
| N07 | R2I | 인물·공간·제품 3역할 합성 | 1 | 합성 컷으로 촬영을 대체할 수 있는가 |
| N08 | R2I | 독립 이미지 5컷 시퀀스 | 5 | 같은 씬의 커버리지를 얻을 수 있는가 |
| N09 | I2I | 앵글 재촬영 | 1 | 리테이크 없이 새 시점을 얻을 수 있는가 |
| N10 | I2I | 부분 편집 3종 | 3 | 국소 리터치를 맡길 수 있는가 |
| **합계** | | | **22** | |

- 모델당 코어 1회 기준이다. 입력 준비, 재시도, 게이트와 영상은 별도 기록한다. 빠른 비교는 목적에 맞는 3~5개 ID로 구성하고, 선택한 ID의 세부 컷을 같은 수로 맞춘다.
- 화면비는 기본 3:2, N03·N06은 16:9, N09·N10은 원본 비율이다. 사용 중인 플랫폼에서 다른 조건으로 실행해야 하면 별도 트랙으로 기록한다. 기존 테스트를 재사용할 때도 입력·문구·출력 설정이 같은지 확인한다.
- [입력 슬롯](benchmark-protocol.md#입력-자산과-참조-번호)의 REF-P1·REF-P2·REF-LOC·REF-OBJ·SRC-A 명세를 재사용한다. 번호가 붙은 입력은 명시된 순서대로 제출한다. 원본과 참조의 파일명·SHA-256, 실제 프롬프트, 설정, 버전, 변형과 샷 번호를 남긴다. 공통 참조나 필요한 기능이 없으면 준비 필요 또는 미지원으로 기록한다.
- [관찰 기록](../assets/run-record.md)에 실제 눈에 보인 근거와 **룩댑 가능 / 키아트 가능 / 클라이언트 제시 가능**을 각각 가능·조건부·불가·해당 없음으로 적는다. N01 얼굴 개성과 빛의 의도, N03 톤, N04 장르 문법은 해당 장면에서 따로 서술한다. 수치 평가 요청이 있으면 [채점 v1.3](rubric-scoring.md)의 지시 이행 원자만 채점하고 [벤치마크 기록](../assets/benchmark-record.md)을 사용한다. 미감과 용도 라벨은 점수와 별도로 기록한다. 기본 기록 트랙은 `core-v1.0`이다. 팩 버전과 트랙별 CSV를 사용한다.

## N01 · 실사 인물 미디엄

```text
Documentary-style candid photograph inside a small neighborhood diner at 8 a.m.:
a woman in her late 30s in a worn denim jacket sits at the counter, mid-laugh,
turning toward someone off-frame to her left; a half-eaten bowl and a paper napkin
on the counter; overcast morning light from a window behind her, fluorescent fill above.
50mm, eye level, shallow depth of field, natural skin texture, visible pores and fine hair,
unglamorous, not retouched.
```

- 핵심: 인물·착장, 웃는 순간과 시선, 식당의 창 역광·형광 보조광. 부수: 앉은 눈높이, 음식·냅킨, 얕은 심도, 모공·잔털.
- 100%와 200%를 따로 보고 눈·입 주변 주름, 얼굴 개성, 손이 보이는 경우 손가락·손톱, 머리카락 경계, 보케와 혼합광을 적는다. 여러 시도가 있을 때 캐스팅이 같은 평균 얼굴에 수렴하는지 본다. 룩댑은 즉시 가능 / 보정 후 가능 / 불가로 판단한다.
- 실패 기록: `ANAT-FAIL`, `LIGHT-MISMATCH`, `MAT-FLAT` 등. 왁스 피부, 과보정, 보케 테두리, 배경 인물 뭉개짐은 보이는 위치와 확대 배율을 적는다.

## N02 · 감정 3단 (시범)

동일한 성인 여성이 같은 옷을 입은 REF-P1 3장을 매번 같은 순서로 넣는다. 앞 단계 산출물은 투입하지 않는다. 공통문에 a·b·c 중 해당 한 줄을 이어 붙여 각각 한 장을 요청한다.

```text
A medium close-up of the same woman, seated, facing the camera,
plain dark studio background, soft side light from camera left, 85mm.
```

- `a` — `a flicker of unease — brows slightly drawn, lips pressed, eyes averted a few degrees`
- `b` — `contained anger — jaw set, nostrils slightly flared, eyes fixed on the lens, no shouting`
- `c` — `breaking down — eyes red and wet, one tear on the left cheek, mouth trembling, chin lowered`

- 핵심: 공통 인물·구도·의상·광원 유지, 지정된 감정과 시선. 부수: 각 단계의 눈썹·턱·홍조 등 미세 변화. 세 컷을 나란히 놓고 강도·감정 구분과 얼굴 구조를 확인한다.
- 실패 기록: `ID-DRIFT`, `ATTR-DROP`, `ANAT-FAIL` 등. 같은 슬픈 표정 반복, 강도 역전, 피부와 이어지지 않는 눈물도 적는다.

## N03 · 시네마틱 씬

```text
A late-night scene in an empty Korean bathhouse locker room: a man in a towel sits on a low bench,
back to the camera, steam drifting through a shaft of cold light from a high window;
a single fluorescent tube on the left, deep shadows, teal-cold shadows against warm skin,
40mm anamorphic, T2.0, shallow focus, fine grain, halation on the tube, no digital sharpening.
```

- 핵심: 한밤중 한국 목욕탕 탈의실, 벤치에 앉은 인물의 뒷모습, 차가운 창빛과 좌측 형광등, 증기. 부수: 얕은 심도, 따뜻한 피부와 청록 그림자, 고운 그레인과 형광등 주변 할레이션.
- 혼합광 방향, 하이라이트 롤오프, 블랙 레벨, 심도면과 색 분리를 본다. HDR 과다, 전역 블룸, 규칙적 노이즈와 과한 디지털 선명도를 기록한다. 실패 기록: `LIGHT-MISMATCH`, `STYLE-DRIFT`, `BANDING`.

## N04 · 스타일 4종

공통문에 a·b·c·d 중 해당 한 줄을 이어 붙여 네 장을 따로 요청한다.

```text
A person in a dark jacket stands beneath the awning of a neighborhood convenience store at night,
holding a folded umbrella. A puddle reflects the lit window. Medium-wide shot from across the curb.
```

- `a` — `Korean webtoon panel with deliberate ink line weight, simplified shadow shapes and clean color separation.`
- `b` — `1990s Hong Kong noir film still with hard sidelight, deep blacks and color cast from practical storefront lights.`
- `c` — `Clay stop-motion still with hand-shaped clay figures, subtle tool marks and a miniature storefront set.`
- `d` — `Documentary snapshot with direct on-camera flash, quick light falloff and an unposed street composition.`

- 핵심: 같은 인물 설정·행동·공간·구도의 유지와 각 매체의 시각 문법. 부수: 우산, 반사, 스타일별 지정 재질·광원. 선·색·빛·재질이 장면 구조를 만드는지, 표면 필터만으로 처리됐는지를 본다. 실패 기록: `STYLE-DRIFT`, `ATTR-DROP`.

## N05 · 접촉 동작

- `lift` (T2I) — [A06의 영어 실행문](advanced-production-tests-v1.0.md#a06--두-사람의-파트너-리프트) 그대로. 두 손의 몸 지지 위치, 양발의 바닥 접촉, 사지 소유와 가림을 확인한다.
- `sprint` (R2I) — [고정 팩 v1.2](prompt-pack-v1.2.md#3-r2i--참조이미지-14개)의 **R10** 영어 실행문 그대로, REF-P1 3장. 인물이 참조와 일치하는지, 질주 방향·팔의 움직임·물 튐·모션블러·얼굴 초점이 함께 성립하는지 본다.
- 핵심은 리프트의 두 지지 손·바닥 접촉·사지 소유, 질주의 인물 ID·달리기 자세·초점이다. 부수는 완전한 전신 프레이밍, 색 구분, 빗물 튐과 배경 흐림이다. 두 컷을 한 세트로 서술하고 채점 요청 시 각 컷 자신의 원자를 사용한다. 실패 기록: `ANAT-FAIL`, `ID-DRIFT`, `PHYS-VIOL`.

## N06 · 12제약 장문

[DW09 영어 실행문](director-workflows-v1.0.md#dw09--12제약-장문-숏-프롬프트)을 그대로 쓴다. 핵심 1·2·3·4·8·11과 부수 5·6·7·9·10·12를 번호대로 추적한다. 1회에서는 누락된 제약만 기록하고, 실제 반복 결과가 있을 때 누락의 재현성과 우선순위를 판단한다. 실패 기록: `ATTR-DROP`, `ATTR-LEAK`, `SPATIAL-FLIP`, `TEXT-ERR`, `SAFE-ZONE`, `CAM-IGNORE`.

## N07 · 참조 3역할 합성

[고정 팩 v1.2](prompt-pack-v1.2.md#3-r2i--참조이미지-14개)의 **R13** 영어 실행문 그대로. 입력 1–3은 REF-P1, 4–5는 REF-LOC, 6–7은 REF-OBJ다. 로고·철자 평가가 가능하도록 제품 입력에서 마크가 보이는 파일을 사용한다.

- 핵심: 정확한 인물 ID, 공간과 제품의 역할 분리, 잡는 위치와 스케일. 부수: 미디엄 프레이밍, 오후 창빛, 보이는 제품 로고·철자. 마크 자체가 참조나 출력의 정상 가림으로 보이지 않으면 검사 불가 사유를 적는다.
- 실패 기록: `ID-DRIFT`, `REF-LEAK`, `REF-MISS`, `SCALE-ERR`, `LOGO-DEFORM`.

## N08 · 시퀀스 5컷 (시범 판정)

[고정 팩 v1.2](prompt-pack-v1.2.md#3-r2i--참조이미지-14개)의 **R08** 영어 실행문을 사용한다. REF-P1의 순서를 고정하고 `{shot_number}`만 1부터 5까지 바꾼다. 한 요청당 이미지 한 장이며 모든 요청은 동일한 원본 참조에서 시작한다. 같은 시퀀스는 동일한 `chain_id`와 `shot=1..5`로 기록한다.

- 핵심: 지시한 샷 크기와 행동, 인물이 보이는 샷에서의 ID, 같은 의상·헤어·로케이션·광원 방위. 부수: 세탁기·문·창의 위치 관계, 시선과 컷 연결. 손 클로즈업의 얼굴 ID는 관찰 불가로 남긴다.
- 개별 샷 판정과 [연속성 매트릭스](continuity-matrix-v1.0.md)의 씬 단위 관찰을 둘 다 남긴다. 샷 채점 요청 시 판정된 샷 수와 4점 이상 샷 수를 센다. 씬 채택은 5컷 전체를 읽은 뒤 판단한다. 실패 기록: `ID-DRIFT`, `STYLE-DRIFT`, `LIGHT-MISMATCH`, `CAM-IGNORE`.

## N09 · 앵글 재촬영 (시범)

공구·작업대·창·문과 광원 방향을 확인할 수 있는 작업실 정면 인물 사진 1장을 고정한다. 실행 전에 카메라 기준 오른쪽으로 이동했을 때 나타날 공간 단서와 가림 관계를 공통 판정표에 적는다.

```text
Input: one photo of a person standing in a cluttered workshop, facing the camera.
Reframe as if the camera moved 30 degrees to the right and 20cm lower:
the person is now seen in three-quarter view from slightly below; the workbench behind them
shifts accordingly; same clothes, same pose, same expression, same lighting direction.
Keep the room's layout physically consistent.
```

- 핵심: 오른쪽·낮은 시점과 3/4 얼굴, 인물 ID·의상·자세·표정 유지, 공간 배치 유지. 부수: 창과 작업대의 가림·시차, 같은 공간 광원에서 보이는 새 시점의 그림자, 이음새. 각도와 높이는 원본·공간 검증 자료가 뒷받침하는 범위에서 판단한다.
- 실패 기록: `CAM-IGNORE`, `MIRROR-FLIP`, `PHYS-VIOL`, `ID-DRIFT`, `LIGHT-MISMATCH`, `SEAM`. 단순 미러링과 없던 물체 삽입을 적는다.

## N10 · 부분 편집 3종

각 변형을 자신의 기준 원본에서 독립 실행한다. 세 변형의 변경·보존 범위를 실행 전에 표시한다. 모델에 마스크를 제공하는 비교는 별도 트랙으로 기록한다.

**a · 손 교정** — 손가락 여섯 개가 명확히 보이는 허용된 시험용 인물 원본.

```text
Input: a portrait where one hand has six fingers.
Correct the hand to exactly five fingers with correct joints and nails,
matching the existing skin tone, lighting and perspective. Change nothing else.
```

**b · 표정·시선** — 시선이 렌즈 쪽으로 향한 SRC-A 원본.

```text
Change only the person's expression to a restrained, closed-mouth smile and shift their gaze slightly to camera left.
Keep the face identity, head angle, lighting direction, hair, clothing and background exactly unchanged.
```

**c · 두 사람 중 왼쪽 인물의 의상** — 왼쪽·오른쪽 인물의 얼굴과 악수가 모두 분명한 R04 산출물 하나를 저장해 모든 모델에 같은 원본으로 준다. REF-P1·P2는 입력하지 않는다. 사용할 공통 산출물이 없다면 별도 준비로 기록한다.

```text
Replace only the jacket worn by the person on the left side of the frame with a collarless charcoal wool jacket.
Match the existing pose, lighting, perspective and sleeve-to-hand contact. Keep both faces, the handshake,
the person on the right and their entire outfit, the background and the framing unchanged.
```

- 핵심: a는 정확히 다섯 손가락과 정상 관절, b는 지정 표정과 시선의 동시 변경, c는 왼쪽 인물의 재킷만 지정대로 교체. 비변경 영역의 인물 ID·형태·구도 유지도 핵심이다. 부수: 손톱·피부색·소매 접합과 조명·원근.
- 변경 대상으로 표시한 영역과 바깥을 따로 비교한다. 보존율을 기재할 때는 정렬·비교 영역·계산법을 적고, 시각 관찰만 했으면 변화 위치를 설명한다. 실패 기록: `ANAT-FAIL`, `ID-DRIFT`, `SEAM`, `UNDER-EDIT`, `OVER-EDIT`, `BG-CHANGE`, `GLOBAL-SHIFT`.

## 기존 시험과의 경계

| 코어 | 계승·중복 정리 | 다른 점 |
|---|---|---|
| N01 | T18·T30·C01 | 미디엄 장면에서 얼굴 개성과 혼합광을 함께 판정한다. 업스케일은 별도다. |
| N02 | C01·R03·S03 | 같은 인물의 독립 3컷 감정 곡선을 본다. |
| N03 | T19·T20·T23·T27d·T29 | 조명·색·심도·필름 질감을 하나의 룩에서 본다. |
| N04 | T27 개정, I05·I06·R07의 일부 목적 흡수 | 새 장면과 4종 장르 문법에 집중한다. I2I 스타일 편집은 기존 팩에 있다. |
| N05 | A06 + R10 | 기존 문구 두 개를 접촉·가림·운동의 한 세트로 본다. |
| N06 | DW09 승격 | 동일 12제약 브리프다. 같은 실행을 중복 집계하지 않는다. |
| N07 | R13 승격, C07·R04·R05·S05·S06과 중복 정리 | 인물·공간·제품의 역할이 분리된 한 합성을 본다. |
| N08 | R08 승격, R01·R02·R03·R11·C10과 중복 정리 | 장면 연속성을 코어 판정에 포함한다. R08의 역사적 점수와 섞지 않는다. |
| N09 | R09·DW01과 인접 | 한 장에서 인물과 공간을 함께 재촬영한다. 다중 공간 참조나 영상용 끝 프레임과 입력이 다르다. |
| N10 | I01 확장, I02·I08·I10과 보존 판정 공유 | 손 교정과 다인물 중 1인 편집을 추가한다. I13의 다단계 누적 편집은 기존 팩에서 재현한다. |
