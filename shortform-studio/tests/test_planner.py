import unittest
from shortform_studio.planner import create_brief, format_markdown, format_json


class PlannerTests(unittest.TestCase):
    def test_creates_brief(self):
        brief = create_brief("Why short videos work", audience="new creators")
        self.assertEqual(brief.duration_seconds, 45)
        self.assertIn("short videos", brief.hook)
        self.assertTrue(brief.beats)

    def test_rejects_empty_topic(self):
        with self.assertRaises(ValueError):
            create_brief("   ")

    def test_rejects_duration_out_of_range(self):
        with self.assertRaises(ValueError):
            create_brief("A topic", duration_seconds=10)

    def test_exports(self):
        brief = create_brief("Creator workflow")
        self.assertIn("# Video brief", format_markdown(brief))
        self.assertIn('"topic": "Creator workflow"', format_json(brief))


if __name__ == "__main__":
    unittest.main()
