import subprocess
import sys
import unittest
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


if __name__ == "__main__":
    unittest.main()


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

    def test_real_email_after_escaped_newline_is_flagged(self):
        self.assertEqual(self.scan('"line\\nsomeone' + '@' + 'company.io"', []), ["email address"])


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
