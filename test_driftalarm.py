import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import driftalarm

class DriftAlarmTests(unittest.TestCase):
    def test_lists_changed_ids(self):
        changed = driftalarm.alarm({"a": "yes", "b": "no"}, {"a": "yes", "b": "maybe"})
        self.assertEqual(changed, ["b"])

    def test_added_and_removed_ids(self):
        changed = driftalarm.alarm({"a": "yes"}, {"b": "no"})
        self.assertEqual(changed, ["a", "b"])

    def test_identical_sets_are_quiet(self):
        self.assertEqual(driftalarm.alarm({"a": "yes"}, {"a": "yes"}), [])

    def test_empty_inputs_rejected(self):
        with self.assertRaises(ValueError):
            driftalarm.alarm({}, {})

if __name__ == "__main__":
    unittest.main()
