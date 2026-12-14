"""Responsive layout contracts for the LEOS mode selector."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
QML_PATH = ROOT / "launcher" / "qml" / "ModeSelector.qml"


class ModeSelectorResponsiveLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qml = QML_PATH.read_text(encoding="utf-8")

    def test_compact_layout_covers_short_and_narrow_displays(self):
        self.assertIn(
            "property bool compactLayout: window.height < 980 || window.width < 1120",
            self.qml,
        )

    def test_brand_header_reduces_its_vertical_footprint_on_compact_layouts(self):
        for expression in (
            "font.pixelSize: window.compactLayout ? 32 : 39",
            "font.pixelSize: window.compactLayout ? 36 : 48",
            "font.pixelSize: window.compactLayout ? 11 : 13",
            "topPadding: window.compactLayout ? 2 : 5",
        ):
            with self.subTest(expression=expression):
                self.assertIn(expression, self.qml)

    def test_onboarding_and_first_run_progress_use_compact_heights(self):
        self.assertIn(
            "Layout.preferredHeight: window.compactLayout ? 92 : 104",
            self.qml,
        )
        self.assertIn(
            "Layout.preferredHeight: window.compactLayout ? 70 : 82",
            self.qml,
        )
        self.assertIn("anchors.margins: window.compactLayout ? 14 : 18", self.qml)
        self.assertIn("anchors.margins: window.compactLayout ? 9 : 12", self.qml)

    def test_both_mode_cards_keep_their_content_and_cta_inside_compact_bounds(self):
        self.assertEqual(
            self.qml.count("implicitWidth: window.width < 1120 ? 280 : 520"),
            2,
        )
        self.assertEqual(
            self.qml.count("implicitHeight: window.compactLayout ? 276 : 340"),
            2,
        )
        self.assertEqual(
            self.qml.count("spacing: window.compactLayout ? 8 : 12"),
            2,
        )
        self.assertEqual(
            self.qml.count("Layout.preferredHeight: window.compactLayout ? 40 : 46"),
            2,
        )
        self.assertIn("spacing: window.compactLayout ? 14 : 24", self.qml)

    def test_compact_footer_keeps_status_and_controller_guidance_readable(self):
        self.assertIn("font.pixelSize: window.compactLayout ? 12 : 14", self.qml)
        self.assertIn("font.pixelSize: window.compactLayout ? 10 : 11", self.qml)
        self.assertIn("horizontalAlignment: Text.AlignHCenter", self.qml)
        self.assertIn("elide: Text.ElideRight", self.qml)


if __name__ == "__main__":
    unittest.main()
