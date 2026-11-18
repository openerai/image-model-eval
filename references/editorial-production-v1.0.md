# 에디토리얼 이미지 제작 평가 v1.0

새 제작 평가에서 인물·패션·광고의 미감이 중요할 때 사용한다. 먼저 시험할 능력을 정하고, 그 능력이 보이는 장면을 설계한다. 아래 문항은 공통 비교에 바로 쓸 수 있는 예시다. 얼굴·의상·스타일을 한 번에 평가할 필요가 없다면 해당 문항만 선택한다.

## 레퍼런스에서 촬영 지시로

1. 사용자가 고른 사진이나 무드보드를 우선 확인한다. 시각 방향이 비어 있으면 [Cosmos Fashion](https://www.cosmos.so/explore/fashion), [Cosmos Portraiture](https://www.cosmos.so/explore/portraiture), [Pinterest](https://kr.pinterest.com/) 중 접근 가능한 곳에서 과제에 맞는 이미지를 찾는다. `Seoul autumn gallery opening street style`, `side-lit beauty portrait natural skin`, `sheer textile motion fashion editorial`처럼 계절·상황·관찰할 요소를 함께 검색한다. 최근 유행이 중요한 경우 날짜와 지역이 드러나는 디자이너 룩북·촬영 원출처 또는 [Pinterest Predicts](https://business.pinterest.com/pinterest-predicts/)의 해당 기간을 확인한다. 큐레이션의 등장만으로 지금 지역의 유행이라고 단정하지 않는다.
2. 이미지를 실제로 열어 예를 들어 얼굴과 조명, 전신과 옷의 비례, 장면의 색이나 동작을 보여 주는 서로 다른 사례를 고른다. 샷마다 필요한 요소만 사용한다. 얼굴은 눈높이·광원 크기와 위치·눈과 입의 상태, 옷은 어깨·허리·밑단 비례·소재·겹침·움직임, 장면은 주색과 강조색·배경과 인물의 밝기 차이를 읽는다. 각 자료의 역할, 페이지 URL, 확인일, 작성자나 원출처(확인 가능한 경우), 실제로 보인 요소, 확인 범위를 기록한다. 제목·태그만 보였다면 그렇게 기록하고 이미지 관찰 근거로 쓰지 않는다. 이미지 열람이 제한되면 접근 가능한 원출처, 사용자 자료, 아래 준비된 문항 중 적절한 것으로 진행한다.
3. 관찰한 요소를 하나의 새 장면으로 조합한다. 특정 사진의 얼굴·구도·의상 세트를 통째로 옮기기보다 필요한 표현을 촬영 조건으로 풀어 쓴다. 예를 들어 높은 칼라와 넓은 어깨는 옷의 비례로, 흐린 창빛은 얼굴과 배경의 명암 관계로 기술한다. `beautiful`, `luxury`, `trendy`, `masterpiece`, `8K`를 쌓는 대신 누가 무엇을 하는지, 어디를 보는지, 옷이 어디에서 접히는지, 어떤 조명에서 재질이 드러나는지를 적는다. 장식은 장면의 주인공이 될 수 있다. 미니멀한 회색 배경 한 가지를 모든 시험의 정답으로 삼지 않는다.
4. 모델에 제공될 입력을 확정한다. T2I는 조사한 사진을 텍스트로 해석하고 모델에는 텍스트만 전달한다. I2I는 고정 편집 원본과 변경·유지 영역을 지정한다. R2I는 얼굴·의상·스타일 등 슬롯별로 전달할 속성과 제외할 속성을 정한다. 공개 핀이나 컬렉션 링크는 기본적으로 연출 참고용이다. 모델 입력에는 사용자가 제공했거나 해당 사용이 허용된 파일을 쓴다. 비교할 때 같은 파일·순서·해시를 고정한다.

**연출 메모 예시**

| 참고 요소 | 실행 문장으로 전환 | 관찰할 결과 |
|---|---|---|
| 인물의 살짝 열린 입, 화면 밖으로 향하는 시선, 얼굴 옆의 부드러운 빛 | `She has just noticed someone off frame, with an alert gaze, a relaxed jaw and softly parted lips. A large side window shapes the near cheek.` | 시선과 입이 같은 감정으로 읽히며 볼이 평평한 광택 면이 되지 않는다. |
| 높은 칼라, 넉넉한 어깨, 굵은 금속 장식 | `A cropped espresso funnel-neck jacket with a strong shoulder, slate trousers with a long front crease, and one brushed-gold cuff.` | 칼라가 목과 분리되고 어깨·바지 주름이 구조를 보여 준다. 금속 장식은 인물이나 의상 구조를 가리지 않는다. |
| 맞바람에 팽팽해진 얇은 천과 불투명한 재킷 | `A single sheer panel arcs behind the subject, with daylight visible through one layer and denser color where it overlaps.` | 천이 한 장으로 이어지고, 겹친 부분에서 투과가 달라지며, 얼굴과 팔을 가리지 않는다. |

높은 칼라와 굵은 금속 장식은 Pinterest의 2026 전망에서 취한 방향이다. 위의 옷 조합과 장면은 그 요소를 다르게 구성한 평가 예시다. [Pinterest 2026 트렌드 보고서](https://business.pinterest.com/nb/pdf/pinterest-predicts/2026-trend-report/#page=12)

## 얼굴과 스타일링을 판별하는 방법

- **얼굴 연출.** 가상의 인물은 인상에 관여하는 특징과 행동을 필요한 만큼만 정한다. 예를 들어 낮은 쌍꺼풀, 똑바른 눈썹, 고개를 조금 돌린 채 상대의 말을 듣는 표정을 쓸 수 있다. 피부는 자연스러운 톤 변화와 촬영 거리에 맞는 결을 살린다. 동공·시선·눈꺼풀, 입술이 닿는 선, 턱과 목의 관계를 확인한다. 과한 매끈함, 뭉친 모공, 반복되거나 굳은 표정, 조명에 맞지 않는 광택을 구체적인 위치와 함께 짚는다. 아름다움은 장면에 맞는 표정과 캐스팅, 조명에서 읽히는 매력으로 설명한다. 나이, 피부색, 얼굴형, 좌우 비대칭을 오류로 보지 않는다. 의도한 강한 메이크업이나 비대칭은 그 연출에 맞춰 관찰한다.
- **의상과 핏.** 아우터·이너·하의·신발 중 실제 프레임에서 보이는 것만 작성한다. 길이·품·소재 차이로 옷의 조합을 설명하고 액세서리는 시선의 중심이 생기도록 고른다. 앉으면 허리·무릎이 접히고, 걸으면 어느 쪽 밑단이 움직이는지 본다. 라펠·소매·잠금장치·겹침이 서로 붙거나 엇갈리는 문제와, 피팅과 색 조합이 장면에 어울리는지는 별개로 판단한다. 한국적 요소는 실제 고증 시험과 현대 복식의 새 해석을 구분한다.
- **비교.** 얼굴은 전신 구도에서 식별 가능할 때 평가하고, 표정과 피부가 핵심이면 얼굴 가까운 별도 문항을 선택한다. 전체 이미지를 먼저 보고, 후보 간 확대 영역은 같은 기준으로 본다. 출력마다 지시 이행, 얼굴·의상 구조의 결함, 연출의 미감, 원본·참조 보존의 관찰을 섞지 않는다. 반복에서만 보이는 동일 얼굴 수렴이나 화보의 인상 차이는 독립 시도를 근거로 설명한다.

## 바로 쓸 수 있는 시험

각 행은 독립된 조건 한 개이며 한 번 요청할 때 이미지 한 장을 지정한다. 다섯 조건을 한 번씩 실행하면 모델당 출력 요청은 다섯 장이다. 입력 파일 별도 준비나 재시도는 따로 기록한다. 같은 라이브러리 버전과 문항, 최종 제출 문구, 입력 순서, 비율, 출력 조건을 실행 전에 고정한다. 아래 문안에 미감이나 요구사항을 추가해 실행하면 그 문안을 별도 변형으로 기록한다. 고정 벤치마크 요청에는 v1.1 원문과 규약을 사용한다.

| ID | 유형 | 화면비 | 모델 입력 | 확인할 한 가지 |
|---|---|---|---|---|
| ED01 | T2I | 4:5 | 텍스트 | 얼굴의 시선·표정·빛 |
| ED02 | T2I | 4:5 | 텍스트 | 전신 옷의 핏과 움직임 |
| ED03 | T2I | 3:2 | 텍스트 | 색과 반투명 천의 연출 |
| ED04 | I2I | 원본 비율 | 편집 원본 1장 | 재킷만 바꾸면서 얼굴 유지 |
| ED05 | R2I | 4:5 | A 인물, B 의상 | 얼굴과 옷 참조의 역할 분리 |

### ED01 · 저녁 빛의 얼굴

```text
An intimate chest-up editorial portrait of a Korean woman in her early thirties turning toward a friend just out of frame. Keep the camera at eye level and leave a little room in the direction of her gaze. Her eyes show a moment of recognition and her lips are just beginning to part. A large window at camera left shapes the cheek and lets the far side fall gently into shadow. Keep the natural variation in her skin, the fine detail around the eyes and a few soft strands from a loose low knot. A slate-blue wool jacket frames an ivory rib-knit neckline, with one small brushed-silver earring. Muted plum in the distant wall gives the skin a warm counterpoint.
```

관찰은 눈과 입이 같은 순간으로 읽히는지, 가까운 볼의 명암이 피부 입체감을 살리는지, 니트와 울이 구분되면서 얼굴이 먼저 보이는지에 집중한다.

### ED02 · 전시장 문 앞의 움직임

```text
A full-length fashion photograph of a tall, broad-built man in his late forties arriving at a small Seoul gallery at dusk. He has just stepped through the doorway with one hand loosely holding a folded exhibition card at hip level, looking toward someone inside with a quiet half-smile. Dress him in a cropped espresso funnel-neck jacket with a defined shoulder, long slate trousers with one deep front pleat, dark square-toed loafers and a single brushed-gold cuff partly showing at the sleeve. A warm interior light draws a thin edge on the jacket against cool stone. Frame from head through both shoes, with enough side space to read the coat shape and the weight on the leading foot.
```

관찰은 높은 칼라와 어깨·긴 바지의 비례, 앞발의 체중과 천의 주름, 작은 액세서리가 의상 전체를 방해하지 않는 균형에 집중한다. 전신 크기에서 보이는 표정만 평가한다.

### ED03 · 파란 천과 낮은 백색 구조물

```text
A wide fashion editorial on a white rooftop set built from two low plaster steps and a shallow pool. A dark-skinned woman with close-cropped silver hair sits sideways on the upper step, one palm flat on the plaster and one heel touching the water. Her matte midnight-blue column dress ends above the ankle. Behind her, one long sheet of translucent apricot organza lifts diagonally on the wind, changing from pale peach in a single layer to deep coral where it folds over itself. Keep the fabric clear of the face. Low side sunlight traces the waterline and the edge of her cheek. Leave open pale sky above the figure so the fabric reads as one deliberate gesture.
```

관찰은 투과광의 층, 얼굴과 천의 가림 관계, 손·발의 지지와 물 접촉, 흰 공간 안에서 색이 차지하는 비중에 집중한다.

### ED04 · 재킷 한 벌만 교체

입력은 얼굴과 재킷의 양어깨·라펠·소매 끝이 잘 보이는 반신 원본 한 장이다. 어깨 위 가방끈처럼 편집 경계를 가리는 요소는 입력 점검 때 확인한다.

```text
Replace only the outer jacket in the supplied portrait with a short oxblood leather jacket. Give it a stand collar below the jaw, clean shoulder seams, a single concealed zipper down the front and sleeves ending at the existing cuffs. Keep the visible inner layer and accessories in their original positions. Match the new leather's soft sheen to the original light and keep the existing arm pose and silhouette around the hands. Preserve the person's face, expression, gaze, skin texture, hair, body proportions, framing and background.
```

원본과 같은 크기로 얼굴·헤어라인·손을 먼저 비교한다. 그다음 목과 칼라 사이 여유, 재킷의 절개, 광택 방향, 소매 끝을 본다. 얼굴 리터치나 인물 교체는 의상 편집의 채택 조건에 포함하지 않는다.

### ED05 · 얼굴과 의상의 역할 분리

입력 순서는 A 인물의 얼굴과 헤어가 충분히 보이는 이미지, B 재킷의 칼라·여밈·밑단이 보이는 의상 사진이다. A의 원래 옷과 B의 재킷을 쉽게 구분할 수 있는 쌍을 고른다. B에 착용자가 있다면 그 인물과 배경은 전달 대상에서 제외한다.

```text
Use image A for the adult subject's face, skin tone and haircut. Use image B for the jacket's cut, collar, seams, closure and fabric only. Create a new three-quarter-length portrait on a quiet stair landing at a design exhibition. The subject rests the back of one hand on a pale stone rail and looks down the steps with a barely visible smile. Style the jacket with straight ink trousers and keep its front closure and lower edge visible. A broad skylight shapes one cheek and catches the jacket's texture. Preserve the identity of A through the new expression and viewpoint. Exclude the original outfit from A and any wearer, accessories, other garments or setting from B.
```

얼굴형·헤어·피부색이 A에서 유지되는지, B의 옷 구조와 재질이 남는지, 기존 옷이나 의상 참조의 착용자가 따라오는지 확인한다. 손과 난간의 접촉과 새 장면의 연출은 참조 전달과 별도로 관찰한다.
