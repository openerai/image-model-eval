# 실패 코드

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


복수 코드와 실제 위치·관찰 근거를 함께 기록한다. 미지원·인증 오류·정책 거절은 시각적 실패 코드가 아니다. ANACHRON은 시대 오류에만 사용하고 T13의 장비 구조 오류는 관찰 메모 및 PHYS-VIOL로 기록한다. 코드만으로 점수를 자동 부여하지 않는다.
