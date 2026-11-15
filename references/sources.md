# 참고한 공개 평가 관점

기존 C계열 테스트 장면과 서술 지침은 자체 작성했다. 고정 T/I/R 팩은 사용자가 제공한 「AI 이미지 모델 평가 프롬프트 팩 v1.0」을 원본 보존하고 v1.1 실행 규약으로 통합한 자료다. 아래의 평가 관점을 참고하되 데이터셋·프롬프트·코드를 복사하거나 공식 점수를 재현한다고 주장하지 않는다. 데이터·코드 도입 전 해당 버전의 라이선스, 의존성, 비용, API 지원을 따로 확인한다.

- **GenEval** — https://github.com/djghosh13/geneval
  개수·색·위치·속성 연결의 지시 준수 관점. 미학·브랜드 정확성의 대리 지표로 쓰지 않는다.
- **GIE-Bench** — https://arxiv.org/abs/2505.11493
  지시한 편집과 비대상 보존을 분리하는 관점. 본 스킬은 해당 공식 실행기/점수를 구현하지 않는다.
- **ImgEdit multi-turn** — https://github.com/PKU-YuanGroup/ImgEdit/blob/main/Benchmark/Multiturn/Multiturn_readme.md
  순차 수정, 이전 조건 기억, 되돌리기를 참고. 자체 실무 장면으로 변형했다.
- **GEditBench v2** — https://arxiv.org/abs/2603.28547
  편집 전후 정체성·구조·의미 일관성의 관점.
- **MultiRef** — https://multiref.github.io/
  여러 참조의 역할과 속성 결합을 살펴보는 관점.
- **GenEditEvalKit** — https://github.com/open-compass/GenEditEvalKit
  모델·조건·벤치마크 실행을 구분하는 구조를 참고. 설치·상용 플랫폼 연결·자동 실행은 이 스킬에 포함하지 않는다.
- **ImageBench** — https://github.com/dh7/image-bench-ai
  누락을 줄이는 구체적 질문의 구성 관점. 라이선스 확인 없이 테스트 원문을 대량 복제하지 않는다.
- **공개 Image Evaluation Skill** — https://github.com/ppdbxdawj/ai-skills/blob/main/image-evaluation/SKILL.md
  자동 지표의 예시로만 참고. 자체 CLIP 변환·미학/선명도 근사 점수는 표준 성능이나 미학 판정을 보장하지 않으므로 본 스킬의 기본 평가기로 채택하지 않는다.

## 독자적으로 보완한 제작 관점
미학적 서술, 동일 캐릭터 연속 컷, 제품의 미세 구조, 한국어 디자인, 카피 안전 영역, 실제 영상화 연결, 재시도와 후반 작업 부담은 사용자의 제작 목적에 맞춘 실무 확장이다. 공개 벤치마크의 공식 문항이라고 표시하지 않는다.
