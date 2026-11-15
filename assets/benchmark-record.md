# 벤치마크 실행 기록

## 동결 계획
- 목적 / 모드 / 비교 범위와 공통 지원 ID:
- pack_version / pack_sha256 / rubric_version:
- run_group_id / 언어·번역 파일 버전 / 공통 또는 최대해상도 트랙:
- 모델·버전·플랫폼 / 실제 설정 / 출력 규격:
- 각 원본·참조의 파일·SHA-256·역할·제출 순서:
- 반복 수 / 스타일·샷·체인 단위 / 시드 목록 또는 미지원:
- 항목별 핵심·부수 원자 / 납품 규격 / 판정자와 블라인드 여부:
- 예정 요청 수·출력 수·비용 범위 / 실행 승인 근거(현재 사용자 지시):

## 결과 행 (한 이미지 또는 명시한 시퀀스 단위)
```text
run_group_id | prompt_id | variant | language | repeat | chain_id | step | shot | seed | model | version | status | output_uri | observed_scope | observation | score | failure_codes | readiness | score_exclusion_reason | final_accepted
```
- status: completed / unsupported / auth_error / policy_refusal / execution_error / unreviewed.
- score: 1~5 또는 비채점/미검토 null. readiness: READY / FIX / REGEN 또는 null.
- final_accepted는 실제 승인 결과에만 true. score·readiness와 혼동하지 않는다.
- 시퀀스 단위 행에는 자식 샷 ID와 통과 수를 연결하고 샷 분모와 합산하지 않는다.

## 비용 원장
```text
ledger_id | run_group_id | output_or_request_id | category | amount | currency | actual_or_estimate | retouch_minutes | note
```
- generation / retouch / video / upscale 등 비용 범위를 구분하고 고유 ledger_id로 중복을 막는다.

## 보고
실제 결과와 중요한 관찰 → 용도별 강점·수정점 → 요청된 표.
표에는 공통 지원 범위, 예정·출력·검토 수, READY/FIX/REGEN 분포, 진단 제외 수, 언어·트랙, 실제 비용·최종 승인 컷 수를 둔다. R08 시퀀스·R14 영상 연결은 별도 표로 제시한다. 측정하지 않은 얼굴 유사도·픽셀 보존율을 만들지 않는다.
