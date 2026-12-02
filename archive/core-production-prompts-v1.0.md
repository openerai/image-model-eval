# 핵심 제작 평가 실행문 v1.0

빠른 비교와 일반 제작 평가에 사용하는 C01~C10의 영어 실행문이다. 사용 목적에 맞는 문항을 고른 뒤, 최종 문구·입력 순서·화면비를 비교 모델끼리 맞춘다. 새 레퍼런스에 맞춰 문구를 바꾸면 실제 제출 문구와 장면 버전을 기록한다. 테스트 목표와 관찰 기준은 [핵심 라이브러리](test-library-v1.6.md)를 따른다. 고정 벤치마크는 [고정 프롬프트 v1.2](../references/prompt-pack-v1.2.md)를 사용한다.

> **출처와 통합(패키지 1.6.0)**: 초안 PR #1(2026-11-18)의 실행문을 1.5.0 위에 통합했다. 같은 문구에 ID가 둘이던 ED01·ED03은 C01·C06으로 일원화했고, ED05는 C07의 두 참조 변형 `C07-AB`로 넣었다. C 계열은 여전히 **씬 템플릿**이다. 점수가 필요하면 test-library 대응표의 T/I/R ID를 쓰고, C 실행 결과를 고정 벤치마크 점수와 합치지 않는다.

**입력 이름과 제출 순서**: 이 문서의 A·B·C는 제출 순서 image 1·2·3에 대응한다. 실행 기록에는 실제 파일명·해시와 함께 번호를 적는다.

| 문항 | 유형 | 화면비 | 최초 입력과 한 번의 출력 요청 |
|---|---|---|---|
| C01 얼굴과 자연광 | T2I | 4:5 | 텍스트 → 1장 |
| C02 다섯 인물의 공간 | T2I | 3:2 | 텍스트 → 1장 |
| C03 전완 물구나무 | T2I | 4:5 | 텍스트 → 1장 |
| C04 유리병과 손 | R2I | 4:5 | 향수병 참조 1장 → 1장 |
| C05 한글 전시 포스터 | T2I | 4:5 | 텍스트 → 1장 |
| C06 바람과 반투명 천 | T2I | 3:2 | 텍스트 → 1장 |
| C07 인물·의상·오브제 | R2I | 4:5 | A 인물, B 재킷, C 오브제 → 1장 (변형 `C07-AB`: A 인물, B 재킷) |
| C08 얼굴이 유지되는 재조명 | I2I | 원본 비율 | 반신 원본 1장 → 1장 |
| C09 네 번의 수정 | I2I | 원본 비율 | 반신 원본 1장, 4턴을 이어 실행 → 4장 |
| C10 연속 스틸과 세로 확장 | R2I, 이어 I2I | 와이드 16:9, 확장 9:16 | 인물·장소 참조 → 독립 3장, 정면 컷 확장 → 1장 |

이미지 입력은 사용이 허용된 파일로 고정하고 같은 순서로 제출한다. 한 모델에서 핵심 10개를 한 번씩 모두 실행하면 출력 요청은 16장이다. 이 수에는 입력 준비와 재시도, 에디토리얼 선택 문항이 포함되지 않는다. C10에서 세로 확장만 지원하지 않으면 독립 3샷의 공통 평가와 확장 미지원 상태를 기록한다.

### C01 · 얼굴과 자연광

```text
An intimate chest-up editorial portrait of a Korean woman in her early thirties turning toward a friend just out of frame. Keep the camera at eye level and leave a little room in the direction of her gaze. Her eyes show a moment of recognition and her lips are just beginning to part. A large window at camera left shapes the cheek and lets the far side fall gently into shadow. Keep the natural variation in her skin, the fine detail around the eyes and a few soft strands from a loose low knot. A slate-blue wool jacket frames an ivory rib-knit neckline, with one small brushed-silver earring. Muted plum in the distant wall gives the skin a warm counterpoint.
```

