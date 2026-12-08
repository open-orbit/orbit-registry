import unittest

from tools.check import collect


class RegistryTests(unittest.TestCase):
    def test_catalog_uses_stable_order_and_contains_pilot_evidence(self):
        snapshot = collect()
        ids = [entry["id"] for entry in snapshot["STANDARDS"]["entries"]]
        self.assertEqual(ids, sorted(set(ids)))
        self.assertIn("ORBIT-STD-IFC-4-3", ids)
        self.assertTrue(snapshot["gapEvidence"]["entries"])
