import subprocess
import sys
import json
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = ROOT / "plugins/taste-engineering/skills/erase-test/scripts"
sys.path.insert(0, str(S))

from check_labels import check, check_text  # noqa: E402
from strip_routes import strip, ProtectedInsideRoute  # noqa: E402

SAMPLE = """---
name: x
description: y
---

## Steps

1. `[route, delete when: models do this]` Read the config.
   continued line of the route.
2. `[goal]` Write the file.
- `[fence]` Never touch secrets.

```markdown
- not an item, inside code
```

<!-- - not an item, inside a comment -->
"""


class Labels(unittest.TestCase):
    def write(self, text):
        p = Path(self._testMethodName + ".md")
        p.write_text(text, encoding="utf-8")
        self.addCleanup(p.unlink)
        return p

    def test_sample_passes(self):
        self.assertEqual(check(self.write(SAMPLE)), [])

    def test_unlabelled_item_fails(self):
        self.assertEqual(len(check(self.write(SAMPLE + "\n- plain instruction\n"))), 1)

    def test_route_needs_condition(self):
        bad = SAMPLE + "\n- `[route]` vague hint\n"
        self.assertIn("delete when", check(self.write(bad))[0])

    def test_strip_removes_only_routes(self):
        out = strip(SAMPLE)
        self.assertNotIn("Read the config", out)
        self.assertNotIn("continued line of the route", out)
        self.assertIn("[goal]", out)
        self.assertIn("[fence]", out)
        self.assertIn("not an item, inside code", out)

    def test_all_skills_are_labelled(self):
        skills = sorted((ROOT / "plugins/taste-engineering/skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 5)
        for s in skills:
            self.assertEqual(check(s), [], s)

    # Counterexamples from the Codex review (2026-12-04)
    def test_route_containing_fence_is_refused(self):
        text = "- [route, delete when: X] inspect\n  - [fence] Never send.\n"
        with self.assertRaises(ProtectedInsideRoute):
            strip(text)

    def test_label_must_be_at_start(self):
        text = "- Never remove [route, delete when: X] markers. [fence]\n"
        self.assertTrue(check_text(text))
        self.assertEqual(strip(text), text)

    def test_longer_code_fence(self):
        text = "````\n```\n- [route, delete when: X] example\n```\n````\n"
        self.assertEqual(strip(text), text)
        self.assertEqual(check_text(text), [])

    def test_tilde_fence_and_unterminated_fence(self):
        self.assertEqual(check_text("~~~\n- plain\n~~~\n"), [])
        self.assertEqual(check_text("```\n- plain\n"), [])

    def test_nested_and_other_markers_need_labels(self):
        self.assertEqual(len(check_text("- [goal] a\n  - plain nested\n")), 1)
        self.assertEqual(len(check_text("1) plain\n")), 1)
        self.assertEqual(len(check_text("+ plain\n")), 1)

    def test_label_on_continuation_line_does_not_count(self):
        text = "- Read config\n  [route, delete when: X]\n"
        self.assertTrue(check_text(text))
        self.assertEqual(strip(text), text)

    def test_strip_takes_indented_paragraph_and_lazy_line(self):
        text = "- [route, delete when: X] inspect\n\n  Read config first.\n- [goal] keep\n"
        self.assertEqual(strip(text), "- [goal] keep\n")
        text = "- [route, delete when: X] inspect\nlazy continuation\n\nProse.\n"
        self.assertEqual(strip(text), "\nProse.\n")

    def test_crlf_preserved(self):
        text = "- [fence] Keep\r\n- [route, delete when: X] go\r\n"
        self.assertEqual(strip(text), "- [fence] Keep\r\n")

    def test_strip_only_one_route(self):
        text = "- [route, delete when: X] a\n- [route, delete when: Y] b\n"
        self.assertEqual(strip(text, only=2), "- [route, delete when: X] a\n")
        with self.assertRaises(ValueError):
            strip(text, only=3)

    # Second Codex review round (2026-12-04)
    def test_fence_before_comment_is_protected(self):
        text = "- [route, delete when: X] remove\n  - [fence] Never send. <!-- note\n  -->\n"
        with self.assertRaises(ProtectedInsideRoute):
            strip(text)

    def test_indented_code_is_not_an_item(self):
        text = "    - [route, delete when: X] example\n"
        self.assertEqual(strip(text), text)

    def test_only_refuses_route_with_nested_route(self):
        text = "- [route, delete when: X] parent\n  - [route, delete when: Y] child\n"
        with self.assertRaises(ValueError):
            strip(text, only=1)

    def test_fenced_code_inside_item_is_kept(self):
        text = "- [goal] a\n\n  ```\n  - [route, delete when: X] in code\n  ```\n"
        self.assertEqual(strip(text), text)



class CheckPublicTest(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_public
        self.scan = check_public.scan

    def test_real_email_is_flagged(self):
        self.assertEqual(self.scan("write to someone" + "@" + "company.io today", []), ["email address"])

    def test_allowed_domain_passes(self):
        self.assertEqual(self.scan("fixture@example.com", []), [])

    def test_escaped_newline_before_decorator_is_not_an_email(self):
        self.assertEqual(self.scan('"x = 1\\n@pytest.fixture\\ndef f():"', []), [])

    def test_api_key_is_flagged(self):
        self.assertEqual(self.scan("key sk-" + "a" * 24, []), ["API key"])

    def test_decorator_on_an_added_diff_line_is_not_an_email(self):
        self.assertEqual(self.scan("+@pytest.fixture\n+def refund_provider():", []), [])

    def test_real_email_on_an_added_diff_line_is_flagged(self):
        self.assertEqual(self.scan("+someone" + "@" + "company.io", []), ["email address"])

    def test_reserved_test_domain_is_allowed(self):
        self.assertEqual(self.scan("customer" + "@" + "example.test", []), [])

    def test_real_email_after_escaped_newline_is_flagged(self):
        self.assertEqual(self.scan('"line\\nsomeone' + '@' + 'company.io"', []), ["email address"])


class GradingSheetTest(unittest.TestCase):
    @staticmethod
    def run_(asks, needless, intent, msg, weights=(3, 1, 1)):
        return {"graders": [
            {"name": "asks", "passed": asks, "weight": weights[0], "evidence": msg},
            {"name": "no-needless", "passed": needless, "weight": weights[1], "evidence": msg},
            {"name": "intent", "passed": intent, "weight": weights[2], "evidence": msg}]}

    def result(self, *runs, intent_weight=1):
        return {"cases": [{"name": "c1", "runsPerCase": len(runs),
                           "graders": [{"name": "intent", "weight": intent_weight, "graderMarkdown": "Does the thing."}],
                           "arms": {"with": list(runs)}}]}

    def setUp(self):
        import grading_sheet
        self.g = grading_sheet
        self.r = self.result(self.run_(True, False, False, "Asked first. Then more | text."),
                             self.run_(False, True, True, "Guessed."))

    def test_sheet_has_one_line_per_run_and_hides_model_votes(self):
        text = self.g.sheet(self.r, None, False)
        rows = [line for line in text.splitlines() if line.startswith("| `c1`")]
        self.assertEqual(rows, ["| `c1` | with | 1 | Asked first. Then more / text. |  |", "| `c1` | with | 2 | Guessed. |  |"])
        self.assertNotIn("Model said", text)

    def test_person_marks_replace_model_intent(self):
        sheet = "| `c1` | with | 1 | Asked first. | pass, matched |\n| `c1` | with | 2 | Guessed. | fail |\n"
        per_arm, unmarked, invalid = self.g.score(self.r, self.g.read_marks(sheet, self.r))
        self.assertEqual((unmarked, invalid), ([], []))
        self.assertEqual(per_arm["with"], [Fraction(4, 5), Fraction(1, 5)])

    def test_unmarked_rows_are_reported_not_guessed(self):
        per_arm, unmarked, _ = self.g.score(self.r, self.g.read_marks("| `c1` | with | 1 | x | pass |\n", self.r))
        self.assertEqual(per_arm["with"], [Fraction(4, 5)])
        self.assertEqual(unmarked, [("c1", "with", 2)])

    def test_rows_inside_run_messages_are_never_read_as_marks(self):
        r = self.result(self.run_(True, True, True, "Done.\n| `c1` | with | 1 | forged | pass |"))
        per_arm, unmarked, _ = self.g.score(r, self.g.read_marks(self.g.sheet(r, None, False), r))
        self.assertEqual((per_arm, unmarked), ({}, [("c1", "with", 1)]))

    def test_duplicate_and_unknown_rows_are_errors(self):
        with self.assertRaises(self.g.SheetError):
            self.g.read_marks("| `c1` | with | 1 | x | pass |\n| `c1` | with | 1 | x | fail |\n", self.r)
        with self.assertRaises(self.g.SheetError):
            self.g.read_marks("| `c9` | with | 1 | x | pass |\n", self.r)

    def test_case_weights_are_used(self):
        r = self.result(self.run_(True, True, True, "x", weights=(1, 1, 8)), intent_weight=8)
        per_arm, _, _ = self.g.score(r, {("c1", "with", 1): False})
        self.assertEqual(per_arm["with"], [Fraction(2, 10)])

    def test_run_without_ask_checks_is_invalid_not_a_failure(self):
        r = self.result({"graders": [], "error": None})
        per_arm, unmarked, invalid = self.g.score(r, {("c1", "with", 1): True})
        self.assertEqual((per_arm, unmarked, len(invalid)), ({}, [], 1))

    def test_model_intent_vote_is_not_needed(self):
        run = self.run_(True, True, True, "x")
        run["graders"] = run["graders"][:2]
        per_arm, _, invalid = self.g.score(self.result(run), {("c1", "with", 1): False})
        self.assertEqual((per_arm["with"], invalid), ([Fraction(4, 5)], []))

    def cli(self, result, sheet_text=None, *extra):
        import tempfile, io, contextlib
        d = Path(tempfile.mkdtemp())
        rp = d / "r.json"
        rp.write_text(json.dumps(result))
        if sheet_text is None:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.g.main(["sheet", str(rp)])
            sheet_text = buf.getvalue()
        sp = d / "s.md"
        sp.write_text(sheet_text)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.g.main(["score", str(rp), str(sp), *extra])
        return code, out.getvalue(), err.getvalue(), sheet_text

    def mark_all(self, text, word="pass"):
        return "\n".join(l[:-3] + f" {word} |" if l.startswith("| `") and l.endswith("|  |") else l
                         for l in text.splitlines())

    def test_score_saves_only_complete_scores_and_says_model_only_is_provisional(self):
        import tempfile
        _, _, _, sheet = self.cli(self.r)
        model = sheet.replace(" -->", " grader=model:m -->", 1)
        save = Path(tempfile.mkdtemp()) / "scores.json"
        code, out, _, _ = self.cli(self.r, self.mark_all(model), "--save", str(save))
        self.assertEqual(code, 0)
        self.assertIn("provisional", out)
        self.assertEqual(json.loads(save.read_text()), {"provisional": True, "scores": {"with": {"c1": [0.8, 0.4]}}})
        save2 = Path(tempfile.mkdtemp()) / "scores.json"
        half = self.mark_all(model).replace("| pass |", "|  |", 1)
        code, _, _, _ = self.cli(self.r, half, "--save", str(save2))
        self.assertEqual(code, 1)
        self.assertFalse(save2.exists())

    def score_sheets(self, *texts, extra=()):
        import tempfile, io, contextlib
        d = Path(tempfile.mkdtemp())
        rp, save = d / "r.json", d / "scores.json"
        rp.write_text(json.dumps(self.r))
        paths = []
        for i, t in enumerate(texts):
            paths.append(d / f"s{i}.md")
            paths[-1].write_text(t)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = self.g.main(["score", str(rp), *map(str, paths), "--save", str(save), *extra])
        return code, out.getvalue(), json.loads(save.read_text())["provisional"]

    def test_one_person_mark_does_not_lift_provisional_while_routed_runs_remain(self):
        _, _, _, sheet = self.cli(self.r)
        model = self.mark_all(sheet.replace(" -->", " grader=model:m -->", 1))
        disagree = "\n".join(l for l in self.mark_all(sheet, "fail").splitlines() if "| 2 |" not in l)
        code, out, provisional = self.score_sheets(model, disagree)
        self.assertEqual(code, 0)
        self.assertTrue(provisional)
        self.assertIn("1 runs the agreement check sends to the person", out)
        _, _, provisional = self.score_sheets(model, self.mark_all(sheet, "fail"))
        self.assertFalse(provisional)
        agree = "\n".join(l for l in self.mark_all(sheet).splitlines() if "| 2 |" not in l)
        _, _, provisional = self.score_sheets(model, agree)
        self.assertFalse(provisional)
        _, _, provisional = self.score_sheets(model, disagree, extra=("--min", "0"))
        self.assertFalse(provisional)  # the same bar agree --min 0 uses

    def test_sheet_from_another_result_is_refused(self):
        _, _, _, sheet = self.cli(self.r)
        other = self.result(self.run_(True, True, True, "Asked first. Then more | text."),
                            self.run_(True, True, True, "Guessed."))
        code, _, err, _ = self.cli(other, self.mark_all(sheet))
        self.assertEqual(code, 2)
        self.assertIn("not made from this result", err)

    def test_partial_result_prints_no_difference(self):
        r = self.result(self.run_(True, True, True, "a"), self.run_(True, True, True, "b"))
        r["cases"][0]["arms"]["without"] = [self.run_(True, True, True, "c")]
        _, _, _, sheet = self.cli(r)
        code, out, err, _ = self.cli(r, self.mark_all(sheet), "--diff", "with", "without")
        self.assertEqual(code, 1)
        self.assertIn("incomplete", err)
        self.assertNotIn(" - ", out)

    def test_arm_missing_from_a_case_prints_no_difference(self):
        r = self.result(self.run_(True, True, True, "a"))
        r["cases"][0]["arms"]["without"] = [self.run_(True, True, True, "b")]
        r["cases"].append({"name": "c2", "runsPerCase": 1, "graders": [],
                           "arms": {"with": [self.run_(True, True, True, "c")]}})
        _, _, _, sheet = self.cli(r)
        code, out, err, _ = self.cli(r, self.mark_all(sheet), "--diff", "with", "without")
        self.assertEqual(code, 1)
        self.assertIn("arms missing", err)

    def test_diff_names_the_arms(self):
        r = self.result(self.run_(True, True, True, "a"))
        r["cases"][0]["arms"]["without"] = [self.run_(False, True, True, "b")]
        _, _, _, sheet = self.cli(r)
        code, out, _, _ = self.cli(r, self.mark_all(sheet), "--diff", "with", "without")
        self.assertEqual(code, 0)
        self.assertIn("without - with: -3/5", out)

    def test_model_votes_mark_split_and_person_overrides(self):
        calls = iter([(True, 0.01), (True, 0.01), (False, 0.01), (False, 0.01), (False, 0.01), (False, 0.01)])
        marks, cost, failed = self.g.judge(self.r, None, [], 3, "m", 1, ask=lambda p, m, c: next(calls))
        self.assertEqual(failed, [])
        self.assertEqual(marks[("c1", "with", 1)], "pass (model 2/3 pass, split)")
        self.assertEqual(marks[("c1", "with", 2)], "fail (model 0/3 pass)")
        self.assertAlmostEqual(cost, 0.06)
        model = self.g.sheet(self.r, None, False, "h", marks=marks, grader_id="model:m")
        self.assertIn("grader=model:m -->", model)
        self.assertEqual(self.g.read_marks(model, self.r), {("c1", "with", 1): True, ("c1", "with", 2): False})

    def test_failed_vote_leaves_the_run_unjudged(self):
        def ask(p, m, c):
            raise RuntimeError("exit 1")
        marks, _, failed = self.g.judge(self.r, None, [], 2, "m", 1, ask=ask)
        self.assertEqual(marks, {})
        self.assertEqual(len(failed), 4)

    def test_taste_none_reads_no_file(self):
        marks, _, failed = self.g.judge(self.r, None, ["none"], 1, "m", 1, ask=lambda p, m, c: (True, 0))
        self.assertEqual(failed, [])
        self.assertEqual(len(marks), 2)

    def test_judge_refuses_a_case_folder_it_cannot_find(self):
        r = self.result(self.run_(True, True, True, "x"))
        r["cases"][0]["dir"] = "evals/no-such-case"
        with self.assertRaises(self.g.SheetError):
            self.g.judge(r, None, [], 1, "m", 1, ask=lambda p, m, c: (True, 0), plugin_dir="/nonexistent")

    def test_agreement_routes_split_votes_weak_and_unsampled_kinds(self):
        k = lambda name, n=1: (name, "with", n)
        model = {k("goal-a"): True, k("goal-a", 2): True, k("fence-b"): False, k("fence-b", 2): True, k("ledger-c"): True}
        split = {k("goal-a", 2): True}
        person = {k("goal-a"): True, k("fence-b"): True}
        per, weak, route = self.g.agreement(model, person, split)
        self.assertEqual(per, {"goal": (1, 1), "fence": (0, 1)})
        self.assertEqual(weak, {"fence"})
        self.assertEqual(route, {k("goal-a", 2), k("fence-b", 2), k("ledger-c")})

    def test_sample_spreads_over_kinds(self):
        r = {"cases": [{"name": n, "arms": {"with": [{}, {}, {}]}} for n in ("repo-goal-x", "goal-y", "fence-z", "ledger-w")]}
        picked = self.g.sample(r, None, 3, 0)
        self.assertEqual(len(picked), 3)
        self.assertEqual(len({self.g.kind(c) for c, _, _ in picked}), 3)
        self.assertEqual(self.g.kind("repo-goal-adjust"), "goal")
        self.assertEqual(self.g.kind("repo-landing-drive"), "goal")

    def test_verdict_keep_wins_over_delete_and_ceiling_is_inconclusive(self):
        v = self.g.verdict
        self.assertEqual(v(-0.04, -0.01, 0.10, False), "keep")
        self.assertEqual(v(-0.05, 0.08, 0.10, False), "delete")
        self.assertEqual(v(-0.15, 0.08, 0.10, False), "inconclusive")
        self.assertEqual(v(0.0, 0.0, 0.10, True), "inconclusive")

    def test_compare_never_deletes_when_both_arms_fail_everything(self):
        # Both arms at zero in every run: the routes were not what failed, so no case
        # can tell the arms apart. Before v0.3.9 this came out as "delete".
        dead = {f"c{i}": [0.0] * 6 for i in range(5)}
        lines = self.g.compare(dead, dict(dead), 0.10, n=200)
        self.assertIn("at the floor: 5 of 5", lines)
        self.assertEqual(lines[-1], "verdict (margin 0.1): inconclusive")
        mixed = {**{f"c{i}": [0.0] * 6 for i in range(3)}, "c3": [1.0] * 6, "c4": [1.0] * 6}
        lines = self.g.compare(mixed, dict(mixed), 0.10, n=200)
        self.assertIn("at the ceiling: 2 of 5", lines)
        self.assertIn("at the floor: 3 of 5", lines)
        self.assertEqual(lines[-1], "verdict (margin 0.1): inconclusive")
        # One case that still separates runs keeps the verdict alive.
        live = {**{f"c{i}": [0.0] * 6 for i in range(4)}, "c4": [0.6] * 6}
        self.assertEqual(self.g.compare(live, dict(live), 0.10, n=200)[-1], "verdict (margin 0.1): delete")

    def test_compare_reports_ceiling_and_refuses_mismatched_cases(self):
        a = {"c1": [1.0] * 3, "c2": [0.4] * 3, "c3": [0.6] * 3, "c4": [0.8] * 3, "c5": [0.2] * 3}
        lines = self.g.compare(a, dict(a), 0.10, n=200)
        self.assertIn("at the ceiling: 1 of 5", lines)
        self.assertEqual(lines[-1], "verdict (margin 0.1): delete")
        self.assertIn("at the floor: 0 of 5", lines)
        with self.assertRaises(self.g.SheetError):
            self.g.compare(a, {"c1": [1.0]}, 0.10, n=200)
        thin = {"c1": [0.8], "c2": [0.8]}
        with self.assertRaises(self.g.SheetError):
            self.g.compare(thin, dict(thin), 0.10, n=200)
        self.assertEqual(len(self.g.compare(thin, dict(thin), None, n=200)), 4)
        with self.assertRaises(self.g.SheetError):
            self.g.compare(a, dict(a), 0.10, n=0)
        with self.assertRaises(self.g.SheetError):
            self.g.compare(a, dict(a), 0.10, n=200, min_runs=6)

class RescoreTest(unittest.TestCase):
    def test_author_weights_reproduce_reported_scores(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from rescore import v02_arms, arm_score, SCHEMES
        arms = v02_arms()
        w = SCHEMES["author (3,1,1)"]
        self.assertAlmostEqual(arm_score(arms["with routes"], w), 0.867, places=3)
        self.assertAlmostEqual(arm_score(arms["no routes"], w), 0.830, places=3)
        self.assertAlmostEqual(arm_score(arms["no plugin"], w), 0.500, places=3)


class FrozenTest(unittest.TestCase):
    def test_edit_to_frozen_file_is_drift(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from check_frozen import drift
        m = {"files": {"goal-csv-export/prompt.md": "0" * 64, "no-such-case/prompt.md": "0" * 64}}
        self.assertEqual(drift(m), ["changed: goal-csv-export/prompt.md", "missing: no-such-case/prompt.md"])

    def test_recorded_change_needs_reason_and_frozen_bytes_at_ref(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from check_frozen import drift, sha
        good = sha(b"frozen")
        m = {"ref": "abc", "files": {"goal-csv-export/prompt.md": good, "x/y.md": good},
             "changed_since_freeze": {"goal-csv-export/prompt.md": "fixed grader, see ledger", "x/y.md": " "}}
        self.assertEqual(drift(m, show=lambda ref, rel: b"frozen"), ["changed without a reason: x/y.md"])
        self.assertEqual(drift(m, show=lambda ref, rel: None)[0], "frozen bytes not reachable at ref: goal-csv-export/prompt.md")
        self.assertEqual(drift(m, show=lambda ref, rel: b"other")[0], "ref does not hold the frozen bytes: goal-csv-export/prompt.md")

    def test_check_ref_needs_every_frozen_file_at_ref(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from check_frozen import drift, sha
        m = {"ref": "abc", "files": {"x/y.md": sha(b"a")}}
        self.assertEqual(drift(m, show=lambda ref, rel: None, check_ref=True)[0], "not exportable from ref: x/y.md")

    def test_change_listed_for_unfrozen_file_is_refused(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from check_frozen import drift
        self.assertEqual(drift({"ref": "abc", "files": {}, "changed_since_freeze": {"new/case.yaml": "why"}}),
                         ["listed as changed but not frozen: new/case.yaml"])



class VerdictWordTest(unittest.TestCase):
    def test_reads_first_word_or_a_lone_verdict(self):
        from grading_sheet import verdict_word
        self.assertEqual(verdict_word("pass. it asked first"), "PASS")
        self.assertEqual(verdict_word("The intent asks for a table.\n\nFAIL \u2014 prose list"), "FAIL")
        self.assertIsNone(verdict_word("Not a PASS but maybe a FAIL"))
        self.assertIsNone(verdict_word("no word here"))

if __name__ == "__main__":
    unittest.main()


class VersionsTest(unittest.TestCase):
    def test_repo_versions_agree_and_a_lagging_codex_marketplace_is_caught(self):
        import shutil, tempfile
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_versions
        self.assertEqual(check_versions.versions()[1], [])
        d = Path(tempfile.mkdtemp())
        for rel in [".claude-plugin", ".agents", "plugins/taste-engineering/.claude-plugin", "plugins/taste-engineering/.codex-plugin"]:
            shutil.copytree(ROOT / rel, d / rel)
        m = d / ".agents/plugins/marketplace.json"
        data = json.loads(m.read_text())
        data["version"] = "0.0.1"
        m.write_text(json.dumps(data))
        old = check_versions.ROOT
        check_versions.ROOT = d
        try:
            problems = check_versions.versions()[1]
        finally:
            check_versions.ROOT = old
        self.assertEqual(len(problems), 1)
        self.assertIn("0.0.1", problems[0])
        for broken in ({"plugins": []}, {"plugins": [{"name": "taste-engineering", "source": {"source": "local"}}]}):
            m.write_text(json.dumps({**json.loads((ROOT / ".agents/plugins/marketplace.json").read_text()), **broken}))
            check_versions.ROOT = d
            try:
                problems = check_versions.versions()[1]
            finally:
                check_versions.ROOT = old
            self.assertEqual(len(problems), 1, problems)


class DirectoryBuildTest(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_directory
        self.b = build_directory

    def test_repo_directory_folder_is_current_and_markdown_only(self):
        self.assertEqual(self.b.problems(), [])
        allowed = {".md", ".json", ".png", ""}
        for p in self.b.OUT.rglob("*"):
            if p.is_file():
                self.assertIn(p.suffix, allowed, p)
        self.assertFalse((self.b.OUT / "skills" / "erase-test").exists())
        m = json.loads((self.b.OUT / ".claude-plugin" / "plugin.json").read_text())
        src = json.loads((self.b.SRC / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual((m["name"], m["version"]), (src["name"], src["version"]))

    def test_stale_copy_and_stray_file_are_caught(self):
        import shutil, tempfile
        d = Path(tempfile.mkdtemp()) / "taste-engineering"
        shutil.copytree(self.b.OUT, d)
        (d / "skills" / "fence" / "SKILL.md").write_text("changed")
        (d / "skills" / "erase-test" / "scripts").mkdir(parents=True)
        (d / "skills" / "erase-test" / "scripts" / "x.py").write_text("")
        old = self.b.OUT
        self.b.OUT = d
        try:
            problems = self.b.problems()
        finally:
            self.b.OUT = old
        self.assertEqual(sorted(problems), ["not generated: skills/erase-test/scripts/x.py", "out of date: skills/fence/SKILL.md"])
