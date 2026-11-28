#!/usr/bin/env python3
"""score.py — 이미지 모델 평가 기록 집계·원가 계산

표준 라이브러리만 사용한다. pandas 불필요.

서브커맨드
  check    기록 CSV의 스키마·값 검증
  atoms    원자 이진 판정 → 5점 환산
  triage   스틸 판독 10체크 → I2V 후보 판정
  report   runs + ledger 집계 → 채택률·가시성·컷당 원가·모션 지표

사용 예
  python3 score.py check --runs examples/runs-sample.csv
  python3 score.py atoms --total 4 --pass 3
  python3 score.py report --runs examples/runs-sample.csv \\
      --ledger examples/ledger-sample.csv \\
      --video examples/video-sample.csv \\
      --planned-cuts 12 --retouch-rate 0.5 --format md

주의
  - 여기서 산출하는 수치는 자체 운영 지표이며 공인 벤치마크가 아니다.
  - 자동 탈락 판정을 하지 않는다. 근거를 제시하고 결정은 사용자에게 남긴다.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict

# ---------------------------------------------------------------- 상수

RUN_REQUIRED = ["prompt_id", "model", "status"]
RUN_OPTIONAL = [
    "run_group_id", "variant", "language", "repeat", "chain_id", "step", "shot",
    "seed", "version", "output_uri", "observed_scope", "observation", "score",
    "failure_codes", "readiness", "visibility", "score_exclusion_reason",
    "final_accepted",
]

STATUS_OK = {"completed", "unsupported", "auth_error", "policy_refusal",
             "execution_error", "unreviewed"}

VIS_LEVELS = {"V1", "V2", "V3", "V4"}

# 5점 앵커 (rubric-scoring.md)
ATOM_ANCHORS = [(1.00, 5), (0.75, 4), (0.50, 3), (0.25, 2), (0.00, 1)]

TRIAGE_CHECKS = [
    ("silhouette", "실루엣 분리 — 팔다리가 몸통·배경에서 분리"),
    ("hands", "손 노출도 — 손가락이 과하게 가려지지 않음"),
    ("face_angle", "얼굴 각도 — 3/4 이상 정면"),
    ("depth_planes", "깊이 평면 — 전/중/후경 중 2개 이상 뚜렷"),
    ("headroom", "여백 — 헤드룸·룩스페이스 확보"),
    ("no_text", "문자 — 프레임 내 읽히는 문자 없음"),
    ("detail_density", "디테일 밀도 — 레이스·메쉬·머리다발 없음"),
    ("asymmetry", "대칭도 — 정대칭 아님"),
    ("no_baked_grain", "베이킹 그레인 — 그레인·비네트·할레이션 없음"),
    ("pose_unambiguous", "포즈 모호성 — 실루엣이 한 가지로 읽힘"),
]


# ---------------------------------------------------------------- 유틸

def die(msg: str, code: int = 2) -> None:
    print(f"[error] {msg}", file=sys.stderr)
    raise SystemExit(code)


def read_csv(path: str) -> list[dict]:
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = [dict(r) for r in csv.DictReader(f)]
    except FileNotFoundError:
        die(f"파일을 찾을 수 없음: {path}")
    if not rows:
        die(f"행이 없음: {path}")
    # 공백 제거
    return [{k.strip() if k else k: (v.strip() if isinstance(v, str) else v)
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


def pct(x: float | None) -> str:
    return "—" if x is None else f"{x:.0%}"


def money(x: float | None, cur: str = "") -> str:
    if x is None:
        return "산출 불가"
    return f"{x:,.2f}{(' ' + cur) if cur else ''}"


# ---------------------------------------------------------------- check

def cmd_check(args) -> int:
    rows = read_csv(args.runs)
    problems: list[str] = []
    header = set(rows[0].keys())

    for col in RUN_REQUIRED:
        if col not in header:
            problems.append(f"필수 열 없음: {col}")
    for col in header:
        if col not in RUN_REQUIRED and col not in RUN_OPTIONAL:
            problems.append(f"알 수 없는 열: {col} (오타 확인)")

    seen: dict[tuple, int] = {}
    for i, r in enumerate(rows, start=2):
        st = r.get("status", "")
        if st not in STATUS_OK:
            problems.append(f"{i}행 status 값 오류: '{st}'")
        sc = r.get("score")
        if sc not in (None, ""):
            s = num(sc)
            if s is None or not (1 <= s <= 5):
                problems.append(f"{i}행 score 범위 오류: '{sc}' (1~5 또는 공백)")
        rd = (r.get("readiness") or "").upper()
        if rd and rd not in {"READY", "FIX", "REGEN"}:
            problems.append(f"{i}행 readiness 값 오류: '{rd}'")
        vis = (r.get("visibility") or "").upper()
        if vis and vis not in VIS_LEVELS:
            problems.append(f"{i}행 visibility 값 오류: '{vis}' (V1~V4)")
        if truthy(r.get("final_accepted")) and (num(sc) or 0) < 3:
            problems.append(f"{i}행 논리 경고: score {sc}인데 final_accepted=true")

        key = (r.get("prompt_id"), r.get("model"), r.get("variant", ""),
               r.get("language", ""), r.get("repeat", ""), r.get("shot", ""))
        if key in seen:
            problems.append(f"{i}행 중복 키: {key} (2행에서 이미 사용)")
        seen[key] = i

    # 미검토 카운트
    unrev = sum(1 for r in rows if (r.get("status") == "completed")
                and r.get("score") in (None, ""))
    if unrev:
        problems.append(f"경고: completed인데 score가 없는 미검토 행 {unrev}개 "
                        f"(채택률 분모에서 제외됨)")

    print(f"검사 대상: {args.runs}  행 {len(rows)}")
    if not problems:
        print("문제 없음")
        return 0
    for p in problems:
        print(f"  - {p}")
    return 1 if args.strict else 0


# ---------------------------------------------------------------- atoms

def cmd_atoms(args) -> int:
    if args.total <= 0:
        die("--total은 1 이상")
    if not (0 <= args.passed <= args.total):
        die("--passed는 0 이상 --total 이하")
    ratio = args.passed / args.total
    score = 1
    for threshold, s in ATOM_ANCHORS:
        if ratio >= threshold:
            score = s
            break
    readiness = {5: "READY", 4: "FIX", 3: "REGEN", 2: "REGEN", 1: "REGEN"}[score]
    print(f"원자 {args.passed}/{args.total} = {ratio:.2f} → {score}점 / {readiness}")
    if args.format == "json":
        print(json.dumps({"atoms_total": args.total, "atoms_pass": args.passed,
                          "ratio": round(ratio, 4), "score": score,
                          "readiness": readiness}, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------- triage

def cmd_triage(args) -> int:
    vals = {
        "silhouette": args.silhouette,
        "hands": args.hands,
        "face_angle": args.face_angle,
        "depth_planes": args.depth_planes,
        "headroom": args.headroom,
        "no_text": args.no_text,
        "detail_density": args.detail_density,
        "asymmetry": args.asymmetry,
        "no_baked_grain": args.no_baked_grain,
        "pose_unambiguous": args.pose_unambiguous,
    }
    passed = sum(1 for v in vals.values() if v)
    fails = [k for k, v in vals.items() if not v]

    if passed >= 8:
        verdict = "I2V 후보"
        action = "그대로 모션 시험에 투입"
    elif passed >= 6:
        verdict = "조건부"
        action = "카메라 무브 제한 후 투입"
    else:
        verdict = "스틸 전용"
        action = "I2V 제외, 스틸 납품에만 사용"

    print(f"스틸 판독 {passed}/10 → {verdict}")
    print(f"  조치: {action}")
    if fails:
        print(f"  실패: {', '.join(fails)}")
    if not vals["no_baked_grain"]:
        print("  ⚠ BAKED-GRAIN은 보정으로 살릴 수 없음 — 재생성 권장")
    if args.format == "json":
        print(json.dumps({"passed": passed, "verdict": verdict,
                          "failed_checks": fails}, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------- report

def _judged_rows(rows):
    out = []
    for r in rows:
        if r.get("status") != "completed":
            continue
        if r.get("score") in (None, ""):
            continue
        if (r.get("score_exclusion_reason") or "").strip():
            continue
        out.append(r)
    return out


def _model_groups(rows):
    g = defaultdict(list)
    for r in rows:
        g[r.get("model") or "(미기재)"].append(r)
    return dict(sorted(g.items()))


def _group_to_model(rows):
    m = {}
    for r in rows:
        rg = r.get("run_group_id") or ""
        if rg and rg not in m:
            m[rg] = r.get("model") or "(미기재)"
    return m


def compute_model(rows, planned_cuts=None):
    judged = _judged_rows(rows)
    n = len(judged)
    ready = sum(1 for r in judged if (r.get("readiness") or "").upper() == "READY")
    fix = sum(1 for r in judged if (r.get("readiness") or "").upper() == "FIX")
    regen = sum(1 for r in judged if (r.get("readiness") or "").upper() == "REGEN")
    accepted = sum(1 for r in rows if truthy(r.get("final_accepted")))

    status = Counter(r.get("status") for r in rows)
    codes = Counter()
    vis = Counter()
    fail_with_code = 0
    for r in judged:
        fc = (r.get("failure_codes") or "").strip()
        if not fc:
            continue
        fail_with_code += 1
        for c in fc.replace(";", ",").split(","):
            c = c.strip()
            if c:
                codes[c] += 1
        v = (r.get("visibility") or "").upper()
        if v in VIS_LEVELS:
            vis[v] += 1

    v3v4 = vis.get("V3", 0) + vis.get("V4", 0)
    return {
        "n_judged": n,
        "ready": ready, "fix": fix, "regen": regen,
        "ready_rate": (ready / n) if n else None,
        "fix_rate": (fix / n) if n else None,
        "candidate_rate": ((ready + fix) / n) if n else None,
        "accepted": accepted,
        "adoption_rate": (accepted / planned_cuts) if planned_cuts else
                         ((accepted / n) if n else None),
        "adoption_basis": "planned_cuts" if planned_cuts else "n_judged",
        "status": dict(status),
        "fail_codes": dict(codes.most_common()),
        "visibility": dict(sorted(vis.items())),
        "fail_with_code": fail_with_code,
        "v3v4_ratio": (v3v4 / fail_with_code) if fail_with_code else None,
    }


def compute_costs(rows, ledger, group2model, retouch_rate=None):
    """모델별 비용 집계. ledger의 run_group_id로 모델을 연결한다."""
    by_model = defaultdict(lambda: {"gen": 0.0, "retouch_hours_amt": 0.0,
                                    "other": 0.0, "minutes": 0.0,
                                    "currency": Counter(), "entries": 0,
                                    "unmapped": 0, "derived": 0})
    for e in ledger:
        cat = (e.get("category") or "").lower()
        amt = num(e.get("amount"), 0.0) or 0.0
        mins = num(e.get("retouch_minutes"), 0.0) or 0.0
        rg = e.get("run_group_id") or ""
        model = group2model.get(rg)
        if model is None:
            model = "(미매핑)"
            by_model[model]["unmapped"] += 1
        b = by_model[model]
        b["entries"] += 1
        b["minutes"] += mins
        if e.get("currency"):
            b["currency"][e["currency"]] += 1
        if cat == "generation":
            b["gen"] += amt
        elif cat == "retouch":
            # 금액이 기록돼 있으면 그 값을 쓰고, 없을 때만 분×단가로 환산한다.
            # 둘 다 적용하면 이중 계상이 된다.
            if amt > 0:
                b["retouch_hours_amt"] += amt
            elif retouch_rate is not None and mins > 0:
                b["retouch_hours_amt"] += mins * retouch_rate
                b["derived"] += 1
        else:
            b["other"] += amt

    out = {}
    for model, b in by_model.items():
        cur = b["currency"].most_common(1)[0][0] if b["currency"] else ""
        retouch_total = b["retouch_hours_amt"]
        total = b["gen"] + retouch_total + b["other"]
        out[model] = {
            "generation": b["gen"],
            "retouch": retouch_total,
            "other": b["other"],
            "total": total,
            "minutes": b["minutes"],
            "currency": cur,
            "entries": b["entries"],
            "unmapped": b["unmapped"],
            "retouch_derived": b["derived"],
        }
    return out


def compute_video(video_rows, retouch_rate=None):
    out = {}
    for r in video_rows:
        model = r.get("model") or "(미기재)"
        att = num(r.get("i2v_attempts"), 0) or 0
        fail = num(r.get("motion_failures"), 0) or 0
        if att <= 0:
            continue
        mr = (att - fail) / att
        out[model] = {"i2v_attempts": int(att), "motion_failures": int(fail),
                      "mr": mr}
    return out


def build_report(rows, ledger, video_rows, planned_cuts, retouch_rate):
    models = _model_groups(rows)
    g2m = _group_to_model(rows)
    costs = compute_costs(rows, ledger, g2m, retouch_rate)
    vids = compute_video(video_rows, retouch_rate) if video_rows else {}

    report = {}
    for model, mrows in models.items():
        stat = compute_model(mrows, planned_cuts)
        cost = costs.get(model)
        if cost and stat["accepted"]:
            per_cut = cost["total"] / stat["accepted"]
        else:
            per_cut = None
        eff = None
        vinfo = vids.get(model, {})
        mr = vinfo.get("mr")
        if per_cut is not None and mr:
            eff = per_cut / mr
        report[model] = {
            **stat,
            "cost": cost,
            "cost_per_accepted_cut": per_cut,
            "mr": mr,
            "i2v_attempts": vinfo.get("i2v_attempts"),
            "motion_failures": vinfo.get("motion_failures"),
            "effective_cut_cost": eff,
        }
    # ledger에만 있고 runs에 없는 모델
    for model, cost in costs.items():
        if model not in report:
            report[model] = {"n_judged": 0, "cost": cost,
                             "cost_per_accepted_cut": None,
                             "note": "runs에 해당 모델 행이 없음"}
    return report


def render_md(rep, planned_cuts) -> str:
    L = []
    L.append("# 평가 집계 결과\n")
    L.append(f"채택률 기준: {'사전 정의 후보 컷 수 ' + str(planned_cuts) if planned_cuts else '판정 완료 수(N)'}\n")
    L.append("## 1. 채택률\n")
    L.append("| 모델 | N(판정) | READY | FIX | REGEN | 바로 사용 | 수정 후 가능 | 후보율 | 최종 승인 | 채택률 |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for m, s in rep.items():
        if not s.get("n_judged"):
            continue
        L.append(f"| {m} | {s['n_judged']} | {s['ready']} | {s['fix']} | {s['regen']} | "
                 f"{pct(s['ready_rate'])} | {pct(s['fix_rate'])} | {pct(s['candidate_rate'])} | "
                 f"{s['accepted']} | {pct(s['adoption_rate'])} |")
    L.append("\n> READY+FIX를 '채택'으로 부풀리지 않는다. 최종 승인 수는 실제 승인 기록에서만 센다.\n")

    L.append("## 2. 실행 상태 (분모 밖)\n")
    L.append("| 모델 | completed | unsupported | auth_error | policy_refusal | execution_error |")
    L.append("|---|---:|---:|---:|---:|---:|")
    for m, s in rep.items():
        if not s.get("n_judged"):
            continue
        st = s.get("status", {})
        L.append(f"| {m} | {st.get('completed', 0)} | {st.get('unsupported', 0)} | "
                 f"{st.get('auth_error', 0)} | {st.get('policy_refusal', 0)} | "
                 f"{st.get('execution_error', 0)} |")

    L.append("\n## 3. 실패 코드 · 가시성\n")
    L.append("| 모델 | V1 | V2 | V3 | V4 | V3+V4 비율 | 주요 코드 |")
    L.append("|---|---:|---:|---:|---:|---:|---|")
    for m, s in rep.items():
        if not s.get("n_judged"):
            continue
        v = s.get("visibility", {})
        top = ", ".join(f"{c}({n})" for c, n in list(s.get("fail_codes", {}).items())[:4]) or "—"
        L.append(f"| {m} | {v.get('V1', 0)} | {v.get('V2', 0)} | {v.get('V3', 0)} | "
                 f"{v.get('V4', 0)} | {pct(s.get('v3v4_ratio'))} | {top} |")
    L.append("\n> V3(200% 확대)·V4(영상화 후)는 판정 인건비와 재작업을 키운다. 점수가 같아도 이 비율이 낮은 쪽이 유리하다.\n")

    L.append("## 4. 비용\n")
    L.append("| 모델 | 생성비 | 수정비 | 기타 | 합계 | 통화 | 수정 분 | 승인 컷 | 컷당 원가 |")
    L.append("|---|---:|---:|---:|---:|---|---:|---:|---:|")
    for m, s in rep.items():
        c = s.get("cost")
        if not c:
            continue
        L.append(f"| {m} | {c['generation']:,.2f} | {c['retouch']:,.2f} | {c['other']:,.2f} | "
                 f"{c['total']:,.2f} | {c['currency'] or '—'} | {c['minutes']:.0f} | "
                 f"{s.get('accepted', 0)} | {money(s.get('cost_per_accepted_cut'), c['currency'])} |")
    L.append("\n> 승인 0컷이면 컷당 원가는 산출 불가로 둔다. 크레딧을 임의 환율로 통화 환산하지 않는다.\n")

    has_video = any(s.get("mr") for s in rep.values())
    if has_video:
        L.append("## 5. 모션 지표\n")
        L.append("| 모델 | I2V 시도 | 모션 실패 | MR(통과율) | 유효 컷 원가 |")
        L.append("|---|---:|---:|---:|---:|")
        for m, s in rep.items():
            if not s.get("mr"):
                continue
            v = s.get("mr")
            L.append(f"| {m} | {s.get('i2v_attempts', '—')} | {s.get('motion_failures', '—')} | "
                     f"{v:.2f} | {money(s.get('effective_cut_cost'))} |")
        L.append("\n> 유효 컷 원가 = 컷당 원가 ÷ MR. MR을 측정하지 않은 모델은 이 표에서 제외한다(추정으로 채우지 않는다).\n")

    L.append("## 6. 해석 시 유의\n")
    L.append("- 이 표는 순위를 만들기 위한 것이 아니다. 용도별 라우팅 근거로만 쓴다.")
    L.append("- 한 문항·한 컷의 실패로 모델 전체를 규정하지 않는다.")
    L.append("- 미학 판단은 이 표에 넣지 않는다. 관찰 서술에서 별도로 다룬다.")
    return "\n".join(L)


def cmd_report(args) -> int:
    rows = read_csv(args.runs)
    ledger = read_csv(args.ledger) if args.ledger else []
    video = read_csv(args.video) if args.video else []
    if args.planned_cuts is not None and args.planned_cuts <= 0:
        die("--planned-cuts는 1 이상")

    rep = build_report(rows, ledger, video, args.planned_cuts, args.retouch_rate)

    if args.format == "json":
        print(json.dumps(rep, ensure_ascii=False, indent=2, default=str))
    else:
        print(render_md(rep, args.planned_cuts))

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            if args.format == "json":
                f.write(json.dumps(rep, ensure_ascii=False, indent=2, default=str))
            else:
                f.write(render_md(rep, args.planned_cuts))
        print(f"\n[저장] {args.out}", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="이미지 모델 평가 기록 집계")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("check", help="CSV 스키마·값 검증")
    c.add_argument("--runs", required=True)
    c.add_argument("--strict", action="store_true", help="문제 발견 시 종료코드 1")
    c.set_defaults(func=cmd_check)

    a = sub.add_parser("atoms", help="원자 판정 → 5점 환산")
    a.add_argument("--total", type=int, required=True)
    a.add_argument("--passed", type=int, required=True)
    a.add_argument("--format", choices=["text", "json"], default="text")
    a.set_defaults(func=cmd_atoms)

    t = sub.add_parser("triage", help="스틸 판독 10체크 → I2V 후보 판정")
    for key, _desc in TRIAGE_CHECKS:
        t.add_argument(f"--{key.replace('_', '-')}", action="store_true",
                       help=_desc)
    t.add_argument("--format", choices=["text", "json"], default="text")
    t.set_defaults(func=cmd_triage)

    r = sub.add_parser("report", help="채택률·가시성·비용 집계")
    r.add_argument("--runs", required=True)
    r.add_argument("--ledger")
    r.add_argument("--video", help="모델별 i2v_attempts·motion_failures CSV")
    r.add_argument("--planned-cuts", type=int,
                   help="사전 정의 후보 컷 수. 없으면 N을 분모로 쓴다")
    r.add_argument("--retouch-rate", type=float,
                   help="분당 수정 단가(통화). ledger의 retouch_minutes에 곱한다")
    r.add_argument("--format", choices=["md", "json"], default="md")
    r.add_argument("--out")
    r.set_defaults(func=cmd_report)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
