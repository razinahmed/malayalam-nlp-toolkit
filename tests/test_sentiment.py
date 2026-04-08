"""
Tests for SentimentAnalyzer
=============================
"""

import unittest
from malayalam_nlp.sentiment import SentimentAnalyzer


class TestSentimentAnalyzer(unittest.TestCase):
    """Unit tests for the Malayalam sentiment analyzer."""

    def setUp(self) -> None:
        """Set up a sentiment analyzer instance for each test."""
        self.analyzer = SentimentAnalyzer()

    def test_positive_sentiment(self) -> None:
        """Test detection of positive sentiment."""
        result = self.analyzer.analyze("ഈ സിനിമ വളരെ നല്ലതാണ്")
        self.assertEqual(result["label"], "positive")
        self.assertGreater(result["score"], 0.5)

    def test_negative_sentiment(self) -> None:
        """Test detection of negative sentiment."""
        result = self.analyzer.analyze("ഈ പുസ്തകം വളരെ മോശമാണ്")
        self.assertEqual(result["label"], "negative")
        self.assertGreater(result["score"], 0.5)

    def test_neutral_sentiment(self) -> None:
        """Test detection of neutral sentiment."""
        result = self.analyzer.analyze("ഇന്ന് തിങ്കളാഴ്ചയാണ്")
        self.assertEqual(result["label"], "neutral")

    def test_empty_text(self) -> None:
        """Test that empty text returns neutral."""
        result = self.analyzer.analyze("")
        self.assertEqual(result["label"], "neutral")
        self.assertEqual(result["score"], 0.5)

    def test_multiple_positive_keywords(self) -> None:
        """Test text with multiple positive keywords."""
        result = self.analyzer.analyze("ഈ സ്ഥലം മനോഹരമായ സുന്ദരമായ ഇടമാണ്")
        self.assertEqual(result["label"], "positive")

    def test_multiple_negative_keywords(self) -> None:
        """Test text with multiple negative keywords."""
        result = self.analyzer.analyze("ദുഃഖകരം ആയ ദുരന്തം സംഭവിച്ചു")
        self.assertEqual(result["label"], "negative")

    def test_analyze_batch(self) -> None:
        """Test batch sentiment analysis."""
        texts = [
            "ഈ സിനിമ വളരെ നല്ലതാണ്",
            "ഈ പുസ്തകം മോശമാണ്",
            "ഇന്ന് തിങ്കളാഴ്ചയാണ്",
        ]
        results = self.analyzer.analyze_batch(texts)
        self.assertEqual(len(results), 3)
        self.assertEqual(results[0]["label"], "positive")
        self.assertEqual(results[1]["label"], "negative")
        self.assertEqual(results[2]["label"], "neutral")

    def test_result_has_required_keys(self) -> None:
        """Test that result dictionary has 'label' and 'score' keys."""
        result = self.analyzer.analyze("ഏതെങ്കിലും വാചകം")
        self.assertIn("label", result)
        self.assertIn("score", result)

    def test_score_range(self) -> None:
        """Test that score is between 0 and 1."""
        result = self.analyzer.analyze("ഈ സിനിമ വളരെ നല്ലതാണ്")
        self.assertGreaterEqual(result["score"], 0.0)
        self.assertLessEqual(result["score"], 1.0)


if __name__ == "__main__":
    unittest.main()
