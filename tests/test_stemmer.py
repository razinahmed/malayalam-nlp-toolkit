"""
Tests for MalayalamStemmer
===========================
"""

import unittest
from malayalam_nlp.stemmer import MalayalamStemmer


class TestMalayalamStemmer(unittest.TestCase):
    """Unit tests for the Malayalam stemmer."""

    def setUp(self) -> None:
        """Set up a stemmer instance for each test."""
        self.stemmer = MalayalamStemmer()

    def test_stem_plural_suffix_kal(self) -> None:
        """Test removal of plural suffix കൾ."""
        result = self.stemmer.stem("കുട്ടികൾ")
        self.assertEqual(result, "കുട്ടി")

    def test_stem_plural_suffix_ngal(self) -> None:
        """Test removal of plural suffix ങ്ങൾ."""
        result = self.stemmer.stem("പുസ്തകങ്ങൾ")
        self.assertEqual(result, "പുസ്തക")

    def test_stem_case_suffix_il(self) -> None:
        """Test removal of locative suffix ത്തിൽ."""
        result = self.stemmer.stem("വീട്ത്തിൽ")
        self.assertEqual(result, "വീട്")

    def test_stem_verbal_suffix(self) -> None:
        """Test removal of verbal suffix ക്കുന്നു."""
        result = self.stemmer.stem("സംസാരിക്കുന്നു")
        self.assertEqual(result, "സംസാരി")

    def test_stem_no_suffix(self) -> None:
        """Test that words without known suffixes are returned unchanged."""
        result = self.stemmer.stem("മലയാളം")
        self.assertEqual(result, "മലയാളം")

    def test_stem_empty_string(self) -> None:
        """Test stemming of an empty string."""
        self.assertEqual(self.stemmer.stem(""), "")

    def test_stem_tokens(self) -> None:
        """Test batch stemming of token list."""
        tokens = ["കുട്ടികൾ", "പുസ്തകങ്ങൾ"]
        stems = self.stemmer.stem_tokens(tokens)
        self.assertEqual(stems, ["കുട്ടി", "പുസ്തക"])

    def test_add_custom_rule(self) -> None:
        """Test adding a custom suffix rule."""
        self.stemmer.add_rule("ത്തം", "", 2)
        result = self.stemmer.stem("സൗന്ദര്യത്തം")
        self.assertEqual(result, "സൗന്ദര്യ")

    def test_stem_min_length_respected(self) -> None:
        """Test that minimum stem length is respected."""
        # A very short word where suffix removal would leave < min_len
        result = self.stemmer.stem("കൾ")
        # Should return unchanged since stem would be empty
        self.assertEqual(result, "കൾ")


if __name__ == "__main__":
    unittest.main()
