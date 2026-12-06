import json
import unittest
from pathlib import Path

from scripts.validate_caption_layout import DEFAULT_CONFIG, validate_layout


class CaptionLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(DEFAULT_CONFIG.read_text(encoding="utf-8"))

    def valid_layout(self):
        return {
            "canvas": {"width": 1080, "height": 1920},
            "captions": [{"id": "hook", "text": "A clear message", "x": 10, "y": 60, "width": 80, "height": 12, "textColor": "#ffffff", "backgroundColor": "#263c33"}],
        }

    def test_valid_vertical_layout_passes(self):
        self.assertEqual(validate_layout(self.valid_layout(), "vertical-9x16", self.config), [])

    def test_caption_outside_safe_rectangle_fails(self):
        data = self.valid_layout()
        data["captions"][0]["y"] = 82
        self.assertTrue(any("exceeds safe rectangle" in issue for issue in validate_layout(data, "vertical-9x16", self.config)))

    def test_aspect_ratio_mismatch_fails(self):
        data = self.valid_layout()
        data["canvas"] = {"width": 1920, "height": 1080}
        self.assertTrue(any("aspect ratio" in issue for issue in validate_layout(data, "vertical-9x16", self.config)))

    def test_more_than_two_caption_lines_fails(self):
        data = self.valid_layout()
        data["captions"][0]["text"] = "One\nTwo\nThree"
        self.assertTrue(any("two-line" in issue for issue in validate_layout(data, "vertical-9x16", self.config)))

    def test_low_contrast_caption_fails(self):
        data = self.valid_layout()
        data["captions"][0]["textColor"] = "#777777"
        data["captions"][0]["backgroundColor"] = "#888888"
        self.assertTrue(any("below 4.5:1" in issue for issue in validate_layout(data, "vertical-9x16", self.config)))

    def test_unknown_preset_fails(self):
        self.assertTrue(any("Unknown preset" in issue for issue in validate_layout(self.valid_layout(), "platform-official", self.config)))

    def test_empty_caption_array_fails(self):
        data = self.valid_layout()
        data["captions"] = []
        self.assertTrue(any("non-empty array" in issue for issue in validate_layout(data, "vertical-9x16", self.config)))


if __name__ == "__main__":
    unittest.main()
