import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_dr70_manual as manual


class ManualTests(unittest.TestCase):
    def setUp(self):
        self.doc = manual.load_json(manual.MANUAL)
        self.carlson = manual.load_json(manual.DATA / "carlson-fig1-f83.json")
        self.golden = {"observations": []}

    def check(self):
        return manual.check_document(self.doc, self.carlson, self.golden)

    def test_cli_checks_documentary_cases_and_carlson_row_ids(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "scripts/check_dr70_manual.py")],
            check=True, capture_output=True, text=True,
        )
        report = json.loads(result.stdout)
        self.assertEqual(
            (report["cases"], report["angles"], report["sec_rows"],
             report["printer_operations"], report["carlson_house_labels"]),
            (4, 12, 2, 5, 12),
        )
        self.assertEqual(report["instrumental_fidelity"], "NOT_RUN_NO_GOLDEN")
        self.assertEqual(report["sec_comparison"], "NOT_RUN_SEC_MODEL_UNVERIFIED")
        self.assertNotIn("comparisons", report)

    def test_golden_contamination_and_carlson_lineage_rejected(self):
        for update in ({"native_print_authenticated": True}, {"sample_split": "holdout"}):
            with self.subTest(update=update):
                original = self.doc
                self.doc = copy.deepcopy(original)
                self.doc.update(update)
                with self.assertRaisesRegex(ValueError, "cannot be promoted"):
                    self.check()
                self.doc = original
        self.golden["observations"].append({"source_family_id": manual.FAMILY})
        with self.assertRaisesRegex(ValueError, "instrumental corpus"):
            self.check()
        self.golden["observations"] = [{"source": {"url": self.doc["source"]["url"] + "#page=240"}}]
        with self.assertRaisesRegex(ValueError, "instrumental corpus"):
            self.check()
        self.golden["observations"].clear()
        self.carlson["source_family_id"] = manual.FAMILY
        with self.assertRaisesRegex(ValueError, "Carlson lineage"):
            self.check()

    def test_missing_printer_row_and_other_source_mismatch_are_rejected(self):
        house_tokens = self.doc["printer"]["table_houses"]["tokens"]
        removed = house_tokens.pop(3)
        with self.assertRaisesRegex(ValueError, "printer example changed"):
            self.check()
        house_tokens.insert(3, removed)
        self.carlson["readings"][2]["house"] = "H04"
        with self.assertRaisesRegex(ValueError, "house identifiers diverge"):
            self.check()

    def test_negative_ocr_precision_dms_and_clock(self):
        row = self.doc["cases"][0]["readings"][0]
        row["position"] += [0]
        with self.assertRaisesRegex(ValueError, "wrong source precision"):
            self.check()
        row["position"].pop()
        row["position"][2] = 60
        with self.assertRaisesRegex(ValueError, "invalid zodiac"):
            self.check()
        row["position"][2] = 6
        self.doc["cases"][0]["gmt"] = "07:00:00-06:00"
        with self.assertRaisesRegex(ValueError, "GMT must be supplied directly"):
            self.check()

    def test_western_longitude_and_wrapped_signed_difference(self):
        self.assertAlmostEqual(manual.geographic([84, 24, 0, "W"], latitude=False), -84.4)
        self.assertAlmostEqual(manual.geographic([0, 0, 30, "W"], latitude=False), -1 / 120)
        self.assertAlmostEqual(manual.arcseconds(0.001, 359.999), 7.2)
        self.assertAlmostEqual(manual.arcseconds(359.999, 0.001), -7.2)

    def test_wrong_bytes_cannot_verify_the_scan(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "different.pdf"
            path.write_bytes(b"not the source")
            with self.assertRaisesRegex(ValueError, "does not match"):
                manual.verify_pdf(path, self.doc["source"])

    @unittest.skipUnless(importlib.util.find_spec("swisseph"), "optional Swiss Ephemeris not installed")
    def test_actual_modern_backend_preserves_known_differences(self):
        import swisseph as swe
        rows = {(row["case"], row["field"]): row for row in manual.modern_comparisons(self.doc, swe)}
        self.assertEqual(len(rows), 12)
        carter = rows["CARTER-NATAL", "Sun"]
        self.assertEqual(carter["display_step_arcsec"], 1)
        self.assertFalse(carter["within_half_display_step"])
        self.assertAlmostEqual(carter["modern_minus_document_arcsec"], 2.42, delta=0.03)
        self.assertAlmostEqual(rows["CARTER-NATAL", "H10"]["modern_minus_document_arcsec"],
                               -7.50, delta=0.03)
        self.assertTrue(rows["CARTER-NATAL", "Uranus"]["motion_agrees"])
        leo_moon = rows["LEO-NATAL", "Moon"]
        self.assertAlmostEqual(leo_moon["modern_minus_document_arcsec"], 34.51, delta=0.03)
        self.assertFalse(leo_moon["within_half_display_step"])
        self.assertAlmostEqual(rows["LIST-SUN-FEB02", "Sun"]["modern_minus_document_arcsec"],
                               3.05, delta=0.03)


if __name__ == "__main__":
    unittest.main()