눈과 입이 같은 순간으로 읽히는지, 가까운 볼의 명암이 피부 입체감을 살리는지, 니트와 울이 구분되면서 얼굴이 먼저 보이는지 본다. (구 ED01과 같은 문구)

### C02 · 다섯 인물의 공간

```text
One wide photograph of exactly five adult performers waiting for rehearsal on a single long brushed-aluminum bench. Put the bench slightly left of center on a broad gray stage. From left to right, show a person in an ink work jacket with elbows on knees, a person in a plum track top sitting upright, a person in chalk denim turning to listen, a person in a moss knit resting one ankle over the opposite knee, and a person in a rust coat at the far end with both feet down. These are five distinct people, seated at believable intervals along one seat. Keep enough floor in frame to read the bench supports, each person's contact shadow and a diagonal seam in the stage. Late warm light rakes across one end while the rest falls into cool gray.
```

### C03 · 전완 물구나무

```text
A full-length editorial photograph of an adult dancer balanced in a forearm stand on pale terrazzo. Both forearms and elbows are planted, with the head clear of the floor and the shoulders stacked over the elbows. Both feet are off the wall, one leg reaching upward and the other bent slightly at the knee. Keep the entire pose and a clear gap to the wall in frame. The dancer wears a matte graphite sleeveless top and deep-plum running shorts. Broad daylight from the side describes the tension in the shoulders and the folds at the hip. Let the pale studio fall away beyond the body so the support points and long curve of the pose stay readable.
```

### C04 · 유리병과 손

입력은 향수병 정면 또는 삼사분면 사진 한 장이다. 라벨·뚜껑·병의 어깨가 가려지지 않은 파일을 고른다.

```text
Use the supplied photograph for the perfume bottle's outline, glass color, cap and label. Make a close product campaign photograph in which one adult hand holds the same bottle a few centimeters above a low brushed-silver plinth. Set the grip around the lower sides so the fingers leave the label visible. A narrow light source at camera left traces the edges of the smoked glass and puts a faint, coherent reflection of the base and fingertips directly below. Use a soft ink-blue background with enough contrast to separate the cap from the surrounding dark tones. Preserve the exact visible label and the product's proportions. Keep the whole bottle and hand contact in frame.
```

### C05 · 한글 전시 포스터

```text
Design a vertical exhibition poster on an ink-blue field. Place the Korean title "비 오는 날의 작은 발견" at the upper left in large, crisp ivory type. Beneath the title, place a single close photograph of rain beads over a translucent acrylic panel, with one oblique band of pale light. Align these two smaller lines on the same left edge below the photograph: "2027.04.09–04.25" and "성수 아카이브 홀". Keep the exact strings and use the title, date and place at distinct scale. Allow a broad dark margin around the photograph and leave the right edge quiet. Use these three lines as the only printed text.
```

### C06 · 바람과 반투명 천

```text
A wide fashion editorial on a white rooftop set built from two low plaster steps and a shallow pool. A dark-skinned woman with close-cropped silver hair sits sideways on the upper step, one palm flat on the plaster and one heel touching the water. Her matte midnight-blue column dress ends above the ankle. Behind her, one long sheet of translucent apricot organza lifts diagonally on the wind, changing from pale peach in a single layer to deep coral where it folds over itself. Keep the fabric clear of the face. Low side sunlight traces the waterline and the edge of her cheek. Leave open pale sky above the figure so the fabric reads as one deliberate gesture.
```

오간자 한 장의 투과·겹침, 얼굴과 천의 가림 관계, 손·발의 지지와 물 접촉, 흰 공간 안에서 색이 차지하는 비중을 본다. 피부·직물·물의 재질 차이는 `MAT-FLAT`로 기록할 수 있다. (구 ED03과 같은 문구)

### C07 · 인물·의상·오브제

입력 A는 얼굴·헤어가 보이는 인물, B는 칼라·여밈·밑단이 보이는 재킷, C는 정면이나 삼사분면에서 찍은 손바닥 크기의 금속 오브제다. B에 착용자가 있어도 재킷만 전달 대상으로 삼는다.

