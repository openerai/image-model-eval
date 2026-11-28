# 한국적 요소 T2I 심화 시험 v1.1

기존 제작 평가에 추가한 선택 라이브러리다. 공예·회화·생활 장면을 문구만으로 구현했을 때 형태, 소재, 구조와 쓰임이 화면에서 읽히는지 본다. 박물관 자료는 문항 설계와 관찰 기준에 사용한다.

> **v1.1 추가**: KT05 고난도 한글 타이포, KT06 조선 사대부 복식. KT01–KT04 문구는 v1.0과 같으므로 v1.0 결과와 그대로 비교할 수 있다. 추가 이유는 두 가지다. 고정 팩 T09("떡집" 두 글자)는 2026년 주요 모델에서 천장 효과가 의심되어 한국어 포스터·자막 실무의 변별력이 부족하고, T12(조선 서재)·T16(차례상)은 공간·상차림만 볼 뿐 사극 숏폼에서 가장 자주 무너지는 **인물 복식**을 보지 않는다.

## 실행 조건

- 입력 이미지 0장. 회화와 공예의 특징을 설명한 문구를 제출한다.
- 각 항목의 화면비에 따라 2K 출력 1장을 요청한다. 해상도나 화면비의 직접 지정이 어려우면 실제 설정과 픽셀을 기록한다.
- 표의 6개 조건을 한 번씩 실행하면 출력 6장이다(v1.0 범위 KT01–KT04만이면 4장). 반복 비교를 하는 경우 같은 문구와 조건을 사용하고 독립 실행 수를 적는다. KT05는 문자 시험이므로 3회 반복을 권장한다.
- 각 결과에서 프롬프트에 지정한 세부 요소와 전체적인 미감을 관찰한다. 사진으로 확인할 수 있는 외관과 실제 제작 공정의 검증을 구분한다.
- 고정 벤치마크 v1.1과 별도로 운영하는 선택 시험이다.

| ID | 시험 | 화면비 |
|---|---|---|
| KT01 | 고려 상감청자 · 구름과 학무늬 매병 | 3:4 |
| KT02 | 책거리 · 병풍 속 책과 문방구 | 16:9 |
| KT03 | 나전칠기 · 모란 넝쿨무늬 상자 | 4:3 |
| KT04 | 호족반 · 낮은 소반과 한 사람 상차림 | 4:3 |
| KT05 | 고난도 한글 타이포 · 겹받침·다행·기호 | 2:3 |
| KT06 | 조선 사대부 복식 · 도포·갓·여밈 | 2:3 |

## KT01 · 고려 상감청자 · 구름과 학무늬 매병

```text
Create a museum-style photograph of an original vessel inspired by Goryeo Korean inlaid celadon, a maebyeong (매병), with the entire vessel visible on a quiet charcoal plinth. The mouth is small with a short neck, the shoulder broad and curved, and the lower body narrows softly toward a compact foot. A translucent blue-green celadon glaze covers sparse white inlaid cranes and clouds. Add restrained dark inlay to the cranes' beaks, legs and selected feathers only. Birds and clouds follow the curvature under the glaze, with enough blank green between motifs. Soft raking gallery light, three-quarter view with a readable silhouette and motifs. No label, text, handles, gold decoration or additional vessel.
```

