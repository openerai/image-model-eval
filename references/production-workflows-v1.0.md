# 영상 편집·합성 소스 시험 v1.0

제작 평가용 선택 라이브러리입니다. 실제 제작 시험에서 드러난 비교 지점을 모델에 관계없이 다시 사용할 수 있게 정리했습니다. 특정 모델의 성능 결론이나 고정 벤치마크 v1.1의 추가 점수표가 아닙니다. 기존 핵심 C01–C10과 실제 결과를 먼저 재사용하고 필요한 항목만 고릅니다.

## 실행과 집계

- 시험 ID, 실제 제출 문구, 입력 파일별 역할·순서·해시, 변경/보존 대상, 출력 설정과 활용처를 실행 전에 정합니다. 아래 영어 문구는 시작 예시이며 중괄호는 실행 전에 채웁니다.
- 독립 반복, 서로 다른 컷·조건, 직전 출력에 이어지는 단계, 한 장의 여러 패널을 구분합니다. 실제 시드가 없으면 반복 요청을 다른 시드라고 쓰지 않습니다.
- 승인된 범위 안에서 모델 요청·예상 출력·실패 재시도·AI 영상 요청·로컬 합성을 각각 셉니다. 복사·크롭·차영상·레이어 추출·로컬 영상은 새 모델 이미지 장수에 더하지 않습니다. 별도 분해 모델 호출은 해당 모델의 요청 원장에 기록합니다.
- 원본 모델 출력을 유지합니다. 재합성·정합·마스크·그림자 수선은 별도 evidence로 남깁니다. 원본을 다시 붙인 결과를 모델이 그대로 반환한 결과처럼 보여 주지 않습니다.
- 정지 컷 연결·알파 합성·평면 레이어 이동·크롭·디졸브는 로컬 편집/합성 미리보기입니다. 실제 I2V와 나눠 집계하고 규격·재생·직접 확인한 프레임 범위를 적습니다. 자동 재생 성공만으로 시각 품질을 통과 처리하지 않습니다.
- 그림자 없는 레이어, 어긋난 누끼, 로컬 합성, 새 영상 모델의 변형을 원본 이미지 모델의 오류로 한꺼번에 묶지 않습니다.

## WF01 · 여러 컷에 같은 수정 적용

C08·C10. 서로 다른 앵글의 동일 인물 3컷을 각각 원본으로 넣고 같은 재킷 색 변경을 요청합니다. 한 출력에서 다음 컷을 만드는 연쇄 시험과 구분합니다.

입력: 각 요청의 image 1은 해당 컷의 원본입니다. 색을 바꾸고 얼굴·머리·옷의 구조·포즈·손·소품·카메라는 유지합니다.

> Edit image 1 for a film continuity revision. Change only the gray blazer fabric to {target_color} wool. Preserve its cut, seams and buttons, the shirt, face and hair, pose, hands, props, lighting, camera angle and framing. Do not add accessories or retouch the face.

원본/수정본을 컷별로 짝짓고 수정한 세 컷도 이어 봅니다. 빛 때문에 같은 옷이 다르게 보이는 것과 색·구조가 바뀐 것을 구분합니다. 각 컷의 얼굴·손·소품도 확대합니다.

## WF02 · 인물 클린 플레이트와 재합성

C08·C10. 인물을 제거하고 가려진 배경을 복원한 뒤 기존 누끼를 다시 얹습니다. 가려진 가구의 정확한 모양은 별도 참조가 없다면 알 수 없으므로, 복원 출력의 차이와 이미 아는 배경의 훼손을 나눕니다.

입력: image 1은 인물 원본. 누끼는 별도 합성 소스이며 생성 요청에 넣지 않았다면 모델 입력 목록에 넣지 않습니다.

> Create a clean background plate from image 1. Remove the person completely, including hair, clothes, arms and hands. Reconstruct the hidden wall, window and furniture with consistent perspective and illumination. Keep {retained_props} in their exact positions. Preserve camera and framing. Do not add a person, new furniture or lettering.

제거 잔상, 가구 복원, 소품·탁자 모서리와 광원 방향을 봅니다. 합성의 리사이즈·좌표 이동·마스크·그림자 추가 여부를 기록합니다. 누끼의 손 위치가 달라 컵을 가린다면 클린 플레이트의 잔상과 정합 문제를 구분합니다.

