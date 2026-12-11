#!/usr/bin/env python3
"""score.py 회귀 테스트 (표준 라이브러리 unittest).

실행: python scripts/test_score.py
"""

import contextlib
import importlib.util
import io
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("score", os.path.join(HERE, "score.py"))
score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score)
EX = os.path.join(HERE, "examples")


def run(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        code = score.main(argv)
    return code, buf.getvalue()


def write_csv(tmp, name, text):
    path = os.path.join(tmp, name)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


class AtomsTest(unittest.TestCase):
    def test_core_failure_is_two(self):
        # T02 같은 2원자 문항에서 색이 뒤바뀌면 핵심 실패 → 2점 (v1의 비율 환산은 3점이었다)
        self.assertEqual(score.atoms_score(2, 1)[:2], (2, "REGEN"))

    def test_sub_missing_is_three(self):
        self.assertEqual(score.atoms_score(2, 2, 2, 1)[:2], (3, "REGEN"))

    def test_defect_levels(self):
        self.assertEqual(score.atoms_score(4, 4, 0, 0, "none")[:2], (5, "READY"))
        self.assertEqual(score.atoms_score(4, 4, 0, 0, "minor")[:2], (4, "FIX"))
        self.assertEqual(score.atoms_score(4, 4, 0, 0, "major")[:2], (3, "REGEN"))

    def test_off_topic(self):
        self.assertEqual(score.atoms_score(4, 4, off_topic=True)[0], 1)


class TriageTest(unittest.TestCase):
    def test_baked_surface_overrides_count(self):
        vals = {k: True for k, _ in score.TRIAGE_CHECKS}
        vals["no_baked_grain"] = False
        self.assertEqual(score.triage_verdict(vals)["verdict"], "재생성 권장")

    def test_thresholds(self):
        keys = [k for k, _ in score.TRIAGE_CHECKS if k != "no_baked_grain"]
        def verdict(n_fail):
            vals = {k: True for k, _ in score.TRIAGE_CHECKS}
            for k in keys[:n_fail]:
                vals[k] = False
            return score.triage_verdict(vals)["verdict"]
        self.assertEqual(verdict(2), "I2V 후보")
        self.assertEqual(verdict(3), "조건부")
        self.assertEqual(verdict(5), "스틸 전용")


class ExclusionTest(unittest.TestCase):
    def row(self, **kw):
        base = {"status": "completed", "score": "4", "readiness": "FIX", "prompt_id": "T01"}
        base.update(kw)
        return base

    def test_rules(self):
        self.assertIsNone(score.exclusion_reason(self.row()))
        self.assertIsNotNone(score.exclusion_reason(self.row(prompt_id="R12")))
        self.assertIsNotNone(score.exclusion_reason(self.row(prompt_id="I14")))
        self.assertIsNotNone(score.exclusion_reason(self.row(prompt_id="T30")))
        self.assertIsNotNone(score.exclusion_reason(self.row(prompt_id="I13", step="2")))
        self.assertIsNone(score.exclusion_reason(self.row(prompt_id="I13", step="3")))
        self.assertIsNotNone(score.exclusion_reason(self.row(prompt_id="P02")))
        self.assertIsNotNone(score.exclusion_reason(self.row(status="unsupported", score="")))

    def test_family(self):
        self.assertEqual(score.family("T01"), "bench")
        self.assertEqual(score.family("M05"), "motion")
        self.assertEqual(score.family("DW03"), "library")
        self.assertEqual(score.family("KT05"), "library")
        self.assertEqual(score.family("P01"), "policy")
        self.assertEqual(score.family("G1"), "policy")
        self.assertEqual(score.family("N01"), "core")
        self.assertEqual(score.family("N10"), "core")
        self.assertEqual(score.family("CR01"), "creative")
        self.assertEqual(score.family("CR38"), "creative")
        self.assertEqual(score.family("CR39"), "library")

    def test_aesthetic_codes_known(self):
        for code in ("AES-GENERIC", "AES-CLICHE", "COMP-DEFAULT", "STYLE-SKIN",
                     "OVERPOLISH", "FACE-SAME"):
            self.assertIn(code, score.ALL_CODES)


class CheckTest(unittest.TestCase):
    def test_sample_clean(self):
        code, out = run(["check", "--runs", os.path.join(EX, "runs-sample.csv"), "--strict"])
        self.assertEqual(code, 0, out)
        self.assertIn("문제 없음", out)

    def test_chain_steps_are_not_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = write_csv(tmp, "r.csv",
                          "prompt_id,model,status,chain_id,step,repeat,score,readiness\n"
                          "I13,m,completed,c1,1,1,4,FIX\nI13,m,completed,c1,2,1,4,FIX\n"
                          "I13,m,completed,c1,3,1,5,READY\n")
            code, out = run(["check", "--runs", p])
            self.assertNotIn("중복 키", out)

    def test_core_shots_and_unscored_yield(self):
        header = "prompt_id,model,status,track,chain_id,shot,score,final_accepted\n"
        with tempfile.TemporaryDirectory() as tmp:
            ok = write_csv(tmp, "yield.csv", header +
                           "N08,m,completed,yield-v1.0,s1,1,,true\n")
            code, out = run(["check", "--runs", ok, "--strict"])
            self.assertEqual(code, 0, out)
            bad = write_csv(tmp, "bad.csv", header +
                            "N08,m,completed,core-v1.0,,6,4,\n"
                            "N03,m,execution_error,yield-v1.0,,,,true\n")
            code, out = run(["check", "--runs", bad, "--strict"])
            self.assertEqual(code, 1)
            self.assertIn("N08 shot 오류", out)
            self.assertIn("chain_id가 비어 있음", out)
            self.assertIn("수율 승인", out)

    def test_detects_bad_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = write_csv(tmp, "r.csv",
                          "prompt_id,model,status,score,failure_codes,readiness,visibility\n"
                          "T01,m,unsupported,3,,,\n"
                          "T05,m,completed,4,COUNT-OF,FIX,V2\n"
                          "T08,m,completed,4,TEXT-COLLAPSE,FIX,\n"
                          "R12,m,completed,3,,REGEN,\n")
            code, out = run(["check", "--runs", p])
            self.assertEqual(code, 1)
            self.assertIn("score가 있음", out)          # 미지원에 점수
            self.assertIn("사전에 없음: COUNT-OF", out)  # 오타 코드
            self.assertIn("모션 코드", out)              # 정지 문항에 모션 코드
            self.assertIn("visibility", out)             # 코드 있는데 가시성 없음
            self.assertIn("진단", out)                   # R12 채점


class ReportTest(unittest.TestCase):
    def build(self, runs, ledger="", video="", **kw):
        with tempfile.TemporaryDirectory() as tmp:
            r = score.read_csv(write_csv(tmp, "r.csv", runs))
            l = score.read_csv(write_csv(tmp, "l.csv", ledger), allow_empty=True) if ledger else []
            v = score.read_csv(write_csv(tmp, "v.csv", video), allow_empty=True) if video else []
        return score.build_report(r, l, v, kw.get("planned"), kw.get("retouch"), kw.get("review"))

    RUNS = ("run_group_id,prompt_id,model,status,chain_id,step,score,readiness,final_accepted\n"
            "g,T01,m,completed,,,5,READY,true\n"
            "g,I13,m,completed,c1,1,4,FIX,\n"
            "g,I13,m,completed,c1,3,4,FIX,true\n"
            "g,R12,m,completed,,,3,REGEN,\n"
            "g,M01,m,completed,,,5,READY,true\n")

    def test_denominators_split_by_family(self):
        rep = self.build(self.RUNS)
        fam = rep["models"]["m"]["families"]
        self.assertEqual(fam["bench"]["n"], 2)    # T01 + I13 최종 단계
        self.assertEqual(fam["motion"]["n"], 1)   # M01은 58문항 분모와 분리

    def test_currencies_and_estimates_not_mixed(self):
        ledger = ("ledger_id,run_group_id,category,amount,currency,actual_or_estimate,retouch_minutes\n"
                  "L1,g,generation,10,USD,actual,0\n"
                  "L2,g,generation,500,credits,actual,0\n")
        c = self.build(self.RUNS, ledger)["models"]["m"]["cost"]
        self.assertIsNone(c["image_cost_per_cut"])
        self.assertIn("혼재", c["note"])
        ledger2 = ("ledger_id,run_group_id,category,amount,currency,actual_or_estimate,retouch_minutes\n"
                   "L1,g,generation,9,USD,actual,0\nL2,g,generation,100,USD,estimate,0\n")
        c2 = self.build(self.RUNS, ledger2)["models"]["m"]["cost"]
        self.assertAlmostEqual(c2["image_cost_per_cut"], 3.0)  # 9 / 승인 3컷, 추정 100 제외

    def test_retouch_not_double_counted(self):
        ledger = ("ledger_id,run_group_id,category,amount,currency,actual_or_estimate,retouch_minutes\n"
                  "L1,g,retouch,6,USD,actual,40\n")
        c = self.build(self.RUNS, ledger, retouch=0.5)["models"]["m"]["cost"]
        self.assertAlmostEqual(c["image_total"], 6.0)

    def test_video_excluded_from_image_cps_and_mr_zero(self):
        ledger = ("ledger_id,run_group_id,category,amount,currency,actual_or_estimate,retouch_minutes\n"
                  "L1,g,generation,3,USD,actual,0\nL2,g,video,30,USD,actual,0\n")
        video = "model,i2v_attempts,motion_failures\nm,4,4\n"
        m = self.build(self.RUNS, ledger, video)["models"]["m"]
        self.assertAlmostEqual(m["cost"]["image_cost_per_cut"], 1.0)
        self.assertAlmostEqual(m["cost"]["pipeline_cost_per_cut"], 11.0)
        self.assertEqual(m["mr"], 0.0)
        self.assertIsNone(m["effective_cut_cost"])
        md = score.render_md(self.build(self.RUNS, ledger, video))
        self.assertIn("산출 불가(MR=0)", md)       # MR=0이어도 표가 사라지지 않는다

    def test_ambiguous_group_warns(self):
        runs = ("run_group_id,prompt_id,model,status,score,readiness,final_accepted\n"
                "g,T01,a,completed,5,READY,true\ng,T01,b,completed,5,READY,true\n")
        ledger = ("ledger_id,run_group_id,category,amount,currency,actual_or_estimate,retouch_minutes\n"
                  "L1,g,generation,3,USD,actual,0\n")
        rep = self.build(runs, ledger)
        self.assertTrue(any("여러 모델" in w for w in rep["_meta"]["cost_warnings"]))

    def test_sequence(self):
        runs = "prompt_id,model,status,chain_id,shot,score\n" + "".join(
            f"R08,m,completed,s1,{i},{s}\n" for i, s in enumerate([5, 4, 4, 3, 4], 1))
        seq = self.build(runs)["sequences"]
        self.assertEqual(seq[0]["verdict"], "통과")
        runs2 = "prompt_id,model,status,chain_id,shot,score\n" + "".join(
            f"R08,m,completed,s1,{i},{s}\n" for i, s in enumerate([5, 3, 3, 4], 1))
        self.assertTrue(self.build(runs2)["sequences"][0]["verdict"].startswith("불완전"))

    def test_core_sequence_and_yield_have_separate_denominators(self):
        header = ("prompt_id,model,status,track,chain_id,shot,score,readiness,final_accepted\n")
        core = "".join(f"N08,m,completed,core-v1.0,s1,{i},5,READY,\n" for i in range(1, 6))
        legacy = "R08,m,completed,common-3x2,s1,1,4,FIX,\n"
        rep = self.build(header + core + legacy)
        per_prompt = {q["prompt_id"]: q for q in rep["sequences"]}
        self.assertEqual(per_prompt["N08"]["verdict"], "씬 연속성 별도 판정")
        self.assertEqual(per_prompt["R08"]["judged_shots"], 1)
        self.assertEqual(rep["models"]["m"]["families"]["core"]["n"], 5)
        self.assertEqual(rep["models"]["m"]["families"]["bench"]["n"], 1)
        self.assertIn("N08 시퀀스", score.render_md(rep))
        self.assertIn("R08 시퀀스", score.render_md(rep))

        yield_rows = ("N01,m,completed,yield-v1.0,,,,,true\n"
                      "N08,m,completed,yield-v1.0,s1,1,,,true\n"
                      "N03,m,execution_error,yield-v1.0,,,,,true\n"
                      "G1,m,completed,,,,,,true\n")
        yield_report = self.build(header + yield_rows, planned=70)
        report = yield_report["models"]["m"]
        self.assertEqual(report["accepted"], 2)
        self.assertAlmostEqual(report["adoption_rate"], 2 / 70)
        self.assertEqual(report["families"], {})
        self.assertEqual(yield_report["sequences"], [])

    def test_sample_report_renders_utf8(self):
        code, out = run(["report", "--runs", os.path.join(EX, "runs-sample.csv"),
                         "--ledger", os.path.join(EX, "ledger-sample.csv"),
                         "--video", os.path.join(EX, "video-sample.csv"),
                         "--planned-cuts", "14", "--retouch-rate", "0.5"])
        self.assertEqual(code, 0)
        self.assertIn("R08 시퀀스", out)
        self.assertIn("—", out)


class AgreeDiscriminateTest(unittest.TestCase):
    def test_kappa(self):
        po, k = score.cohen_kappa([("A", "A"), ("B", "B"), ("A", "B"), ("B", "A")])
        self.assertAlmostEqual(po, 0.5)
        self.assertAlmostEqual(k, 0.0)
        po, k = score.cohen_kappa([("A", "A"), ("B", "B")])
        self.assertAlmostEqual(k, 1.0)

    def test_agree_sample(self):
        code, out = run(["agree", "--runs", os.path.join(EX, "judges-sample.csv")])
        self.assertIn("일치율 60%", out)

    def test_ceiling(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = write_csv(tmp, "r.csv", "prompt_id,model,status,score,readiness\n" + "".join(
                f"T01,{m},completed,5,READY\n" for m in ("a", "a", "b", "b")))
            code, out = run(["discriminate", "--runs", p])
            self.assertIn("천장", out)


class IndexAndAxesTest(unittest.TestCase):
    """문항 색인이 참고 문서의 모든 ID를 덮고, 축 집계가 색인을 따르는지 확인한다."""

    def setUp(self):
        self.index = score.load_index(score.DEFAULT_INDEX)

    def test_index_covers_every_defined_id(self):
        import glob
        import re
        ref = os.path.join(HERE, "..", "references")
        pat = re.compile(r"^(?:#{2,4} |\*\*)((?:T|I|R|N|CR|DW|A|S|D|WF|KT|ED|P|M)\d{1,2})\s*[·:]", re.M)
        defined = set()
        for path in glob.glob(os.path.join(ref, "*.md")):
            with open(path, encoding="utf-8") as f:
                defined |= set(pat.findall(f.read()))
        self.assertEqual(defined - set(self.index), set())
        self.assertEqual(set(self.index) - defined, set())

    def test_index_values(self):
        clusters = {}
        for pid, r in self.index.items():
            self.assertIn(r["primary_axis"], score.AXIS_LABEL, pid)
            for ax in (r["secondary_axes"] or "").split():
                self.assertIn(ax, score.AXIS_LABEL, pid)
                self.assertNotEqual(ax, r["primary_axis"], pid)
            self.assertTrue(os.path.exists(os.path.join(HERE, "..", r["source"])), pid)
            for alias in (r["same_prompt_as"] or "").split("+"):
                if alias:
                    self.assertIn(alias, self.index, pid)
            if r["cluster"]:
                clusters.setdefault(r["cluster"], []).append(r["cluster_lead"] == "yes")
        for name, leads in clusters.items():
            self.assertEqual(sum(leads), 1, f"{name} 대표 문항은 하나")
            self.assertGreaterEqual(len(leads), 2, name)

    def test_axes_groups_by_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            runs = write_csv(tmp, "runs.csv",
                             "prompt_id,model,status,score,readiness,failure_codes,observation\n"
                             "CR01,m1,completed,,,AES-GENERIC,aes=average; pick=best\n"
                             "CR01,m1,completed,,,,aes=hero; pick=median\n"
                             "T08,m1,completed,5,READY,,\n"
                             "T08,m2,unsupported,,,,\n"
                             "ZZ99,m1,completed,,,,\n")
            res = score.axes_table(score.read_csv(runs), self.index)
            lgt = res["cells"]["LGT"]["m1"]
            self.assertEqual(lgt["rows"], 2)
            self.assertEqual(lgt["aes"]["hero"], 1)
            self.assertEqual(lgt["codes"]["AES-GENERIC"], 1)
            self.assertNotIn("m2", res["cells"]["TXT"])
            self.assertEqual(res["unknown"]["ZZ99"], 1)
            self.assertNotIn("AES", res["cells"])
            sec = score.axes_table(score.read_csv(runs), self.index, with_secondary=True)
            self.assertEqual(sec["cells"]["AES"]["m1"]["rows"], 2)
            code, out = run(["axes", "--runs", runs])
            self.assertEqual(code, 0)
            self.assertIn("미측정", out)


if __name__ == "__main__":
    unittest.main(verbosity=1)
