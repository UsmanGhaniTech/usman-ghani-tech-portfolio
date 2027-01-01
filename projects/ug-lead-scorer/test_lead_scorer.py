import unittest

from lead_scorer import priority, score_row


class LeadScorerTests(unittest.TestCase):
    def test_high_priority(self):
        self.assertEqual(priority(9), "High")

    def test_medium_priority(self):
        self.assertEqual(priority(5), "Medium")

    def test_low_priority(self):
        self.assertEqual(priority(4), "Low")

    def test_all_positive_signals_score_maximum(self):
        row = {
            "business_fit": "yes",
            "website": "https://example.com",
            "public_contact": "yes",
            "recent_activity": "yes",
            "ads_or_growth_signal": "yes",
            "service_need": "yes",
        }
        self.assertEqual(score_row(row), 12)

    def test_blank_values_score_zero(self):
        row = {field: "" for field in (
            "business_fit", "website", "public_contact",
            "recent_activity", "ads_or_growth_signal", "service_need"
        )}
        self.assertEqual(score_row(row), 0)


if __name__ == "__main__":
    unittest.main()
