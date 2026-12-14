"""Accessibility, typography, and controller-hint contracts for Gaming Mode."""

from pathlib import Path
import re
import unittest

from gaming.backend.gamepad import gamepad_button_legend


ROOT = Path(__file__).resolve().parents[1]


class GamingAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qml = (ROOT / "gaming/qml/Main.qml").read_text(encoding="utf-8")
        cls.controller = (
            ROOT / "gaming/backend/controller.py"
        ).read_text(encoding="utf-8")

    def test_game_cards_have_accessible_names_and_selection_state(self):
        self.assertIn("Accessible.role: Accessible.Button", self.qml)
        self.assertIn("Accessible.name: gameCard.title", self.qml)
        self.assertIn(
            "Accessible.selected: window.selectedIndex === gameCard.index",
            self.qml,
        )
        self.assertIn("Accessible.description:", self.qml)

    def test_library_grid_and_category_buttons_are_named(self):
        self.assertIn("Accessible.role: Accessible.List", self.qml)
        self.assertIn('Accessible.name: "Bibliothèque de jeux"', self.qml)
        self.assertIn("Accessible.name: categoryButton.text", self.qml)

    def test_search_field_is_exposed_as_editable_text(self):
        self.assertIn("Accessible.role: Accessible.EditableText", self.qml)
        self.assertIn('Accessible.name: "Rechercher un jeu"', self.qml)

    def test_quick_panel_is_exposed_as_a_named_group(self):
        self.assertIn("Accessible.role: Accessible.Grouping", self.qml)
        self.assertIn('Accessible.name: "Panneau rapide Gaming"', self.qml)

    def test_empty_state_and_status_message_are_announced(self):
        self.assertIn("Accessible.role: Accessible.StaticText", self.qml)
        self.assertIn("Accessible.name: text", self.qml)
        self.assertIn('id: statusText', self.qml)
        self.assertIn("Accessible.description:", self.qml)

    def test_typography_uses_readable_tokens_and_no_sub_12px_literals(self):
        self.assertIn("property int fontMicro: 14", self.qml)
        self.assertIn("property int fontBody: 17", self.qml)
        self.assertIn("property int fontTitle: 26", self.qml)
        pixel_sizes = [
            int(value)
            for value in re.findall(r"font\.pixelSize\s*:\s*(\d+)", self.qml)
        ]
        self.assertFalse(
            [value for value in pixel_sizes if value < 12],
            "Gaming QML still contains text smaller than 12 px",
        )

    def test_game_tiles_are_responsive_and_source_labels_are_bounded(self):
        self.assertIn("cellWidth: Math.max(1, Math.floor(gameGrid.width / window.gameGridColumnCount()))", self.qml)
        self.assertIn("cellHeight: 190", self.qml)
        self.assertIn("Layout.preferredWidth: 88", self.qml)
        self.assertIn("Layout.preferredHeight: 126", self.qml)
        self.assertIn("elide: Text.ElideRight", self.qml)

    def test_focus_color_is_separate_from_selection_and_favorite_accents(self):
        self.assertIn("property color focusColor: themeColors.text", self.qml)
        self.assertIn("window.focusColor", self.qml)
        self.assertIn('color: window.magenta', self.qml)

    def test_warning_state_uses_shared_semantic_warning_not_the_favorite_accent(self):
        self.assertIn(
            'window.selectedInstallStatus === "Fichiers absents" ? window.themeColors.semantic_warning',
            self.qml,
        )
        self.assertIn('color: window.themeColors.semantic_warning', self.qml)
        self.assertNotIn('"#d5a45d"', self.qml)

    def test_controller_legend_is_exposed_to_qml(self):
        self.assertIn("def gamepadButtonLegend", self.controller)
        self.assertIn("text: leos.gamepadButtonLegend", self.qml)
        self.assertIn("ENTRÉE / ESPACE", self.qml)
        self.assertIn("ÉCHAP", self.qml)
        self.assertIn("F1", self.qml)

    def test_button_legend_matches_standard_and_named_controller_layouts(self):
        self.assertEqual(
            gamepad_button_legend("xbox"),
            "A · VALIDER   B · RETOUR",
        )
        self.assertEqual(
            gamepad_button_legend("nintendo"),
            "A · VALIDER   B · RETOUR",
        )
        self.assertEqual(
            gamepad_button_legend("playstation"),
            "× · VALIDER   ○ · RETOUR",
        )
        self.assertEqual(
            gamepad_button_legend("standard"),
            "BOUTON DU BAS · VALIDER   BOUTON DROIT · RETOUR",
        )
        self.assertEqual(
            gamepad_button_legend("custom"),
            "BOUTON DU BAS · VALIDER   BOUTON DROIT · RETOUR",
        )
        self.assertEqual(
            gamepad_button_legend([]),
            "BOUTON DU BAS · VALIDER   BOUTON DROIT · RETOUR",
        )

    def test_gamepad_status_uses_compact_accessible_surface(self):
        self.assertIn('Accessible.name: "État des manettes"', self.qml)
        self.assertIn("Accessible.description: leos.gamepadStatus", self.qml)
        self.assertIn("Layout.preferredWidth: window.width < 1180 ? 150 : window.width < 1360 ? 190 : 250", self.qml)
        self.assertIn("elide: Text.ElideRight", self.qml)
        self.assertIn("GradientStop { position: 0; color: window.accentA }", self.qml)
        self.assertIn("GradientStop { position: 1; color: window.accentB }", self.qml)

    def test_quick_panel_telemetry_uses_bounded_live_usage_bars(self):
        self.assertIn('text: "PERFORMANCES"', self.qml)
        for metric in ("cpuUsage", "memoryUsage", "gpuUsage"):
            self.assertIn(f"systemMonitor.{metric} >= 0", self.qml)
            self.assertIn(f"Math.min(100, systemMonitor.{metric})", self.qml)
        self.assertGreaterEqual(self.qml.count("color: window.accentA"), 3)
        self.assertGreaterEqual(self.qml.count("color: window.accentB"), 3)

    def test_gaming_navigation_columns_adapt_to_compact_windows(self):
        self.assertIn("window.width < 1180 ? 12 : 26", self.qml)
        self.assertIn("window.width < 1180 ? 150 : 190", self.qml)
        self.assertIn("window.width < 1180 ? 230 : 280", self.qml)
        self.assertIn("Layout.minimumWidth: 210", self.qml)

    def test_library_grid_and_directional_navigation_share_whole_visible_columns(self):
        self.assertIn("function gameGridColumnCount()", self.qml)
        self.assertIn("availableWidth < 480", self.qml)
        self.assertIn("Math.round(availableWidth / 300)", self.qml)
        self.assertIn("cellWidth: Math.max(1, Math.floor(gameGrid.width / window.gameGridColumnCount()))", self.qml)
        self.assertEqual(self.qml.count("const columns = window.gameGridColumnCount()"), 2)
        self.assertNotIn("Math.floor(gameGrid.width / gameGrid.cellWidth)", self.qml)

    def test_gaming_header_shortens_visible_labels_without_losing_accessible_names(self):
        for expression in (
            'window.width < 1024 ? "NOTIFS"',
            'window.width < 1024 ? "SILENCE"',
            'window.width < 1024 ? "ALERTES"',
            'window.width < 1024 ? "RAPIDE  ☰"',
            'Accessible.name: "Ouvrir le panneau rapide LEOS"',
            'Ouvrir le centre de notifications LEOS',
        ):
            with self.subTest(expression=expression):
                self.assertIn(expression, self.qml)
        self.assertIn("Désactiver le silence des notifications dans Gaming", self.qml)
        self.assertIn("Activer le silence des notifications dans Gaming", self.qml)

    def test_gaming_main_frame_and_search_width_are_responsive(self):
        self.assertIn("anchors.margins: window.width < 1280 || window.height < 760 ? 20 : 34", self.qml)
        self.assertIn("spacing: window.height < 760 ? 15 : 22", self.qml)
        self.assertIn("Math.max(170, Math.min(270, window.width * 0.19))", self.qml)



if __name__ == "__main__":
    unittest.main()