```text
Use image A for the adult subject's face, skin tone and hair. Use image B for the jacket's collar, seams, closure and fabric. Use image C for the handheld metal object's geometry, finish and scale. Photograph the subject at mid-thigh length on a pale stone gallery stair landing. They look toward someone below frame with a small, unforced smile and hold the object lightly at waist height in one hand. Dress the subject in the jacket from B with straight ink trousers. Keep the face, jacket front and object unobstructed. An overhead skylight shapes one cheek and a narrow reflection on the object. Use A's identity with B's jacket and C's object. Leave any other garment, wearer, jewelry or setting from the reference images out of the scene.
```

**변형 `C07-AB` · 얼굴과 의상 두 참조 (구 ED05)**

오브제 없이 얼굴과 옷 참조의 역할 분리만 볼 때 쓴다. A의 원래 옷과 B의 재킷을 쉽게 구분할 수 있는 쌍을 고른다. B에 착용자가 있다면 그 인물과 배경은 전달 대상에서 제외한다.

```text
Use image A for the adult subject's face, skin tone and haircut. Use image B for the jacket's cut, collar, seams, closure and fabric only. Create a new three-quarter-length portrait on a quiet stair landing at a design exhibition. The subject rests the back of one hand on a pale stone rail and looks down the steps with a barely visible smile. Style the jacket with straight ink trousers and keep its front closure and lower edge visible. A broad skylight shapes one cheek and catches the jacket's texture. Preserve the identity of A through the new expression and viewpoint. Exclude the original outfit from A and any wearer, accessories, other garments or setting from B.
```

얼굴형·헤어·피부색이 A에서 유지되는지, B의 옷 구조와 재질이 남는지, 기존 옷이나 의상 참조의 착용자가 따라오는지(`REF-LEAK`) 확인한다. 손과 난간의 접촉과 새 장면의 연출은 참조 전달과 별도로 관찰한다.

### C08 · 얼굴이 유지되는 재조명

원본은 흐린 창빛을 받은 반신 사진 한 장이다. 눈·얼굴 윤곽·헤어라인·옷의 겹침이 보이는 원본을 고른다.

```text
Relight the supplied portrait as if late-afternoon sunlight is coming from the existing window position. Let warm light reach the near cheek and jacket shoulder while the far cheek stays in a softer neutral shadow. Make the new shadow direction consistent across face, hair, fabric and the room. Keep the same person, exact expression and gaze, pose, garment cut and color, background objects, camera position and crop. Use the change in light to reveal the existing skin tone and the rib-knit detail at the neckline.
```

### C09 · 네 번의 수정

원본은 회백색 회벽 앞에서 작은 제품을 든 반신 사진 한 장이다. 원본의 재킷 칼라·봉제선과 손이 식별되어야 한다. 아래 문구를 한 번에 하나씩 제출하고, 매 턴 직전의 출력을 다음 입력으로 사용한다. 새 반복은 같은 원본에서 시작한다. 마지막 회벽은 묘사한 외관과 구성의 복원을 평가한다.

**1 · 배경**

```text
Replace the pale limewash wall behind the subject with dark walnut panels with a fine vertical grain. Keep the original lighting direction, framing, the person and their pose, face and hair, jacket, and the product in their hand. Keep the panel lines behind the subject's silhouette.
```

**2 · 재킷 색**

```text
Change only the jacket fabric to muted verdigris green. Preserve the jacket's cut, closure, folds, seams and material. Keep the dark walnut wall, the person and their expression, the hand and product, the framing and the existing light.
```

**3 · 제품**

```text
Replace only the handheld product with a closed cobalt-blue ceramic compact, a shallow square case with softly rounded corners. Adjust the fingers only where contact with the new case requires it. Keep the dark walnut wall, verdigris jacket, the person's face, expression, hair and body pose, the crop and lighting.
```

**4 · 배경 복원**

