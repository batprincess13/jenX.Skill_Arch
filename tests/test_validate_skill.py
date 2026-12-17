import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("validate_skill", Path(__file__).resolve().parents[1] / "tools" / "validate_skill.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ValidatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\n[manual](OPERATING_MANUAL.md)\n[ui](USER_INTERFACE.md)\n[tests](TEST_CASES.md)\n")
        self.write("OPERATING_MANUAL.md", "# Manual\n")
        self.write("USER_INTERFACE.md", "# Interface\n")
        self.write("TEST_CASES.md", "# Tests\n")

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def test_pass_and_version(self):
        issues, _, version = module.validate(self.root)
        self.assertEqual(issues, [])
        self.assertEqual(version, module.validate(self.root)[2])
        self.write("USER_INTERFACE.md", "# Changed")
        self.assertNotEqual(version, module.validate(self.root)[2])

    def test_missing_required(self):
        (self.root / "USER_INTERFACE.md").unlink()
        self.assertTrue(module.validate(self.root)[0])
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\n")
        self.assertFalse(module.validate(self.root, True)[0])

    def test_missing_link(self):
        self.write("OPERATING_MANUAL.md", "[missing](data.md)")
        self.assertIn("missing link target", module.validate(self.root)[0][0])

    def test_metadata(self):
        self.write("SKILL.md", "---\nname: Bad Name\n---\n[manual](OPERATING_MANUAL.md) [ui](USER_INTERFACE.md)")
        self.assertEqual(len(module.validate(self.root)[0]), 2)

    def test_external_and_fenced_links(self):
        self.write("OPERATING_MANUAL.md", "[web](https://example.com)\n```md\n[example](missing.md)\n```")
        issues, unchecked, _ = module.validate(self.root)
        self.assertEqual(issues, [])
        self.assertEqual(len(unchecked), 1)

    def test_outside_snapshot(self):
        self.write("OPERATING_MANUAL.md", "[outside](../secret.md)")
        self.assertIn("outside snapshot", module.validate(self.root)[0][0])

    def test_encoded_nested_path(self):
        self.write("reference/my file.md", "Reference")
        self.write("OPERATING_MANUAL.md", "[ref](reference/my%20file.md)")
        self.assertFalse(module.validate(self.root)[0])

    def test_balanced_parentheses_existing(self):
        self.write("reference/report(v2(beta)).md", "Reference")
        self.write("OPERATING_MANUAL.md", '[ref](reference/report(v2(beta)).md "title")')
        issues, unchecked, _ = module.validate(self.root)
        self.assertEqual((issues, unchecked), ([], []))

    def test_balanced_parentheses_missing_with_truncated_path(self):
        self.write("report(v2", "Decoy truncated file")
        self.write("OPERATING_MANUAL.md", "[missing](report(v2).md)")
        issues, _, _ = module.validate(self.root)
        self.assertEqual(len(issues), 1)
        self.assertIn("missing link target report(v2).md", issues[0])

    def test_escaped_parentheses_and_angle_destination(self):
        self.write("report(v2).md", "Reference")
        self.write("my report(v2).md", "Reference")
        self.write("OPERATING_MANUAL.md", r"[escaped](report\(v2\).md) [angle](<my report(v2).md>)")
        self.assertFalse(module.validate(self.root)[0])

    def test_parentheses_multiple_links_and_external(self):
        self.write("OPERATING_MANUAL.md", '[web](https://example.com/a(b)) [missing](absent(v2).md (title)) [next](USER_INTERFACE.md)')
        issues, unchecked, _ = module.validate(self.root)
        self.assertEqual(len(issues), 1)
        self.assertIn("absent(v2).md", issues[0])
        self.assertTrue(any("https://example.com/a(b)" in item for item in unchecked))

    def test_code_examples_ignored(self):
        self.write("OPERATING_MANUAL.md", "# Manual\n`[example](absent.md)`\n\n    [indented](absent.md)\n\n```md\n```not-a-close\n[still code](absent.md)\n```\n[actual](USER_INTERFACE.md)")
        self.assertFalse(module.validate(self.root)[0])

    def test_real_link_after_example(self):
        self.write("OPERATING_MANUAL.md", "`[example](absent.md)` [real](missing.md)")
        issues, _, _ = module.validate(self.root)
        self.assertEqual(len(issues), 1)
        self.assertIn("missing.md", issues[0])

    def test_no_core_routing(self):
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\nNo links")
        issues, warnings, _ = module.validate(self.root)
        self.assertEqual(len(issues), 2)
        self.assertTrue(all("missing direct Markdown route" in i for i in issues))
        self.assertTrue(any("USER_INTERFACE.md" in w for w in warnings))

    def test_code_or_image_not_routing(self):
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\n`[manual](OPERATING_MANUAL.md)` ![ui](USER_INTERFACE.md)")
        self.assertEqual(len(module.validate(self.root)[0]), 2)

    def test_orphan_warns_not_fails(self):
        self.write("extra.md", "Unused reference")
        issues, warnings, _ = module.validate(self.root)
        self.assertFalse(issues)
        self.assertTrue(any("extra.md" in w for w in warnings))

    def test_unterminated_metadata(self):
        self.write("SKILL.md", '---\nname: test-skill\ndescription: "invalid\n---\n[manual](OPERATING_MANUAL.md) [ui](USER_INTERFACE.md)')
        self.assertIn("unterminated quoted description", module.validate(self.root)[0][0])

    def test_block_description(self):
        self.write("SKILL.md", "---\nname: test-skill\ndescription: >\n  Example text\n---\n[manual](OPERATING_MANUAL.md) [ui](USER_INTERFACE.md)")
        self.assertFalse(module.validate(self.root)[0])

    def test_root_missing(self):
        self.assertIsNone(module.validate(self.root / "missing")[2])

    # F2: nested list content is prose, not indented code.
    def test_nested_list_missing_link_detected(self):
        self.write("OPERATING_MANUAL.md", "- Step\n    - see [ref](missing.md)\n")
        issues = module.validate(self.root)[0]
        self.assertEqual(len(issues), 1)
        self.assertIn("missing.md", issues[0])

    def test_nested_list_after_blank_detected(self):
        self.write("OPERATING_MANUAL.md", "1. Step\n\n    [ref](missing.md)\n")
        self.assertIn("missing.md", module.validate(self.root)[0][0])

    def test_routing_via_nested_list(self):
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\n1. Read:\n    - [m](OPERATING_MANUAL.md)\n    - [u](USER_INTERFACE.md)\n    - [t](TEST_CASES.md)\n")
        self.assertEqual(module.validate(self.root)[0], [])

    def test_indented_code_link_warns(self):
        self.write("OPERATING_MANUAL.md", "Text\n\n    [code](absent.md)\n")
        issues, warnings, _ = module.validate(self.root)
        self.assertEqual(issues, [])
        self.assertTrue(any("indented code block" in w for w in warnings))

    def test_indented_paragraph_continuation_checked(self):
        self.write("OPERATING_MANUAL.md", "Paragraph\n    continues [ref](missing.md)\n")
        self.assertIn("missing.md", module.validate(self.root)[0][0])

    # F3: HTML comments are not navigation.
    def test_html_comments_ignored(self):
        self.write("OPERATING_MANUAL.md", "<!-- [old](gone.md) -->\nA <!-- start\n[old](gone2.md)\nend --> [real](missing.md)\n")
        issues = module.validate(self.root)[0]
        self.assertEqual(len(issues), 1)
        self.assertIn("missing.md", issues[0])

    def test_unclosed_comment_fails(self):
        self.write("OPERATING_MANUAL.md", "Text\n<!-- never closed\n[real](missing.md)\n")
        issues = module.validate(self.root)[0]
        self.assertEqual(len(issues), 1)
        self.assertIn("OPERATING_MANUAL.md:2: unclosed HTML comment", issues[0])

    def test_code_block_nested_in_list_warns(self):
        self.write("OPERATING_MANUAL.md", "- Item\n\n        [example](absent.md)\n")
        issues, warnings, _ = module.validate(self.root)
        self.assertEqual(issues, [])
        self.assertTrue(any("indented code block" in w for w in warnings))

    def test_comment_marker_in_code_span_is_literal(self):
        self.write("OPERATING_MANUAL.md", "`<!--` [real](missing.md)\n")
        self.assertIn("missing.md", module.validate(self.root)[0][0])

    # F4: OS metadata does not change the fingerprint but is reported.
    def test_os_junk_excluded_and_reported(self):
        version = module.validate(self.root)[2]
        self.write(".DS_Store", "x")
        self.write("__MACOSX/._SKILL.md", "x")
        self.write("tools/Thumbs.db", "x")
        issues, warnings, junk_version = module.validate(self.root)
        self.assertEqual((issues, junk_version), ([], version))
        self.assertEqual(sum("OS metadata" in w for w in warnings), 3)

    # F5: missing test-case file warns, does not fail.
    def test_missing_test_cases_warns(self):
        (self.root / "TEST_CASES.md").unlink()
        self.write("SKILL.md", "---\nname: test-skill\ndescription: Test\n---\n[manual](OPERATING_MANUAL.md)\n[ui](USER_INTERFACE.md)\n")
        issues, warnings, _ = module.validate(self.root)
        self.assertEqual(issues, [])
        self.assertTrue(any("TEST_CASES.md not found" in w for w in warnings))

    def test_present_test_cases_no_warning(self):
        self.assertFalse(any("TEST_CASES" in w for w in module.validate(self.root)[1]))


if __name__ == "__main__":
    unittest.main()
