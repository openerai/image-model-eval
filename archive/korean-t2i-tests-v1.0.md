# 한국적 요소 T2I 심화 시험 v1.0

기존 제작 평가에 추가한 선택 라이브러리다. 공예·회화·생활 장면을 문구만으로 구현했을 때 형태, 소재, 구조와 쓰임이 화면에서 읽히는지 본다. 박물관 자료는 문항 설계와 관찰 기준에 사용한다.

## 실행 조건

- 입력 이미지 0장. 회화와 공예의 특징을 설명한 문구를 제출한다.
- 각 항목의 화면비에 따라 2K 출력 1장을 요청한다. 해상도나 화면비의 직접 지정이 어려우면 실제 설정과 픽셀을 기록한다.
- 표의 4개 조건을 한 번씩 실행하면 출력 4장이다. 반복 비교를 하는 경우 같은 문구와 조건을 사용하고 독립 실행 수를 적는다.
- 각 결과에서 프롬프트에 지정한 세부 요소와 전체적인 미감을 관찰한다. 사진으로 확인할 수 있는 외관과 실제 제작 공정의 검증을 구분한다.
- 고정 벤치마크 v1.1과 별도로 운영하는 선택 시험이다.

| ID | 시험 | 화면비 |
|---|---|---|
| KT01 | 고려 상감청자 · 구름과 학무늬 매병 | 3:4 |
| KT02 | 책거리 · 병풍 속 책과 문방구 | 16:9 |
| KT03 | 나전칠기 · 모란 넝쿨무늬 상자 | 4:3 |
| KT04 | 호족반 · 낮은 소반과 한 사람 상차림 | 4:3 |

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
