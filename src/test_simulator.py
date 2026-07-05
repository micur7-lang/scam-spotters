"""
Automated Test Suite for Scam Spotters
Authors: AyoOluwa Boluwaji, Michael Curbeam, Mark Davis, & Nowah Quanteh
Description: Unit tests verifying behavioral validation, keyword scanning 
             heuristics, and interactive scenario state handling.
"""

import unittest
# Import specific modules using a relative package import
from .simulator import execute_scam_radar, SCENARIOS

class TestScamSpotters(unittest.TestCase):

    def test_scam_radar_critical_flags(self):
        """Verify the keyword scanning heuristics accurately calculate risk scores."""
        # This simulated call text contains 3 high-impact red flags: "virus", "pay", "gift card"
        scam_text = "Your computer has a virus! You must pay immediately with a gift card."
        score = execute_scam_radar(scam_text)
        self.assertEqual(score, 3)

    def test_scam_radar_safe_text(self):
        """Verify that benign text returns a safe zero risk score."""
        safe_text = "Hey, let's meet up tomorrow for lunch at the usual spot."
        score = execute_scam_radar(safe_text)
        self.assertEqual(score, 0)

    def test_knowledge_matrix_integrity(self):
        """Verify that the in-memory scenario dataset holds required structure keys."""
        # Ensures your dataset array isn't empty and contains valid configuration keys
        self.assertTrue(len(SCENARIOS) > 0)
        first_scenario = SCENARIOS[0]
        self.assertIn("type", first_scenario)
        self.assertIn("correct", first_scenario)
        self.assertIn("reason", first_scenario)

if __name__ == "__main__":
    unittest.main()