## WF03 · 스마트폰·모니터 화면 교체

C05·C07·C08. 기기·손의 원본과 직접 만든 UI를 별도 입력으로 사용합니다. UI 제작은 참조 제작 수에 넣고, 기기 원본을 모델로 새로 생성했다면 그 1장은 모델 요청·출력 수에 포함합니다.

입력 순서: image 1은 기기·손·배경 원본, image 2는 삽입할 UI입니다.

> Replace only the blank screen content in image 1 with the interface in image 2. Fit it to the screen corners with correct perspective and boundaries. Preserve the device silhouette, exact hand and finger locations, natural occlusion and glass reflections. Keep every UI word, number, line break, color and layout. Do not move the camera or alter the background.

기준 UI의 문자열을 고정하고 결과에서 직접 읽습니다. 원근·화면 모서리·손의 앞뒤·반사의 세기와 위치를 함께 봅니다. 글자가 맞아도 반사가 사라지거나 손이 바뀌었다면 남깁니다.

## WF04 · 분해 레이어로 작은 시차 이동

C10. 기존 레이어를 재사용합니다. 없다면 분해 기능·모델 지원과 비용을 먼저 확인하고 승인된 범위에서만 준비합니다.

로컬 합성 자체에는 생성 프롬프트가 없습니다. 원본 이미지 모델·분해 모델·로컬 합성 방법을 따로 기록합니다. 반환한 캔버스·box·z 순서·알파로 먼저 정지 재합성을 만듭니다.

이동 예시: 1280×720 화면에서 배경·카피를 고정하고 사진 영역 x±4px, 제품 x±24px를 4초간 이동합니다. 작은 움직임의 예이며 실제 적용값을 저장합니다.

시작·중간·끝과 레이어 경계가 가장 벌어지는 지점에서 빈 영역·매트·문자·접지 그림자를 봅니다. 그림자가 분해 결과에 없었다면 합성이 새로 만든 결함으로 쓰지 않습니다. 평면 시차 이동을 3D 회전이나 AI 영상 성능으로 부르지 않습니다.

## WF05 · 컷 사이 색감 맞추기

C08·C10. 클로즈업·와이드·로우앵글 같은 3컷을 하나의 목표 룩에 맞춥니다. 이미 같은 톤이라면 서로 다른 RGB 게인·대비를 넣은 입력을 따로 준비할 수 있습니다. 원본, 수식·적용 순서·클리핑·해시를 기록하고 생성 후 수선과 구분합니다.

입력 순서: image 1은 수정 컷, image 2는 목표 룩입니다.

> Color-match image 1 to the visual look in image 2. Adjust white balance, tint, saturation, contrast and tonal response only. Preserve every object, face, pose, garment structure, camera angle, crop and original shadow direction from image 1. Do not rebuild the scene or move the light source.

각 입력/출력 쌍과 수정 컷의 연결을 함께 봅니다. 피부·벽·흰 옷·하이라이트가 같은 장면으로 묶이는지, 노출·얼굴·구도가 어떻게 달라졌는지 씁니다. 히스토그램이 비슷하다는 이유로 쇼트 매칭 완료를 선언하지 않습니다.

## WF06 · 제품의 개봉·사용 단계

C04·C09·C10. 닫힌 원본 → 실제 개봉 출력 → 그 개봉 출력을 각각 입력으로 쓴 사용 장면을 봅니다. 사용 두 장은 같은 개봉 결과에서 갈라진 독립 반복이며 하나의 체인이 아닙니다.

개봉 입력: image 1은 닫힌 제품입니다.

> Edit image 1 into the next opening shot. Keep the same single bottle, label, set, camera and light. Remove its screw cap and place that one cap upright to the left. Show the open bottle neck and plausible screw threads. Preserve the bottle silhouette, material, label layout and exact text "{label_text}". No hands, duplicate bottle, dropper or new packaging.

사용 입력: image 1은 실제 개봉 출력입니다. 반환되지 않으면 의존한 경로를 미실행으로 남기며 다른 컷으로 몰래 바꾸지 않습니다.

