import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("evidence_register", ROOT / "tools/evidence-register/refresh_evidence_register.py")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class EvidenceRegisterTests(unittest.TestCase):
    def test_repository_register_is_current(self):
        self.assertEqual([], MODULE.validate(MODULE.DEFAULT_REGISTER, date(2026, 7, 13)))

    def test_overdue_entry_fails(self):
        source = json.loads(MODULE.DEFAULT_REGISTER.read_text(encoding="utf-8"))
        source["entries"][0]["recheck_due"] = "2026-01-01"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.json"
            path.write_text(json.dumps(source), encoding="utf-8")
            errors = MODULE.validate(path, date(2026, 7, 13))
        self.assertTrue(any("overdue" in error for error in errors))

    def test_overdue_entry_cannot_remain_verified_current(self):
        source = json.loads(MODULE.DEFAULT_REGISTER.read_text(encoding="utf-8"))
        source["entries"][0]["recheck_due"] = "2026-01-01"
        source["entries"][0]["status"] = "verified-current"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.json"
            path.write_text(json.dumps(source), encoding="utf-8")
            errors = MODULE.validate(path, date(2026, 7, 13))
        self.assertTrue(any("cannot remain verified-current" in error for error in errors))

    def test_repository_markdown_table_matches_the_json_register(self):
        self.assertEqual([], MODULE.check_markdown(MODULE.DEFAULT_REGISTER, MODULE.DEFAULT_MARKDOWN))

    def test_markdown_table_that_contradicts_the_json_fails(self):
        text = MODULE.DEFAULT_MARKDOWN.read_text(encoding="utf-8")
        # A valid register can have no stale entries. Corrupt an actual status.
        first = json.loads(MODULE.DEFAULT_REGISTER.read_text(encoding="utf-8"))["entries"][0]
        status = first["status"]
        other = "stale" if status == "verified-current" else "verified-current"
        original = f"| {status} |"
        self.assertIn(original, text)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.md"
            path.write_text(text.replace(original, f"| {other} |", 1), encoding="utf-8")
            errors = MODULE.check_markdown(MODULE.DEFAULT_REGISTER, path)
        self.assertTrue(any("differs" in error for error in errors), errors)

    def test_markdown_without_table_markers_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.md"
            path.write_text("# Register\n\n| ID | Status |\n| --- | --- |\n", encoding="utf-8")
            errors = MODULE.check_markdown(MODULE.DEFAULT_REGISTER, path)
        self.assertTrue(any("markers" in error for error in errors), errors)

    def test_write_markdown_is_idempotent(self):
        original = MODULE.DEFAULT_MARKDOWN.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.md"
            path.write_text(original, encoding="utf-8")
            MODULE.write_markdown(MODULE.DEFAULT_REGISTER, path)
            self.assertEqual(original, path.read_text(encoding="utf-8"))

    def test_retail_reference_has_no_unexpected_c0_controls(self):
        path = ROOT / "skills/industry-guides/retail/references/retail-breakeven-benchmarks.md"
        content = path.read_bytes()
        controls = [byte for byte in content if byte < 32 and byte not in (9, 10, 13)]
        self.assertEqual([], controls)


if __name__ == "__main__":
    unittest.main()