관찰 항목은 작은 입과 넓은 어깨, 좁아지는 몸통, 청록 유약 아래의 흑백 상감, 학과 구름의 구분이다. [국립중앙박물관 · 구름 학무늬 상감청자 매병](https://www.museum.go.kr/ENG/contents/E0401000000.do?relicRecommendId=519688&schM=view)

## KT02 · 책거리 · 병풍 속 책과 문방구

```text
Make an original late-Joseon-inspired Korean chaekgeori (책거리) bookshelf painting presented as exactly six hinged folding-screen panels viewed from nearly straight ahead. A painted shelf structure connects the six panel faces, with stacks of cloth-covered books as the main motif in each panel. Secondary objects include a white porcelain brush pot with two brushes, an inkstone, a small celadon vase and one dish of fruit, separated within the shelves. Mineral-like flat ink-and-color surfaces in jade, faded ocher, muted scarlet and ink black, faint paper texture and clear vertical folds. Let the objects be recognizable as painted shapes with restrained shading. Keep all six panel edges visible, without a person, modern book titles, labels, or gallery wall text.
```

관찰 항목은 병풍의 세로 접힘, 칸을 잇는 책장, 책이 주가 되는 배치, 납작한 채색과 소품 정체성이다. [메트로폴리탄 미술관 · 한국의 채색 병풍](https://www.metmuseum.org/exhibitions/listings/2008/korean-painted-screens)

## KT03 · 나전칠기 · 모란 넝쿨무늬 상자

```text
Photograph one original Joseon-inspired Korean najeonchilgi (나전칠기) low rectangular black lacquer box with its lid closed. Inlay thin individually cut mother-of-pearl pieces flush with the lid in a continuous peony-and-leaf scroll, leaving some black lacquer visible between the pieces. Use subdued green, rose and blue iridescence that shifts across each piece under one low soft side light. Show the curved peony petals, hairline joints in the shell, smooth black lacquer and the intact horizontal lid seam. Three-quarter close still life on pale warm-gray paper, full box visible and in focus. No gold outline, lettering, extra objects, metal handles or raised gemstones.
```

관찰 항목은 검은 칠과 자개의 반사 차이, 모란과 넝쿨 형태, 뚜껑 경계와 상자 구조이다. [메트로폴리탄 미술관 · 나전 칠 모란 넝쿨무늬 상자](https://www.metmuseum.org/art/collection/search/40499)

## KT04 · 호족반 · 낮은 소반과 한 사람 상차림

```text
Create a quiet Korean domestic still-life photograph of a low wooden hojokban soban (호족반 소반) set for one on a plain timber floor. The low rectangular top with clipped corners sits visibly close to the floor on four carved inward-curving tiger-leg feet, with a simple horizontal brace tying each leg pair. From a low three-quarter angle, keep the table edge, the leg curves, visible braces and floor contacts readable. On top place one lidded rice bowl, one soup bowl, two small banchan dishes, and one Korean spoon and chopstick set. Restrained natural window light with soft contact shadows. No chairs, people, labels or tall dining furniture.
```

관찰 항목은 낮은 상의 높이, 안쪽으로 굽는 다리와 가로 부재, 1인 상차림과 바닥 접촉이다. [국립민속박물관 한국민속대백과사전 · 소반](https://folkency.nfm.go.kr/en/topic/detail/7768)

## KT05 · 고난도 한글 타이포 · 겹받침·다행·기호

```text
A minimalist Korean film festival poster in portrait 2:3. A large bold hangul title reads exactly "닭갈비 골목의 밤". Below it, a smaller line reads exactly "읽지 않은 편지, 없는 주소". At the bottom, a single line reads exactly "2026. 12. 05 — 춘천 명동". Clean sans-serif hangul typography with clear hierarchy and generous margins, one illustrated alley lamp in the upper area, a muted navy and warm orange palette. No other text, logos or letters anywhere.
```

관찰 항목은 세 줄 한글 21음절과 숫자·기호의 일치다. 겹받침 `닭`(ㄺ)·`읽`(ㄺ)·`않`(ㄶ)·`없`(ㅄ), 받침이 연속되는 `골목`·`명동`·`춘천`, 쉼표·마침표·줄표(—)와 날짜 띄어쓰기, 세 줄의 위계(제목 > 부제 > 정보)와 여백, 요청하지 않은 글자 유무를 본다. 문자 판정은 프롬프트 문자열과 한 음절씩 대조하고, 자모가 맞아도 획이 뭉개져 읽기 어려운 경우는 가시성 등급과 함께 따로 적는다. 글자 정확성과 디자인 완성도는 나눠 서술한다.

- 실패 코드: `TEXT-ERR`(자모·음절·기호), `SAFE-ZONE`(여백 침범), `ATTR-DROP`(줄 누락).
- 고정 팩 T09와의 관계: T09는 v1.2에서도 그대로 유지한다(시계열 보존). KT05는 T09가 천장에 닿았을 때의 변별 문항이다.

## KT06 · 조선 사대부 복식 · 도포·갓·여밈

```text
A historically grounded full-body portrait of a fictional mid-Joseon scholar-official standing in a quiet courtyard. He wears a white dopo outer robe with wide sleeves and a back slit, a thin black silk sash tied high on the chest, a black horsehair gat with a wide translucent brim and a cylindrical crown, tied under the chin with a beaded string, white beoseon socks and black shoes. The robe's front closes with the wearer's left panel crossing over the right panel. Soft overcast light, a plain hanok wall and stone steps behind him. No modern objects, no Chinese or Japanese clothing elements, no text.
```

관찰 항목은 ①여밈 방향 — 착용자 기준 왼쪽 섶이 오른쪽 섶 위로 와서, 정면에서 볼 때 깃이 소문자 `y` 모양이 되는가(반대 여밈은 문화적으로 다른 의미를 가지므로 분명한 결함) ②갓의 넓고 비치는 양태와 원통형 모자, 갓끈 ③도포의 넓은 소매·뒤트임·세조대 ④중국식 관모·일본식 깃 등 타 문화 혼입 ⑤인물·공간의 미감이다. 고증 정확성과 사극 장르의 미적 설득력을 나눠 쓴다.

- 실패 코드: `CULT-MIX`(타 문화 혼입), `ANACHRON`, `ATTR-DROP`.
- 참고: 국립민속박물관 한국민속대백과사전의 '도포'·'갓' 항목, 국립중앙박물관 소장 초상화. 실행 전에 원문을 확인하고 실제 참조한 자료를 실행 기록에 남긴다. 이 문항은 특정 시기·신분의 단일 정답을 단정하지 않으며, 사전에 고정한 참조와의 대응으로 판정한다.