> Continue the product-use sequence from image 1. One adult hand tilts the same open bottle above the upward-facing palm of the other hand. Show one clear drop falling from the visible bottle mouth toward the palm. Preserve the design and exact label text "{label_text}". Keep the single cap to the left. No added nozzle or duplicate bottle or cap. Keep coherent hands and a clear liquid path.

병·라벨·뚜껑 수, 부품 연결, 새 내부 마개·노즐, 손 소유와 방울의 출발·도착점을 봅니다. 이야기 순서와 구조 보존·촬영 배율을 따로 적습니다.

## WF07 · 원본 위치를 고정한 여백 확장

C08·C10, I07과 관련 주제. 중앙 사진과 확장할 바깥 영역을 구분한 입력을 준비합니다. 실제 마스크 기능과 색으로 표시한 영역을 혼동하지 않습니다.

크기 예: 2816×1584 캔버스에 2016×1134 사진을 (400,225)에 배치합니다. 보호 중앙은 반열린 좌표 [400,225,2416,1359)입니다. 지원 출력 크기에 맞춰 바꾸고 실제 좌표를 기록합니다.

> Outpaint only {fill_region} in image 1. Preserve every pixel of the photograph inside {protected_rectangle} without repainting, moving or scaling it. Extend the scene with coherent perspective and light. Keep the central person, hands and props fixed. Output the full same canvas without a border, crop or zoom.

동일 좌표 중앙을 대조합니다. 출력 크기가 다르면 먼저 적고, 리사이즈로 맞춘 결과를 픽셀 보존 통과로 처리하지 않습니다. 동일 픽셀 비율·차영상은 위치 보존 진단이며 미학 점수가 아닙니다. 중앙을 다시 키웠는지, 원하는 여유 공간을 얻었는지도 봅니다. 이후 크롭 이동은 반환 이미지에서만 만듭니다.

## WF08 · 초점만 다른 시작·끝 이미지

C08·C10. 같은 원본에서 컵 초점과 얼굴 초점 두 조건을 독립 요청합니다.

입력: 두 요청 모두 같은 image 1을 사용합니다.

> Edit image 1 into one endpoint of a rack-focus setup. {focus_instruction} Change only depth of field and focus plane. Preserve exact framing, camera position, perspective, face identity and expression, pose, hands, prop geometry and position, exposure and color. No camera move, object movement or retouching.

초점 지시 예: 앞쪽 컵 테두리는 선명하고 얼굴은 흐리게 / 눈·얼굴은 선명하고 앞쪽 컵은 흐리게.

얼굴·컵·배경의 상대 선명도, 손·머리 경계, 구도·소품 위치를 봅니다. 특정 피사체만 흐리고 더 뒤쪽 벽은 선명한 경우처럼 깊이 관계도 봅니다. 두 장의 디졸브는 위치 차이·이중 윤곽을 보는 로컬 미리보기이며 광학적 초점 이동을 생성한 영상이 아닙니다.

## 장수 계산 예시 · 8항목, 새 모델 이미지 최대 18장

| 항목 | 요청 구성 | 새 모델 이미지 |
|---|---|---:|
| WF01 | 다른 원본 3컷 × 1회 | 3 |
| WF02 | 인물 제거 같은 조건 × 2회 | 2 |
| WF03 | 새 기기 원본 1장 + UI 교체 × 2회 | 3 |
| WF04 | 기존 레이어로 로컬 합성만 | 0 |
| WF05 | 다른 색 편차 3컷 × 1회 | 3 |
| WF06 | 개봉 1장 + 실제 개봉 출력에서 사용 × 2회 | 3 |
| WF07 | 같은 확장 입력 × 2회 | 2 |
| WF08 | 컵 초점 1장 + 얼굴 초점 1장 | 2 |
| 합계 | 각 모델 요청이 한 장을 반환하는 조건 | 18 |

조건별 성공 시 예산이며 일괄 실행 승인이 아닙니다. 기존 기기를 재사용하면 이 예는 17장입니다. 새 누끼·분해·3D 참조·I2V·재시도는 별도 원장과 승인 범위에 넣습니다. 모델 생성 주제 7개와 기존 레이어의 후반 활용 주제 1개를 구분하고, 로컬 미리보기 8편을 이미지 장수에 더하지 않습니다.