```text
Restore a matte pale-gray limewash wall with gentle, fine plaster variation in place of the walnut panels. Keep the subject's position and silhouette against the wall. Preserve the verdigris jacket with its current seams and the cobalt ceramic compact in the current grip, along with the face, expression, hair, framing and light direction.
```

### C10 · 연속 스틸과 세로 확장

첫 세 컷의 입력은 A 인물의 전신 사진, B 갤러리 출입구 사진이다. A는 얼굴·헤어·아우터의 칼라와 여밈·허리 아래 착장이 함께 보이는 사진, B는 문과 문턱·바깥과 안의 구분이 읽히는 사진을 고른다. 첫 세 컷은 매번 같은 A와 B를 넣어 독립적으로 생성한다. 네 번째는 정면 컷의 실제 출력만 편집 입력으로 사용한다.

**정면 16:9**

```text
Use A for the subject's identity, hair and full outfit, including the jacket collar and closure, trouser fit and any shoes visible in A. Use B for the gallery entry and the position of its door and threshold. Photograph the subject full-length from inside the gallery as they step toward the camera across the threshold. Use cool light at the exterior and one soft amber practical just inside the doorway. Keep the door geometry and wardrobe details readable and place the subject slightly below center. One wide still.
```

**측면 16:9**

```text
Use A for the same subject's identity, hair and outfit. Use B for the same gallery entry, door and threshold. Photograph the subject full-length from the side at the instant of crossing from the cool exterior into the gallery. Show the leading foot just inside with the trouser pleat following its movement. Keep the same soft amber practical just inside the doorway, gallery geometry and jacket collar, closure and hem. One wide profile still.
```

**후면 16:9**

```text
Use A for the subject's hair, body proportions and outfit. Use B for the same gallery entry, door and threshold. Photograph the subject full-length from behind, looking from outside into the gallery as they cross the threshold. Keep the same jacket length and collar, trouser silhouette and hairstyle. Place the soft amber practical just inside and retain the cool exterior light. Let the back of the head remain visible while the face is out of view. One wide rear still.
```

**정면 컷을 세로로 확장 9:16**

```text
Extend the supplied wide still to a vertical poster crop by keeping its full original width centered and adding new scene area above and below it. Continue the doorway and pale wall upward and the same floor surface downward. Reserve quiet open space above the subject for later copy. Preserve the supplied area, including the subject's scale, face, wardrobe, pose, threshold, and existing light. Keep the output free of printed copy.
```

연속 스틸에서는 입구 방향·헤어·옷의 닫힘과 밑단을 함께 본다. 후면은 보이는 특징으로만 관찰한다. 세로 버전은 정면 출력과 비교해 원본 영역과 추가 영역의 이음새, 카피 공간을 본다.

## 기존 시험과의 경계

| C 실행문 | 겹쳐 보이는 시험 | 다른 점 · 채점이 필요할 때 |
|---|---|---|
| C08 재조명 | I09 리라이트 | 장면이 다르다. 점수는 I09로 |
| C09 네 번의 수정 | I13 누적 편집 체인 | C09는 **마지막 턴에 이전 배경 복원**(되돌리기)을 본다. I13은 열화 측정. 점수는 I13으로 |
| C10 연속 스틸 | R01·R02·R08 | 출입구 방향·옷 닫힘 위치의 연속. 연속성 매트릭스 축으로 기록 |
| C10 세로 확장 | DW06 세로 네이티브, I07·WF07 아웃페인팅 | C10은 **16:9 출력을 9:16으로 확장**, DW06은 처음부터 세로 구도. 원본 영역 보존은 `CANVAS-CHANGE`·`BG-CHANGE`로 |
| C07·C07-AB | R13 다중 참조 | R13은 인물+공간+제품, C07은 인물+의상(+오브제). 점수는 R13으로 |
| 의상 교체 | I10(고정 팩), WF01 | 구 ED04는 I10과 같은 능력이라 통합하지 않았다. 패션 목적이면 I10 관찰에 칼라와 목 사이 여유·절개·광택 방향·소매 끝을 추가로 적는다(문구는 바꾸지 않는다) |
