"""Coverage and integrity tests for the expanded design knowledge + anti-slop corpus."""
import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/studio-grade-web-transformation/SKILL.md"
REF = ROOT / "skills/studio-grade-web-transformation/references"
VENDOR = ROOT / "skills/studio-grade-web-transformation/vendor"


class DesignKnowledgeCoverageTests(unittest.TestCase):
    def test_required_modules_exist(self):
        modules = [
            "design-knowledge-master-index.md",
            "design-laws-and-principles-atlas.md",
            "visual-design-composition-typography-color.md",
            "brand-identity-and-art-direction-system.md",
            "interaction-ux-research-and-information-architecture.md",
            "design-methodologies-and-operating-model.md",
            "motion-animation-and-character-craft.md",
            "conversion-copywriting-and-ethical-behavioral-design.md",
            "learning-experience-and-game-ux.md",
            "design-systems-accessibility-performance-and-quality.md",
            "reference-and-asset-sourcing-atlas.md",
            "ai-design-quality-and-visual-evaluation.md",
            "ai-slop-evolution-watch.md",
            "complete-slop-catalog-routing.md",
        ]
        missing = [name for name in modules if not (REF / name).is_file()]
        self.assertEqual(missing, [])

    def test_main_skill_always_routes_to_anti_slop(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("design-knowledge-master-index.md", text)
        self.assertIn("ai-slop-evolution-watch.md", text)
        self.assertIn("complete-slop-catalog-routing.md", text)
        self.assertIn("always-on filter", text)
        self.assertIn("do not ban an individual ingredient", text.casefold())

    def test_full_slop_catalog_is_intact(self):
        path = VENDOR / "slop-patterns/patterns.json"
        rows = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 575)
        self.assertEqual(len({row["id"] for row in rows}), 575)
        tracks = Counter(row["track"] for row in rows)
        self.assertEqual(tracks["surface"], 290)
        self.assertEqual(tracks["behavioral"], 285)
        self.assertTrue(all(row.get("theFix") and isinstance(row.get("sources"), list) for row in rows))
        self.assertEqual(sum(not row["sources"] for row in rows), 11)

    def test_taxonomy_categories_and_counts(self):
        taxonomy = json.loads((VENDOR / "slop-patterns/taxonomy.json").read_text(encoding="utf-8"))
        self.assertEqual(taxonomy["count"], 575)
        self.assertEqual(len(taxonomy["patterns"]), 575)
        categories = Counter(row["category"] for row in taxonomy["patterns"])
        self.assertIn("Colour", categories)
        self.assertIn("Layout", categories)
        self.assertIn("Agency", categories)
        self.assertIn("Transparency", categories)

    def test_ai_slop_radar_has_waves_and_future_detection(self):
        text = (REF / "ai-slop-evolution-watch.md").read_text(encoding="utf-8")
        normalized = text.casefold()
        for phrase in ("wave 1", "wave 2", "wave 3", "suspected", "90 days",
                       "purpose test", "convergence test", "slop patterns"):
            self.assertIn(phrase, normalized)

    def test_upstream_licenses_and_provenance_are_present(self):
        for path in [
            VENDOR / "slop-patterns/LICENSE",
            VENDOR / "slop-patterns/CITATION.cff",
            VENDOR / "slop-patterns/PROVENANCE.md",
            VENDOR / "anti-ai-slop-muris11/LICENSE",
            VENDOR / "anti-ai-slop-muris11/PROVENANCE.md",
        ]:
            self.assertTrue(path.is_file(), str(path))


if __name__ == "__main__":
    unittest.main()
