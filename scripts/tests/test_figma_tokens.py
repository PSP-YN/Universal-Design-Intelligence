import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "figma_tokens.py"
spec = importlib.util.spec_from_file_location("figma_tokens", SCRIPT)
figma = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figma)


class FigmaTokenTests(unittest.TestCase):
    def test_build_sets_emit_typed_dtcg_2025_10_leaves(self):
        sets = figma.build_sets(figma.load_source())
        self.assertEqual(set(sets), {"core", "dark", "high-contrast-light", "high-contrast-dark", "compact"})
        self.assertEqual(sets["core"]["$schema"], figma.DTCG_SCHEMA)
        self.assertEqual(sets["core"]["color"]["semantic"]["action"]["$type"], "color")
        self.assertEqual(sets["core"]["color"]["semantic"]["action"]["$value"]["colorSpace"], "srgb")
        self.assertEqual(sets["core"]["color"]["semantic"]["action"]["$value"]["hex"], "#7d3d1c")
        self.assertEqual(sets["core"]["spacing"]["4"]["$type"], "dimension")
        self.assertEqual(sets["core"]["spacing"]["4"]["$value"], {"value": 16, "unit": "px"})
        self.assertEqual(sets["core"]["typography"]["line-body"]["$type"], "number")
        self.assertEqual(sets["core"]["typography"]["font-family-sans"]["$value"], ["Noto Sans", "Arial", "sans-serif"])
        self.assertEqual(sets["core"]["typography"]["size-4xl"]["$type"], "string")
        self.assertEqual(sets["core"]["motion"]["duration-fast"]["$value"], {"value": 120, "unit": "ms"})
        self.assertEqual(sets["core"]["motion"]["ease-standard"]["$value"], [0.2, 0.0, 0.0, 1.0])
        self.assertEqual(sets["dark"]["color"]["semantic"]["surface"]["$value"]["hex"], "#171a17")
        self.assertEqual(sets["compact"]["spacing"]["4"]["$value"], {"value": 12, "unit": "px"})

    def test_dtcg_validator_rejects_invalid_dimension_and_color_shapes(self):
        invalid_dimension = {"space": {"bad": {"$type": "dimension", "$value": "68ch"}}}
        invalid_color = {"color": {"bad": {"$type": "color", "$value": "#FFFFFF"}}}
        with self.assertRaisesRegex(ValueError, "invalid dimension"):
            figma.validate_dtcg_set("bad", invalid_dimension)
        with self.assertRaisesRegex(ValueError, "structured sRGB"):
            figma.validate_dtcg_set("bad", invalid_color)

    def test_export_and_manifest_are_deterministic_and_current(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "figma"
            count, source_hash = figma.export_tokens(output)
            self.assertGreater(count, 80)
            manifest = json.loads((output / "manifest.json").read_text())
            self.assertEqual(manifest["sourceSha256"], source_hash)
            self.assertEqual(len(manifest["tokenSets"]), 5)
            self.assertEqual(figma.check_exports(output), [])
            first = (output / "core.json").read_bytes()
            figma.export_tokens(output)
            self.assertEqual((output / "core.json").read_bytes(), first)

    def test_check_detects_stale_or_missing_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            errors = figma.check_exports(output)
            self.assertTrue(any("Missing generated export" in item for item in errors))
            figma.export_tokens(output)
            (output / "core.json").write_text("{}", encoding="utf-8")
            errors = figma.check_exports(output)
            self.assertIn("Stale generated export: core.json", errors)

    def test_review_reports_changes_additions_missing_tokens_and_type_mismatches(self):
        source_path = figma.SOURCE
        source_before = source_path.read_bytes()
        imported = figma.build_sets(figma.load_source())["core"]
        imported["color"]["semantic"]["action"]["$value"] = figma.color_value("#FF00FF")
        imported["color"]["semantic"]["action"]["$type"] = "dimension"
        del imported["spacing"]["1"]
        imported["custom"] = {"new-token": {"$type": "color", "$value": figma.color_value("#123456")}}
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "figma-import.json"
            input_path.write_text(json.dumps(imported), encoding="utf-8")
            report = figma.review_import(input_path, "core")
        self.assertIn("Changed: 1", report)
        self.assertIn("Added: 1", report)
        self.assertIn("Missing: 1", report)
        self.assertIn("Type mismatches: 1", report)
        self.assertIn("color.semantic.action", report)
        self.assertIn("custom.new-token", report)
        self.assertIn("Source SHA-256:", report)
        self.assertIn("Import SHA-256:", report)
        self.assertIn("never modifies canonical tokens", report)
        self.assertEqual(source_path.read_bytes(), source_before)

    def test_review_supports_tokens_studio_legacy_value_type_format(self):
        imported = {
            "color": {
                "semantic": {
                    "action": {"value": "#FF00FF", "type": "color"}
                }
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "legacy.json"
            input_path.write_text(json.dumps(imported), encoding="utf-8")
            report = figma.review_import(input_path, "core")
        self.assertIn("color.semantic.action", report)
        self.assertIn("Changed: 1", report)
        self.assertIn("Missing:", report)

    def test_review_accepts_legacy_font_type_alias(self):
        imported = {
            "typography": {
                "font-family-sans": {
                    "value": "Noto Sans, Arial, sans-serif",
                    "type": "fontFamilies",
                }
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "legacy-fonts.json"
            input_path.write_text(json.dumps(imported), encoding="utf-8")
            report = figma.review_import(input_path, "core")
        self.assertIn("Type mismatches: 0", report)
        self.assertNotIn("Changed values", report)

    def test_review_identical_dtcg_set_reports_no_differences(self):
        imported = figma.build_sets(figma.load_source())["dark"]
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "dark.json"
            input_path.write_text(json.dumps(imported), encoding="utf-8")
            report = figma.review_import(input_path, "dark")
        self.assertIn("No differences detected", report)

    def test_unknown_set_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "tokens.json"
            input_path.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unknown token set"):
                figma.review_import(input_path, "unknown")


if __name__ == "__main__":
    unittest.main()
