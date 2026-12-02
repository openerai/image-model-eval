# 벤치마크 실행 기록

## 동결 계획
- 목적 / 모드 / 비교 범위와 공통 지원 ID:
- pack_version / pack_sha256 / rubric_version / protocol_version / score.py 버전:
- run_group_id / 언어·번역 파일 버전 / 트랙(`common-3x2`·`native-max`·`video-16x9`·`video-9x16`·`ST`·`opt-<모델>`):
- 회귀 감시(1회)로 줄인 문항과 근거 회차:
- 모델·버전·플랫폼 / 실제 설정 / 출력 규격:
- 각 원본·참조의 파일·SHA-256·역할·제출 순서:
- 반복 수 / 스타일·샷·체인 단위 / 시드 목록 또는 미지원:
- 항목별 핵심·부수 원자 / 납품 규격 / 판정자와 블라인드 여부:
- 납품 제약(모델·플랫폼 단위, 점수 아님): 가시 워터마크 / C2PA·SynthID 등 메타데이터 / 상업 이용 조건과 확인 날짜:
- 예정 요청 수·출력 수·비용 범위 / 실행 승인 근거(현재 사용자 지시):

## 결과 행 (한 이미지 또는 명시한 시퀀스 단위)
```text
run_group_id | track | prompt_id | variant | language | repeat | chain_id | step | shot | seed | model | version | judge | status | output_uri | observed_scope | observation | score | failure_codes | readiness | visibility | score_exclusion_reason | final_accepted | latency_s | review_seconds | input_px | output_px
```
- status: completed / unsupported / auth_error / policy_refusal / execution_error / unreviewed.
- score: 1~5 또는 비채점/미검토 null. readiness: READY / FIX / REGEN 또는 null.
- final_accepted는 실제 승인 결과에만 true. score·readiness와 혼동하지 않는다.
- visibility: 실패 코드가 있으면 V1~V4 필수. latency_s·review_seconds는 초. input_px·output_px는 `가로x세로`.
- 2인 판정이면 판정자마다 한 행(judge만 다름). 집계는 합의 결과 행으로 하고 `score.py agree`로 일치율을 보고한다.
- 검증: `python scripts/score.py check --runs runs.csv --strict`. 열 이름은 이 양식과 같아야 한다.
- 시퀀스 단위 행에는 자식 샷 ID와 통과 수를 연결하고 샷 분모와 합산하지 않는다.
- 코어 팩 v1.0의 N08 샷은 같은 `chain_id`와 `shot=1..5`로 연결한다. 씬 채택은 실제 시퀀스를 검토해 별도로 기록한다.
- G2 수율은 `track=yield-v1.0`의 별도 CSV·원장에 기록한다. 후보마다 합의 행 한 개를 작성하고 `score`는 비운다. [수율 분모와 재시도 기록](../references/test-library.md#g2--수율)

## 비용 원장
```text
ledger_id | run_group_id | model | output_or_request_id | category | amount | currency | actual_or_estimate | retouch_minutes | note
```
- category: generation / retouch / review / video / upscale. 고유 ledger_id로 중복을 막는다.
- run_group_id에 여러 모델이 있으면 model 열을 반드시 채운다. 통화가 다른 금액과 estimate는 합계에 들어가지 않는다.

## 보고
실제 결과와 중요한 관찰 → 용도별 강점·수정점 → 요청된 표.
표에는 공통 지원 범위, 예정·출력·검토 수, READY/FIX/REGEN 분포, 진단 제외 수, 언어·트랙, 실제 비용·최종 승인 컷 수를 둔다. R08 시퀀스·R14 영상 연결은 별도 표로 제시한다. 측정하지 않은 얼굴 유사도·픽셀 보존율을 만들지 않는다.
