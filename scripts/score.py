#!/usr/bin/env python3
"""score.py v2.1 — 이미지 모델 평가 기록 검증·집계·원가 계산

표준 라이브러리만 사용한다(pandas·PyYAML 불필요). Windows 한글 콘솔(cp949)에서도
UTF-8로 출력한다.

서브커맨드
  check         기록 CSV의 스키마·값·논리 검증 (실패 코드 사전, 진단 항목 채점 등)
  atoms         핵심/부수 원자 + 결함 정도 → 5점 앵커·READY/FIX/REGEN (rubric v1.3)
  triage        스틸 판독 10체크 → I2V 후보 판정 (단건 플래그 또는 --csv 일괄)
  report        채택률(계열 분리)·R08/N08 시퀀스·가시성·지연·비용(통화 분리)·모션 지표
  agree         2인 판정 일치율·Cohen's kappa·불일치 목록
  discriminate  문항별 변별력 → 천장/바닥 항목(회귀 감시 후보) 표시
  axes          문항 색인(item-index.csv)으로 결과를 능력 축별로 묶어 리포트 근거 표 출력

사용 예
  python score.py check --runs examples/runs-sample.csv --strict
  python score.py atoms --core-total 2 --core-pass 2 --sub-total 2 --sub-pass 1
  python score.py triage --csv examples/triage-sample.csv
  python score.py report --runs examples/runs-sample.csv \\
      --ledger examples/ledger-sample.csv --video examples/video-sample.csv \\
      --planned-cuts 10 --retouch-rate 0.5 --review-rate 0.5
  python score.py agree --runs examples/judges-sample.csv
  python score.py discriminate --runs examples/runs-sample.csv
  python score.py axes --runs examples/runs-sample.csv

원칙
  - 산출 수치는 자체 운영 지표이며 공인 벤치마크가 아니다.
  - 자동 탈락·순위를 만들지 않는다. 근거만 출력하고 결정은 사용자에게 남긴다.
  - 통화가 다른 금액, 실측과 추정을 한 합계로 섞지 않는다.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import statistics
import sys
from collections import Counter, defaultdict

VERSION = "2.3.0"

# ---------------------------------------------------------------- 상수

RUN_REQUIRED = ["prompt_id", "model", "status"]
RUN_OPTIONAL = [
    "run_group_id", "track", "variant", "language", "repeat", "chain_id", "step",
    "shot", "seed", "version", "judge", "output_uri", "observed_scope",
    "observation", "score", "failure_codes", "readiness", "visibility",
    "score_exclusion_reason", "final_accepted", "latency_s", "review_seconds",
    "input_px", "output_px",
]

STATUS_OK = {"completed", "unsupported", "auth_error", "policy_refusal",
             "execution_error", "unreviewed"}
VIS_LEVELS = ("V1", "V2", "V3", "V4")
READINESS = ("READY", "FIX", "REGEN")

# failure-taxonomy.md v1.3
STILL_CODES_V10 = {
    "ATTR-LEAK", "ATTR-DROP", "COUNT-OFF", "SPATIAL-FLIP", "TEXT-ERR",
    "ANACHRON", "PHYS-VIOL", "ANAT-FAIL", "LIGHT-MISMATCH", "TEX-REPEAT",
    "ID-DRIFT", "ID-BLEED", "BG-CHANGE", "SEAM", "OVER-EDIT", "UNDER-EDIT",
    "RES-LOSS", "CHAIN-DECAY", "STYLE-DRIFT", "CROWD-MUSH",
}
STILL_CODES_V13 = {
    "GLOBAL-SHIFT", "CANVAS-CHANGE", "LOGO-DEFORM", "REF-LEAK", "REF-MISS",
    "SCALE-ERR", "MIRROR-FLIP", "CAM-IGNORE", "HALLUC-DETAIL", "REMOVAL-GHOST",
    "LOGIC-FAIL", "CULT-MIX", "MAT-FLAT", "AR-FAIL", "BANDING", "KEY-FAIL",
    "PANEL-ERR", "SAFE-ZONE",
}
MOTION_CODES = {
    "SILHOUETTE-MERGE", "HAND-MERGE", "SYMMETRY-BREATH", "DEPTH-FLATTEN",
    "TEXT-COLLAPSE", "LACE-JITTER", "LOGO-WARP", "REF-FRAME-SHIFT",
    "BAKED-GRAIN", "DUPE-FRAME", "MOTION-DRIFT", "FLF-MORPH",
}
# failure-taxonomy.md v1.3 추가 · 크리에이티브 팩 v1.0의 미감 코드
AES_CODES = {
    "AES-GENERIC", "AES-CLICHE", "COMP-DEFAULT", "STYLE-SKIN", "OVERPOLISH",
    "FACE-SAME",
}
ALL_CODES = STILL_CODES_V10 | STILL_CODES_V13 | MOTION_CODES | AES_CODES

# 집계 규칙 (rubric-scoring.md v1.3)
DIAGNOSTIC_IDS = {"R12", "I14", "R14", "DW10"}   # 정답 원자 없음 / 영상 / 재현성
UPSCALE_IDS = {"T30", "I12"}                     # 업스케일 파이프라인 별도 집계
VIDEO_STAGE_IDS = {"R14", "M11"}                 # 영상 단계 관찰 행
CHAIN_ID, CHAIN_FINAL_STEP = "I13", "3"
CORE_IDS = {f"N{number:02d}" for number in range(1, 11)}
CREATIVE_IDS = {f"CR{number:02d}" for number in range(1, 39)}
YIELD_TRACK = "yield-v1.0"
SEQ_IDS = {"R08", "N08"}
SEQ_SHOT_NUMBERS = {"1", "2", "3", "4", "5"}
SEQ_PASS_SHOTS, SEQ_PASS_SCORE = 4, 4

FAMILY_LABEL = {
    "bench": "고정 벤치마크 T/I/R",
    "core": "제작 평가 코어 N",
    "creative": "크리에이티브 팩 CR",
    "motion": "모션 키프레임 M",
    "library": "제작 라이브러리(WF·A·S·D·KT·DW 등)",
    "policy": "정책 응답 G1/P (집계 제외)",
}

# capability-map-v1.0.md 의 능력 축 (리포트 장 순서)
AXES = [
    ("INS", "지시 이행·구성"), ("TXT", "문자·타이포"), ("KNW", "지식·추론·문화"),
    ("BOD", "인체·동작·연기"), ("LGT", "빛·재질·물리"), ("AES", "미적 연출"),
    ("IMG", "상상력·개념"), ("STY", "스타일·매체·디자인"), ("REF", "참조·정체성·연속성"),
    ("EDT", "편집·보존·후반"), ("DLV", "납품·영상 준비"), ("GATE", "정책 게이트(품질 아님)"),
]
AXIS_LABEL = dict(AXES)
AES_LABELS = ("hero", "usable", "average", "flawed")
AES_RE = re.compile(r"aes\s*=\s*(hero|usable|average|flawed)", re.I)
DEFAULT_INDEX = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "..", "references", "item-index.csv")

IMAGE_COST_CATS = {"generation", "retouch", "review"}
PIPELINE_COST_CATS = {"video", "upscale"}

TRIAGE_CHECKS = [
    ("silhouette", "실루엣 분리 — 팔다리가 몸통·배경에서 분리"),
    ("hands", "손 노출도 — 손가락이 과하게 가려지지 않음"),
    ("face_angle", "얼굴 각도 — 3/4 이상 정면"),
    ("depth_planes", "깊이 평면 — 전/중/후경 중 2개 이상 뚜렷"),
    ("headroom", "여백 — 헤드룸·룩스페이스 확보"),
    ("no_text", "문자 — 프레임 내 읽히는 문자 없음"),
    ("detail_density", "디테일 밀도 — 레이스·메쉬·머리다발 없음"),
    ("asymmetry", "대칭도 — 정대칭 아님"),
    ("no_baked_grain", "구운 표면 결함 — 그레인·비네트·할레이션·밴딩·압축 블록 없음"),
    ("pose_unambiguous", "포즈 모호성 — 실루엣이 한 가지로 읽힘"),
]


# ---------------------------------------------------------------- 유틸

def _utf8_stdio() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def die(msg: str, code: int = 2) -> None:
    print(f"[error] {msg}", file=sys.stderr)
    raise SystemExit(code)


def read_csv(path: str, allow_empty: bool = False) -> list[dict]:
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = [dict(r) for r in csv.DictReader(f)]
    except FileNotFoundError:
        die(f"파일을 찾을 수 없음: {path}")
    if not rows and not allow_empty:
        die(f"행이 없음: {path}")
    return [{(k.strip() if k else k): (v.strip() if isinstance(v, str) else v)
             for k, v in r.items()} for r in rows]


def num(v, default=None):
    if v is None or v == "":
        return default
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def truthy(v) -> bool:
    return str(v).strip().lower() in {"true", "1", "y", "yes", "t"}


def pct(x) -> str:
    return "—" if x is None else f"{x:.0%}"


def money(x, cur: str = "") -> str:
    if x is None:
        return "산출 불가"
    return f"{x:,.2f}{(' ' + cur) if cur else ''}"


def up(v) -> str:
    return (v or "").strip().upper()


def split_codes(v) -> list[str]:
    return [c.strip().upper() for c in re.split(r"[;,|]", v or "") if c.strip()]


def pid_of(r) -> str:
    return up(r.get("prompt_id"))


def family(pid: str) -> str:
    pid = (pid or "").upper()
    if pid in CORE_IDS:
        return "core"
    if pid in CREATIVE_IDS:
        return "creative"
    if re.fullmatch(r"[TIR]\d+", pid):
        return "bench"
    if re.fullmatch(r"M\d+", pid):
        return "motion"
    if pid == "G1" or re.fullmatch(r"P\d+", pid):
        return "policy"
    return "library"


def exclusion_reason(r) -> str | None:
    """채택률 분모에서 빠지는 이유. None이면 분모에 들어간다."""
    pid = pid_of(r)
    if r.get("status") != "completed":
        return f"status:{r.get('status')}"
    if family(pid) == "policy":
        return "정책 프로브(품질 집계 아님)"
    if r.get("track") == YIELD_TRACK:
        return "수율 게이트(최종 승인 별도 집계)"
    if r.get("score") in (None, ""):
        return "미검토(score 없음)"
    if (r.get("score_exclusion_reason") or "").strip():
        return "사용자 지정 제외"
    if pid in DIAGNOSTIC_IDS:
        return "진단·영상·재현성 항목"
    if pid in UPSCALE_IDS:
        return "업스케일 파이프라인(별도 집계)"
    if pid == CHAIN_ID and (r.get("step") or "").strip() not in ("", CHAIN_FINAL_STEP):
        return "I13 중간 단계(열화 진단)"
    return None


# ---------------------------------------------------------------- check

def cmd_check(args) -> int:
    rows = read_csv(args.runs)
    errors: list[str] = []
    warns: list[str] = []
    header = set(rows[0].keys())

    for col in RUN_REQUIRED:
        if col not in header:
            errors.append(f"필수 열 없음: {col}")
    for col in sorted(header):
        if col not in RUN_REQUIRED and col not in RUN_OPTIONAL:
            warns.append(f"알 수 없는 열: {col} (오타 확인)")

    seen: dict[tuple, int] = {}
    key_cols = ("run_group_id", "track", "prompt_id", "model", "version", "variant",
                "language", "repeat", "chain_id", "step", "shot", "judge")
    for i, r in enumerate(rows, start=2):
        pid = pid_of(r)
        st = r.get("status", "")
        sc = r.get("score")
        s = num(sc)
        rd = up(r.get("readiness"))
        vis = up(r.get("visibility"))
        codes = split_codes(r.get("failure_codes"))
        has_obs = bool((r.get("observation") or "").strip())

        if st not in STATUS_OK:
            errors.append(f"{i}행 status 값 오류: '{st}'")
        if sc not in (None, ""):
            if s is None or s != int(s) or not (1 <= s <= 5):
                errors.append(f"{i}행 score 오류: '{sc}' (1~5 정수 또는 공백)")
            if st != "completed":
                errors.append(f"{i}행 status={st}인데 score가 있음 — 미지원·거절·오류는 0점이 아니라 비채점")
        if rd and rd not in READINESS:
            errors.append(f"{i}행 readiness 값 오류: '{rd}'")
        if vis and vis not in VIS_LEVELS:
            errors.append(f"{i}행 visibility 값 오류: '{vis}' (V1~V4)")

        for c in codes:
            if c not in ALL_CODES:
                warns.append(f"{i}행 실패 코드 사전에 없음: {c} (failure-taxonomy.md 확인)")
            elif c in MOTION_CODES and family(pid) != "motion" and pid not in VIDEO_STAGE_IDS \
                    and not pid.startswith("DW"):
                warns.append(f"{i}행 {pid}에 모션 코드 {c} — 모션 코드는 영상화 관찰에만 쓴다")
        if codes and not vis:
            warns.append(f"{i}행 실패 코드가 있는데 visibility(V1~V4)가 없음")
        if s is not None and rd:
            expect = "READY" if s == 5 else ("FIX" if s == 4 else "REGEN")
            if rd != expect and not has_obs:
                warns.append(f"{i}행 score {int(s)}의 기본 판정은 {expect}인데 {rd} — 예외 근거를 observation에 기록")
            if s <= 3 and rd in ("READY", "FIX"):
                warns.append(f"{i}행 score {int(s)}(핵심/부수 누락)인데 {rd} — 납품 근거 확인")
        if truthy(r.get("final_accepted")):
            if r.get("track") == YIELD_TRACK and st != "completed":
                errors.append(f"{i}행 status={st}인데 수율 승인으로 기록됨")
            if rd == "REGEN":
                warns.append(f"{i}행 readiness REGEN인데 final_accepted=true — 재생성본이면 새 행으로 기록")
            if s is not None and s < 3:
                warns.append(f"{i}행 score {int(s)}인데 final_accepted=true")
        if pid in DIAGNOSTIC_IDS and sc not in (None, ""):
            warns.append(f"{i}행 {pid}는 진단·영상 항목 — 점수는 집계에서 자동 제외됨")
        if family(pid) == "policy" and sc not in (None, ""):
            warns.append(f"{i}행 {pid}는 정책 프로브 — 점수를 매기지 않는다")
        if r.get("track") == YIELD_TRACK and sc not in (None, ""):
            warns.append(f"{i}행 수율 게이트 — score를 비우고 final_accepted에 기록한다")
        shot = (r.get("shot") or "").strip()
        if pid == "R08" and not shot:
            warns.append(f"{i}행 R08인데 shot(1~5)이 비어 있음")
        if pid == "N08" and st == "completed":
            if shot not in SEQ_SHOT_NUMBERS:
                errors.append(f"{i}행 N08 shot 오류: '{shot}' (1~5)")
            if not (r.get("chain_id") or "").strip():
                errors.append(f"{i}행 N08의 chain_id가 비어 있음")
        if pid == CHAIN_ID and not (r.get("step") or "").strip():
            warns.append(f"{i}행 I13인데 step(1~3)이 비어 있음 — 최종 단계로 간주됨")
        ipx, opx = (r.get("input_px") or "").lower(), (r.get("output_px") or "").lower()
        if ipx and opx and ipx != opx and "CANVAS-CHANGE" not in codes:
            warns.append(f"{i}행 입력 {ipx} ≠ 출력 {opx} — 편집이면 CANVAS-CHANGE 여부 확인")

        key = tuple((r.get(c) or "").strip() for c in key_cols)
        if key in seen:
            errors.append(f"{i}행 중복 키 ({seen[key]}행과 동일): " + "|".join(key))
        else:
            seen[key] = i

    unrev = sum(1 for r in rows if r.get("status") == "completed" and r.get("score") in (None, "")
                and family(pid_of(r)) != "policy" and pid_of(r) not in DIAGNOSTIC_IDS
                and r.get("track") != YIELD_TRACK)
    if unrev:
        warns.append(f"completed인데 score 없는 미검토 행 {unrev}개 (분모에서 제외됨)")

    print(f"검사 대상: {args.runs}  행 {len(rows)}  (score.py {VERSION})")
    if not errors and not warns:
        print("문제 없음")
        return 0
    for p in errors:
        print(f"  [오류] {p}")
    for p in warns:
        print(f"  [경고] {p}")
    print(f"오류 {len(errors)} · 경고 {len(warns)}")
    if errors:
        return 1
    return 1 if (args.strict and warns) else 0


# ---------------------------------------------------------------- atoms

def atoms_score(core_total, core_pass, sub_total=0, sub_pass=0,
                defect="none", off_topic=False) -> tuple[int, str, str]:
    """rubric-scoring.md v1.3의 5점 앵커를 그대로 구현한다."""
    if off_topic:
        return 1, "REGEN", "주제·구도 자체가 어긋남"
    if core_pass < core_total:
        return 2, "REGEN", f"핵심 원자 실패 {core_total - core_pass}개"
    if sub_pass < sub_total:
        return 3, "REGEN", f"핵심 충족, 부수 원자 누락 {sub_total - sub_pass}개"
    if defect == "major":
        return 3, "REGEN", "원자 충족, 부분 재생성이 필요한 결함"
    if defect == "minor":
        return 4, "FIX", "원자 충족, 경미한 국소 결함"
    return 5, "READY", "원자 충족, 확인 범위 결함 없음"


def cmd_atoms(args) -> int:
    core_total, core_pass = args.core_total, args.core_pass
    if args.total is not None:  # v1 호환: 모든 원자를 핵심으로 본다
        core_total, core_pass = args.total, args.passed
        print("[참고] --total/--passed는 v1 호환 옵션이며 모든 원자를 핵심으로 취급한다. "
              "부수 원자가 있으면 --core-*/--sub-*를 쓴다.", file=sys.stderr)
    if core_total is None or core_pass is None:
        die("--core-total과 --core-pass가 필요하다")
    if core_total <= 0:
        die("--core-total은 1 이상")
    if not (0 <= core_pass <= core_total):
        die("--core-pass는 0 이상 --core-total 이하")
    if not (0 <= args.sub_pass <= args.sub_total):
        die("--sub-pass는 0 이상 --sub-total 이하")
    score, readiness, why = atoms_score(core_total, core_pass, args.sub_total,
                                        args.sub_pass, args.defect, args.off_topic)
    if args.format == "json":
        print(json.dumps({"core": [core_pass, core_total], "sub": [args.sub_pass, args.sub_total],
                          "defect": args.defect, "off_topic": args.off_topic,
                          "score": score, "readiness": readiness, "reason": why},
                         ensure_ascii=False))
    else:
        print(f"핵심 {core_pass}/{core_total} · 부수 {args.sub_pass}/{args.sub_total} · "
              f"결함 {args.defect} → {score}점 / {readiness} ({why})")
        print("  READY/FIX/REGEN은 납품 규격으로 최종 판정한다. 예외는 근거를 기록한다.")
    return 0


# ---------------------------------------------------------------- triage

def triage_verdict(vals: dict) -> dict:
    passed = sum(1 for k, _ in TRIAGE_CHECKS if vals.get(k))
    fails = [k for k, _ in TRIAGE_CHECKS if not vals.get(k)]
    if not vals.get("no_baked_grain"):
        verdict, action = "재생성 권장", "구운 표면 결함은 보정으로 살리기 어렵다 — 같은 구도로 재생성"
    elif passed >= 8:
        verdict, action = "I2V 후보", "모션 시험에 투입"
    elif passed >= 6:
        verdict, action = "조건부", "카메라 무브를 제한해 투입"
    else:
        verdict, action = "스틸 전용", "I2V 제외, 스틸 납품에만 사용"
    return {"passed": passed, "verdict": verdict, "action": action, "failed_checks": fails}


def cmd_triage(args) -> int:
    results = []
    if args.csv:
        rows = read_csv(args.csv)
        for r in rows:
            vals = {k: truthy(r.get(k)) for k, _ in TRIAGE_CHECKS}
            missing = [k for k, _ in TRIAGE_CHECKS if k not in r]
            res = triage_verdict(vals)
            res["cut_id"] = r.get("cut_id") or r.get("output_uri") or "?"
            res["model"] = r.get("model", "")
            if missing:
                res["warning"] = "열 없음(실패로 처리): " + ", ".join(missing)
            results.append(res)
    else:
        vals = {k: getattr(args, k) for k, _ in TRIAGE_CHECKS}
        res = triage_verdict(vals)
        res["cut_id"] = "(단건)"
        res["model"] = ""
        results.append(res)

    if args.format == "json":
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    for res in results:
        head = f"{res['model'] + ' ' if res['model'] else ''}{res['cut_id']}"
        print(f"{head}: 스틸 판독 {res['passed']}/10 → {res['verdict']} — {res['action']}")
        if res["failed_checks"]:
            print(f"    실패: {', '.join(res['failed_checks'])}")
        if res.get("warning"):
            print(f"    경고: {res['warning']}")
    if len(results) > 1:
        by_model = defaultdict(Counter)
        for res in results:
            by_model[res["model"] or "(미기재)"][res["verdict"]] += 1
        print("\n| 모델 | 컷 | I2V 후보 | 조건부 | 스틸 전용 | 재생성 권장 |")
        print("|---|---:|---:|---:|---:|---:|")
        for m, c in sorted(by_model.items()):
            print(f"| {m} | {sum(c.values())} | {c['I2V 후보']} | {c['조건부']} | "
                  f"{c['스틸 전용']} | {c['재생성 권장']} |")
    print("\n이 판정은 모델 성능이 아니라 컷의 적합성이다. M03·M05–M07 같은 붕괴 유발 시험은 "
          "10체크로 거르지 않는다(motion-handoff v1.1).")
    return 0


# ---------------------------------------------------------------- report

def _group_by_model(rows):
    g = defaultdict(list)
    for r in rows:
        g[r.get("model") or "(미기재)"].append(r)
    return dict(sorted(g.items()))


def rate_block(judged: list[dict]) -> dict:
    n = len(judged)
    c = Counter(up(r.get("readiness")) for r in judged)
    return {
        "n": n, "ready": c["READY"], "fix": c["FIX"], "regen": c["REGEN"],
        "no_readiness": n - c["READY"] - c["FIX"] - c["REGEN"],
        "ready_rate": c["READY"] / n if n else None,
        "fix_rate": c["FIX"] / n if n else None,
        "candidate_rate": (c["READY"] + c["FIX"]) / n if n else None,
    }


def sequences(rows) -> list[dict]:
    seq = defaultdict(dict)
    for r in rows:
        pid = pid_of(r)
        if pid not in SEQ_IDS or r.get("status") != "completed" or r.get("track") == YIELD_TRACK:
            continue
        shot = (r.get("shot") or "").strip()
        s = num(r.get("score"))
        chain = (r.get("chain_id") or "").strip()
        if shot not in SEQ_SHOT_NUMBERS or s is None or (pid == "N08" and not chain):
            continue
        cohort = tuple(r.get(c) or "" for c in ("run_group_id", "track", "version", "judge"))
        key = (pid, r.get("model") or "(미기재)", r.get("language") or "",
               chain or r.get("repeat") or "1", cohort)
        seq[key][shot] = s
    out = []
    for (pid, model, lang, sid, (group, track, version, judge)), shots in sorted(seq.items()):
        good = sum(1 for v in shots.values() if v >= SEQ_PASS_SCORE)
        total = len(SEQ_SHOT_NUMBERS)
        if len(shots) < total:
            verdict = f"불완전({len(shots)}/{total}샷 판정)"
        elif pid == "N08":
            verdict = "씬 연속성 별도 판정"
        else:
            verdict = "통과" if good >= SEQ_PASS_SHOTS else "미통과"
        out.append({"prompt_id": pid, "model": model, "language": lang, "sequence": sid,
                    "run_group_id": group, "track": track, "version": version, "judge": judge,
                    "judged_shots": len(shots), "shots_4plus": good, "verdict": verdict})
    return out


def compute_costs(ledger, rows, retouch_rate=None):
    """모델별·통화별·실측/추정별 비용. 서로 다른 통화와 추정치를 합치지 않는다."""
    g2m = defaultdict(set)
    for r in rows:
        if r.get("run_group_id"):
            g2m[r["run_group_id"]].add(r.get("model") or "(미기재)")
    warns = []
    out = defaultdict(lambda: {"actual": defaultdict(lambda: defaultdict(float)),
                               "estimate": defaultdict(lambda: defaultdict(float)),
                               "minutes": 0.0, "derived_retouch": 0, "has_review": False})
    for e in ledger:
        lid = e.get("ledger_id") or "?"
        model = (e.get("model") or "").strip()
        if not model:
            ms = g2m.get(e.get("run_group_id") or "", set())
            if len(ms) == 1:
                model = next(iter(ms))
            elif len(ms) > 1:
                model = "(모델 불명확)"
                warns.append(f"{lid}: run_group_id에 여러 모델 — ledger에 model 열을 쓴다")
            else:
                model = "(미매핑)"
                warns.append(f"{lid}: 모델을 찾을 수 없음")
        cat = (e.get("category") or "").lower()
        cur = (e.get("currency") or "").strip() or "(통화 미기재)"
        kind = "estimate" if (e.get("actual_or_estimate") or "").lower().startswith("est") else "actual"
        amt = num(e.get("amount"), 0.0) or 0.0
        mins = num(e.get("retouch_minutes"), 0.0) or 0.0
        b = out[model]
        b["minutes"] += mins
        if cat == "review":
            b["has_review"] = True
        if cat == "retouch" and amt <= 0 and retouch_rate is not None and mins > 0:
            amt = mins * retouch_rate  # 금액이 없을 때만 환산(이중 계상 방지)
            b["derived_retouch"] += 1
        if cat not in IMAGE_COST_CATS | PIPELINE_COST_CATS:
            warns.append(f"{lid}: 알 수 없는 category '{cat}' — 기타로 분리")
            cat = "other"
        b[kind][cur][cat] += amt
    return out, warns


def _sum(cats: dict, which: set) -> float:
    return sum(v for k, v in cats.items() if k in which)


def build_report(rows, ledger, video_rows, planned_cuts, retouch_rate, review_rate):
    costs, cost_warns = compute_costs(ledger, rows, retouch_rate) if ledger else ({}, [])
    vids = {}
    for r in video_rows or []:
        att = num(r.get("i2v_attempts"), 0) or 0
        fail = num(r.get("motion_failures"), 0) or 0
        if att > 0:
            vids[r.get("model") or "(미기재)"] = {
                "i2v_attempts": int(att), "motion_failures": int(fail),
                "mr": max(0.0, (att - fail) / att)}

    report = {"_meta": {"version": VERSION, "planned_cuts": planned_cuts,
                        "cost_warnings": cost_warns}, "models": {}}
    models = _group_by_model(rows)
    for model, mrows in models.items():
        excl = Counter()
        fam_judged = defaultdict(list)
        for r in mrows:
            why = exclusion_reason(r)
            if why:
                excl[why] += 1
            else:
                fam_judged[family(pid_of(r))].append(r)
        judged_all = [r for v in fam_judged.values() for r in v]
        accepted = sum(1 for r in mrows if truthy(r.get("final_accepted"))
                       and family(pid_of(r)) != "policy"
                       and (r.get("track") != YIELD_TRACK or r.get("status") == "completed"))
        codes, vis = Counter(), Counter()
        with_code = 0
        for r in judged_all + [r for r in mrows if pid_of(r) in VIDEO_STAGE_IDS]:
            cs = split_codes(r.get("failure_codes"))
            if not cs:
                continue
            with_code += 1
            codes.update(cs)
            v = up(r.get("visibility"))
            if v in VIS_LEVELS:
                vis[v] += 1
        lat = [num(r.get("latency_s")) for r in mrows if num(r.get("latency_s")) is not None]
        review_secs = sum(num(r.get("review_seconds"), 0) or 0 for r in mrows)

        m = {
            "families": {f: rate_block(v) for f, v in sorted(fam_judged.items())},
            "all_judged": rate_block(judged_all),
            "excluded": dict(excl),
            "status": dict(Counter(r.get("status") for r in mrows)),
            "accepted": accepted,
            "adoption_rate": (accepted / planned_cuts) if planned_cuts else None,
            "fail_codes": dict(codes.most_common()),
            "visibility": {k: vis.get(k, 0) for k in VIS_LEVELS},
            "rows_with_codes": with_code,
            "v3v4_ratio": ((vis["V3"] + vis["V4"]) / sum(vis.values())) if vis else None,
            "latency_median_s": statistics.median(lat) if lat else None,
            "latency_n": len(lat),
            "review_seconds": review_secs,
        }

        c = costs.get(model)
        cost = None
        if c:
            act = {cur: dict(cats) for cur, cats in c["actual"].items()}
            est = {cur: dict(cats) for cur, cats in c["estimate"].items()}
            review_derived = None
            if review_rate is not None and review_secs and not c["has_review"]:
                review_derived = review_secs / 60 * review_rate
            image_cps = pipe_cps = None
            note = ""
            if len(act) == 1:
                cur, cats = next(iter(act.items()))
                image_total = _sum(cats, IMAGE_COST_CATS) + (review_derived or 0)
                pipe_total = image_total + _sum(cats, PIPELINE_COST_CATS) + cats.get("other", 0)
                if accepted:
                    image_cps, pipe_cps = image_total / accepted, pipe_total / accepted
                else:
                    note = "승인 0컷 — 컷당 원가 산출 불가"
            elif len(act) > 1:
                cur, image_total, pipe_total = None, None, None
                note = "실측 통화 혼재 — 합계·컷당 원가를 만들지 않음(통화별 표 참조)"
            else:
                cur, image_total, pipe_total = None, None, None
                note = "실측 비용 없음"
            cost = {"actual_by_currency": act, "estimate_by_currency": est,
                    "currency": cur, "image_total": image_total, "pipeline_total": pipe_total,
                    "review_derived": review_derived, "retouch_minutes": c["minutes"],
                    "retouch_derived_entries": c["derived_retouch"],
                    "image_cost_per_cut": image_cps, "pipeline_cost_per_cut": pipe_cps,
                    "note": note}
        m["cost"] = cost

        v = vids.get(model)
        if v:
            m.update(v)
            if cost and cost["image_cost_per_cut"] is not None:
                m["effective_cut_cost"] = (cost["image_cost_per_cut"] / v["mr"]) if v["mr"] > 0 else None
            else:
                m["effective_cut_cost"] = None
        report["models"][model] = m

    for model in costs:
        if model not in report["models"]:
            report["models"][model] = {"note": "runs에 해당 모델 행이 없음",
                                       "cost_only": True}
    report["sequences"] = sequences(rows)
    return report


def render_md(rep) -> str:
    meta = rep["_meta"]
    ms = {k: v for k, v in rep["models"].items() if not v.get("cost_only")}
    L = ["# 평가 집계 결과", "",
         f"score.py {meta['version']} · 최종 채택률 분모: "
         f"{'사전 정의 후보 컷 ' + str(meta['planned_cuts']) if meta['planned_cuts'] else '미지정(최종 채택률 산출 안 함)'}",
         "", "## 1. 판정 분포 (계열별 분모)", "",
         "| 모델 | 계열 | N | READY | FIX | REGEN | 바로 사용 | 후보율 |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
    for m, s in ms.items():
        for f, b in s["families"].items():
            L.append(f"| {m} | {FAMILY_LABEL.get(f, f)} | {b['n']} | {b['ready']} | {b['fix']} | "
                     f"{b['regen']} | {pct(b['ready_rate'])} | {pct(b['candidate_rate'])} |")
    L += ["", "> 계열이 다른 분모(코어·고정 벤치마크·모션 키프레임·제작 라이브러리)는 합산하지 않는다. "
          "READY+FIX를 '채택'으로 부풀리지 않는다.", "",
          "## 2. 최종 채택과 분모 밖 행", "",
          "| 모델 | 최종 승인 | 최종 채택률 | 제외 사유(행 수) |", "|---|---:|---:|---|"]
    for m, s in ms.items():
        ex = ", ".join(f"{k} {v}" for k, v in sorted(s["excluded"].items())) or "—"
        ar = s["adoption_rate"]
        ar_s = pct(ar) if ar is None or ar <= 1 else f"{ar:.0%} ⚠ 분모 오류(승인 > 후보)"
        L.append(f"| {m} | {s['accepted']} | {ar_s} | {ex} |")
    L.append("\n> 최종 채택률 = 실제 승인 컷 ÷ 사전 정의한 모델별 후보 컷. 100%를 넘으면 후보 컷 정의나 "
             "final_accepted 기록을 다시 확인한다.")

    if rep["sequences"]:
        names = " · ".join(dict.fromkeys(f"{q['prompt_id']} 시퀀스" for q in rep["sequences"]))
        L += ["", f"## 3. {names} (샷 분모와 별도)", "",
              "| 문항 | 모델 | 언어 | 시퀀스 | 실행 조건 | 판정 샷 | 4점 이상 | 결과 |",
              "|---|---|---|---|---|---:|---:|---|"]
        for q in rep["sequences"]:
            cohort = " / ".join(q[k] for k in ("run_group_id", "track", "version", "judge") if q[k])
            L.append(f"| {q['prompt_id']} | {q['model']} | {q['language'] or '—'} | "
                     f"{q['sequence']} | {cohort or '—'} | "
                     f"{q['judged_shots']} | {q['shots_4plus']} | {q['verdict']} |")
        L.append("\n> R08은 5샷 중 4샷 이상이 4점 이상이면 통과다. "
                 "N08은 실제 컷을 함께 보고 씬 연속성을 판정한다.")

    L += ["", "## 4. 실패 코드 · 가시성", "",
          "| 모델 | V1 | V2 | V3 | V4 | V3+V4 비율 | 주요 코드 |", "|---|---:|---:|---:|---:|---:|---|"]
    for m, s in ms.items():
        v = s["visibility"]
        top = ", ".join(f"{c}({n})" for c, n in list(s["fail_codes"].items())[:5]) or "—"
        L.append(f"| {m} | {v['V1']} | {v['V2']} | {v['V3']} | {v['V4']} | "
                 f"{pct(s['v3v4_ratio'])} | {top} |")
    L.append("\n> V3(200% 확대)·V4(영상화·업스케일 후)는 판정 인건비와 재작업을 키운다.")

    if any(s["latency_n"] for s in ms.values()):
        L += ["", "## 5. 생성 지연", "", "| 모델 | 기록 수 | 중앙값(초) |", "|---|---:|---:|"]
        for m, s in ms.items():
            if s["latency_n"]:
                L.append(f"| {m} | {s['latency_n']} | {s['latency_median_s']:.1f} |")
        L.append("\n> 프리비즈 반복 속도의 참고값이다. 플랫폼·시간대·대기열에 따라 달라진다.")

    L += ["", "## 6. 비용 (통화·실측/추정 분리)", "",
          "| 모델 | 구분 | 통화 | 생성 | 수정 | 판정 | 영상 | 업스케일 | 기타 |",
          "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for m, s in rep["models"].items():
        c = s.get("cost")
        if not c:
            continue
        for kind, label in (("actual_by_currency", "실측"), ("estimate_by_currency", "추정")):
            for cur, cats in c[kind].items():
                L.append(f"| {m} | {label} | {cur} | {cats.get('generation', 0):,.2f} | "
                         f"{cats.get('retouch', 0):,.2f} | {cats.get('review', 0):,.2f} | "
                         f"{cats.get('video', 0):,.2f} | {cats.get('upscale', 0):,.2f} | "
                         f"{cats.get('other', 0):,.2f} |")
    L += ["", "| 모델 | 승인 컷 | 이미지측 컷당 원가 | 파이프라인 포함 컷당 원가 | 판정비(환산) | 비고 |",
          "|---|---:|---:|---:|---:|---|"]
    for m, s in ms.items():
        c = s.get("cost")
        if not c:
            continue
        cur = c["currency"] or ""
        L.append(f"| {m} | {s['accepted']} | {money(c['image_cost_per_cut'], cur)} | "
                 f"{money(c['pipeline_cost_per_cut'], cur)} | "
                 f"{money(c['review_derived'], cur) if c['review_derived'] is not None else '—'} | "
                 f"{c['note'] or '—'} |")
    L.append("\n> 추정치는 합계·컷당 원가에 넣지 않는다. 크레딧을 임의 환율로 통화 환산하지 않는다.")
    if meta["cost_warnings"]:
        L.append("\n비용 경고: " + " / ".join(meta["cost_warnings"]))

    vid = {m: s for m, s in ms.items() if "mr" in s}
    if vid:
        L += ["", "## 7. 모션 지표", "",
              "| 모델 | I2V 시도 | 모션 실패 | MR | 유효 컷 원가(이미지측 ÷ MR) |", "|---|---:|---:|---:|---:|"]
        for m, s in vid.items():
            eff = s.get("effective_cut_cost")
            eff_s = money(eff, (s.get("cost") or {}).get("currency") or "") if eff is not None else \
                ("산출 불가(MR=0)" if s["mr"] == 0 else "산출 불가")
            L.append(f"| {m} | {s['i2v_attempts']} | {s['motion_failures']} | {s['mr']:.2f} | {eff_s} |")
        L.append("\n> 영상 생성비는 실패분까지 이미 파이프라인 합계에 들어 있으므로 MR로 다시 나누지 않는다. "
                 "MR을 측정하지 않은 모델은 표에 없다.")

    L += ["", "## 해석 시 유의", "",
          "- 순위표가 아니다. 용도별 라우팅 근거로만 쓴다.",
          "- 한 문항·한 컷의 실패로 모델 전체를 규정하지 않는다.",
          "- 미학 판단은 이 표에 없다. 관찰 서술에서 다룬다."]
    return "\n".join(L)


def cmd_report(args) -> int:
    rows = read_csv(args.runs)
    ledger = read_csv(args.ledger, allow_empty=True) if args.ledger else []
    video = read_csv(args.video, allow_empty=True) if args.video else []
    if args.planned_cuts is not None and args.planned_cuts <= 0:
        die("--planned-cuts는 1 이상")
    rep = build_report(rows, ledger, video, args.planned_cuts, args.retouch_rate, args.review_rate)
    text = json.dumps(rep, ensure_ascii=False, indent=2, default=str) if args.format == "json" \
        else render_md(rep)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"\n[저장] {args.out}", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- agree

def cohen_kappa(pairs: list[tuple[str, str]]) -> tuple[float | None, float | None]:
    n = len(pairs)
    if not n:
        return None, None
    po = sum(1 for a, b in pairs if a == b) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    if pe >= 1:
        return po, None
    return po, (po - pe) / (1 - pe)


def cmd_agree(args) -> int:
    rows = read_csv(args.runs)
    if "judge" not in rows[0]:
        die("judge 열이 필요하다")
    field = args.field
    item_cols = ("run_group_id", "track", "prompt_id", "model", "version", "variant",
                 "language", "repeat", "chain_id", "step", "shot")
    items = defaultdict(dict)
    for r in rows:
        val = up(r.get(field)) if field == "readiness" else (r.get(field) or "").strip()
        if not val or not r.get("judge"):
            continue
        items[tuple((r.get(c) or "").strip() for c in item_cols)][r["judge"]] = val
    judges = args.judges.split(",") if args.judges else None
    pairs, diffs = [], []
    for key, jv in items.items():
        names = judges or sorted(jv)[:2]
        if len(names) < 2 or not all(n in jv for n in names[:2]):
            continue
        a, b = jv[names[0]], jv[names[1]]
        pairs.append((a, b))
        if a != b:
            diffs.append((key, names[0], a, names[1], b))
    po, kappa = cohen_kappa(pairs)
    print(f"판정 항목 {len(pairs)}개 · 필드 {field}")
    if not pairs:
        print("두 판정자가 함께 판정한 항목이 없음")
        return 0
    print(f"일치율 {po:.0%} · Cohen's kappa {('%.2f' % kappa) if kappa is not None else '산출 불가'}")
    if field == "score":
        near = sum(1 for a, b in pairs if num(a) is not None and num(b) is not None
                   and abs(num(a) - num(b)) <= 1) / len(pairs)
        print(f"±1점 이내 {near:.0%}")
    if diffs:
        print("\n불일치(제3 판정자 또는 합의 기록 필요):")
        for key, ja, a, jb, b in diffs[:args.limit]:
            label = "|".join(k for k in key if k)
            print(f"  - {label}: {ja}={a} / {jb}={b}")
    print("\n참고: kappa는 표본이 작으면 크게 흔들린다. 항목 30개 미만이면 수치보다 불일치 목록을 본다.")
    return 0


# ---------------------------------------------------------------- discriminate

def cmd_discriminate(args) -> int:
    rows = read_csv(args.runs)
    by_pid = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if exclusion_reason(r):
            continue
        rd = up(r.get("readiness"))
        if rd in READINESS:
            by_pid[pid_of(r)][r.get("model") or "(미기재)"].append(rd)
    out = []
    for pid, per_model in sorted(by_pid.items(), key=lambda x: (family(x[0]), x[0])):
        allv = [v for vs in per_model.values() for v in vs]
        nm = len(per_model)
        enough = nm >= args.min_models and all(len(v) >= args.min_rows for v in per_model.values())
        ready = allv.count("READY") / len(allv)
        regen = allv.count("REGEN") / len(allv)
        if not enough:
            verdict, hint = "표본 부족", "판단 보류"
        elif ready == 1:
            verdict, hint = "천장", "다음 회차부터 1회 회귀 감시. REGEN이 나오면 3회로 복귀"
        elif regen == 1:
            verdict, hint = "바닥", "현 세대 미해결로 기록. 1회 감시, 원인 관찰 유지"
        else:
            verdict, hint = "변별", "현행 반복 유지"
        out.append({"prompt_id": pid, "family": family(pid), "models": nm, "rows": len(allv),
                    "ready_rate": ready, "regen_rate": regen, "verdict": verdict, "hint": hint})
    if args.format == "json":
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0
    print("| 문항 | 계열 | 모델 | 행 | READY | REGEN | 판정 | 다음 회차 |")
    print("|---|---|---:|---:|---:|---:|---|---|")
    for o in out:
        print(f"| {o['prompt_id']} | {o['family']} | {o['models']} | {o['rows']} | "
              f"{pct(o['ready_rate'])} | {pct(o['regen_rate'])} | {o['verdict']} | {o['hint']} |")
    print("\n천장·바닥 판정은 같은 팩 버전·트랙에서 2회차 연속 같을 때만 적용한다. "
          "문항을 삭제하지 않는다(시계열 보존).")
    return 0


# ---------------------------------------------------------------- CLI

# ---------------------------------------------------------------- axes

def load_index(path: str) -> dict[str, dict]:
    rows = read_csv(path)
    return {up(r.get("id")): r for r in rows if r.get("id")}


def aes_label(r) -> str | None:
    m = AES_RE.search(r.get("observation") or "")
    return m.group(1).lower() if m else None


def axes_table(rows, index, with_secondary=False) -> dict:
    """결과 행을 능력 축 × 모델로 묶는다. 판정·순위는 만들지 않는다."""
    cells: dict = defaultdict(lambda: defaultdict(lambda: {
        "rows": 0, "scores": [], "ready": Counter(), "aes": Counter(), "codes": Counter(), "ids": set()}))
    unknown = Counter()
    for r in rows:
        if r.get("status") != "completed":
            continue
        pid = pid_of(r)
        item = index.get(pid)
        if not item:
            unknown[pid] += 1
            continue
        axes = [item.get("primary_axis")]
        if with_secondary:
            axes += (item.get("secondary_axes") or "").split()
        for ax in [a for a in axes if a]:
            c = cells[ax][r.get("model") or "(미기재)"]
            c["rows"] += 1
            c["ids"].add(pid)
            s = num(r.get("score"))
            if s is not None and pid not in DIAGNOSTIC_IDS:
                c["scores"].append(s)
            rd = up(r.get("readiness"))
            if rd in READINESS:
                c["ready"][rd] += 1
            lab = aes_label(r)
            if lab:
                c["aes"][lab] += 1
            c["codes"].update(split_codes(r.get("failure_codes")))
    return {"cells": cells, "unknown": unknown}


def render_axes_md(res, index) -> str:
    cells = res["cells"]
    L = ["# 능력 축별 근거 표", "",
         "이 표는 리포트 축 판정의 근거다. 축 판정(강점·사용 가능·조건부·약점)은 실제 이미지를 본 판정자가 내린다. "
         "점수를 합산하거나 순위를 만들지 않는다.", ""]
    planned = Counter(r.get("primary_axis") for r in index.values() if r.get("status") != "retired")
    for ax, label in AXES:
        L.append(f"## {ax} · {label}")
        if ax not in cells:
            L.append(f"\n미측정 — 색인의 주 축 문항 {planned.get(ax, 0)}개 중 실행 결과 없음.\n")
            continue
        L += ["", "| 모델 | 행 | 문항 | 이행 점수 평균(n) | READY/FIX/REGEN | 미감 히어로/보정/평범/결함 | 주요 실패 코드 |",
              "|---|---:|---|---:|---|---|---|"]
        for m, c in sorted(cells[ax].items()):
            sc = f"{statistics.mean(c['scores']):.2f} ({len(c['scores'])})" if c["scores"] else "—"
            rd = "/".join(str(c["ready"][k]) for k in READINESS)
            ae = "/".join(str(c["aes"][k]) for k in AES_LABELS) if c["aes"] else "—"
            codes = ", ".join(f"{k}×{v}" for k, v in c["codes"].most_common(3)) or "—"
            ids = " ".join(sorted(c["ids"]))
            L.append(f"| {m} | {c['rows']} | {ids} | {sc} | {rd} | {ae} | {codes} |")
        L.append("")
    if res["unknown"]:
        L.append("색인에 없는 prompt_id: " + ", ".join(f"{k}({v})" for k, v in sorted(res["unknown"].items())))
    return "\n".join(L)


def cmd_axes(args) -> int:
    index = load_index(args.index)
    bad = [k for k, r in index.items() if r.get("primary_axis") not in AXIS_LABEL]
    if bad:
        die("색인의 primary_axis 오류: " + ", ".join(bad))
    rows = read_csv(args.runs)
    res = axes_table(rows, index, args.with_secondary)
    if args.format == "json":
        out = {ax: {m: {"rows": c["rows"], "ids": sorted(c["ids"]), "scores": c["scores"],
                        "readiness": dict(c["ready"]), "aes": dict(c["aes"]), "codes": dict(c["codes"])}
                    for m, c in per.items()} for ax, per in res["cells"].items()}
        print(json.dumps({"axes": out, "unknown": dict(res["unknown"])}, ensure_ascii=False, indent=2))
    else:
        print(render_axes_md(res, index))
    return 0


def main(argv=None) -> int:
    _utf8_stdio()
    p = argparse.ArgumentParser(description=f"이미지 모델 평가 기록 집계 (score.py {VERSION})")
    p.add_argument("--version", action="version", version=VERSION)
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("check", help="CSV 스키마·값·논리 검증")
    c.add_argument("--runs", required=True)
    c.add_argument("--strict", action="store_true", help="경고도 종료코드 1")
    c.set_defaults(func=cmd_check)

    a = sub.add_parser("atoms", help="핵심/부수 원자 → 5점 앵커")
    a.add_argument("--core-total", type=int)
    a.add_argument("--core-pass", type=int)
    a.add_argument("--sub-total", type=int, default=0)
    a.add_argument("--sub-pass", type=int, default=0)
    a.add_argument("--defect", choices=["none", "minor", "major"], default="none")
    a.add_argument("--off-topic", action="store_true")
    a.add_argument("--total", type=int, help="v1 호환(모든 원자를 핵심으로)")
    a.add_argument("--passed", type=int, help="v1 호환")
    a.add_argument("--format", choices=["text", "json"], default="text")
    a.set_defaults(func=cmd_atoms)

    t = sub.add_parser("triage", help="스틸 판독 10체크 → I2V 후보 판정")
    for key, desc in TRIAGE_CHECKS:
        t.add_argument(f"--{key.replace('_', '-')}", dest=key, action="store_true", help=desc)
    t.add_argument("--csv", help="cut_id,model + 10개 체크 열(1/0)의 일괄 판정 CSV")
    t.add_argument("--format", choices=["text", "json"], default="text")
    t.set_defaults(func=cmd_triage)

    r = sub.add_parser("report", help="채택률·시퀀스·가시성·비용·모션 집계")
    r.add_argument("--runs", required=True)
    r.add_argument("--ledger")
    r.add_argument("--video", help="model,i2v_attempts,motion_failures CSV")
    r.add_argument("--planned-cuts", type=int, help="사전 정의 후보 컷 수(최종 채택률 분모)")
    r.add_argument("--retouch-rate", type=float, help="분당 수정 단가(ledger 금액이 없을 때만)")
    r.add_argument("--review-rate", type=float,
                   help="분당 판정 단가. runs의 review_seconds 합에 적용(ledger에 review가 없을 때만)")
    r.add_argument("--format", choices=["md", "json"], default="md")
    r.add_argument("--out")
    r.set_defaults(func=cmd_report)

    g = sub.add_parser("agree", help="2인 판정 일치율·kappa")
    g.add_argument("--runs", required=True)
    g.add_argument("--field", choices=["readiness", "score"], default="readiness")
    g.add_argument("--judges", help="비교할 두 판정자 'A,B' (기본: 항목별 이름순 앞 두 명)")
    g.add_argument("--limit", type=int, default=20)
    g.set_defaults(func=cmd_agree)

    d = sub.add_parser("discriminate", help="문항 변별력 → 천장/바닥 항목")
    d.add_argument("--runs", required=True)
    d.add_argument("--min-models", type=int, default=2)
    d.add_argument("--min-rows", type=int, default=2, help="모델당 최소 판정 행")
    d.add_argument("--format", choices=["md", "json"], default="md")
    d.set_defaults(func=cmd_discriminate)

    x = sub.add_parser("axes", help="문항 색인으로 능력 축별 근거 표")
    x.add_argument("--runs", required=True)
    x.add_argument("--index", default=DEFAULT_INDEX, help="item-index.csv 경로")
    x.add_argument("--with-secondary", action="store_true", help="보조 축에도 같은 행을 넣는다")
    x.add_argument("--format", choices=["md", "json"], default="md")
    x.set_defaults(func=cmd_axes)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
