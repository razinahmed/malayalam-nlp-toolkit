"""
Tests for MalayalamTokenizer
=============================
"""

import unittest
from malayalam_nlp.tokenizer import MalayalamTokenizer


class TestMalayalamTokenizer(unittest.TestCase):
    """Unit tests for the Malayalam tokenizer."""

    def setUp(self) -> None:
        """Set up a tokenizer instance for each test."""
        self.tokenizer = MalayalamTokenizer()

    def test_word_tokenize_basic(self) -> None:
        """Test basic word tokenization of Malayalam text."""
        text = "മലയാളം ഒരു മനോഹരമായ ഭാഷയാണ്"
        tokens = self.tokenizer.word_tokenize(text)
        self.assertEqual(tokens, ["മലയാളം", "ഒരു", "മനോഹരമായ", "ഭാഷയാണ്"])

    def test_word_tokenize_with_punctuation(self) -> None:
        """Test that punctuation is stripped from tokens."""
        text = "കേരളം, ഇന്ത്യയിലെ ഒരു സംസ്ഥാനമാണ്."
        tokens = self.tokenizer.word_tokenize(text)
        self.assertIn("കേരളം", tokens)
        self.assertIn("സംസ്ഥാനമാണ്", tokens)

    def test_word_tokenize_empty(self) -> None:
        """Test tokenization of empty and whitespace-only strings."""
        self.assertEqual(self.tokenizer.word_tokenize(""), [])
        self.assertEqual(self.tokenizer.word_tokenize("   "), [])

    def test_sentence_tokenize_basic(self) -> None:
        """Test basic sentence tokenization."""
        text = "മലയാളം ഒരു ഭാഷയാണ്. ഇത് കേരളത്തിൽ സംസാരിക്കുന്നു."
        sentences = self.tokenizer.sentence_tokenize(text)
        self.assertEqual(len(sentences), 2)
        self.assertTrue(sentences[0].startswith("മലയാളം"))
        self.assertTrue(sentences[1].startswith("ഇത്"))

    def test_sentence_tokenize_single_sentence(self) -> None:
        """Test sentence tokenization with a single sentence."""
        text = "കേരളം ദൈവത്തിന്റെ സ്വന്തം നാടാണ്."
        sentences = self.tokenizer.sentence_tokenize(text)
        self.assertEqual(len(sentences), 1)

    def test_sentence_tokenize_empty(self) -> None:
        """Test sentence tokenization of empty input."""
        self.assertEqual(self.tokenizer.sentence_tokenize(""), [])

    def test_tokenize_alias(self) -> None:
        """Test that tokenize() is an alias for word_tokenize()."""
        text = "മലയാളം ഒരു ഭാഷയാണ്"
        self.assertEqual(
            self.tokenizer.tokenize(text),
            self.tokenizer.word_tokenize(text),
        )

    def test_word_tokenize_mixed_script(self) -> None:
        """Test tokenization of text with mixed Malayalam and Latin scripts."""
        text = "Python ഉപയോഗിച്ച് NLP ചെയ്യാം"
        tokens = self.tokenizer.word_tokenize(text)
        self.assertIn("Python", tokens)
        self.assertIn("ഉപയോഗിച്ച്", tokens)
        self.assertIn("NLP", tokens)

    def test_word_tokenize_conjuncts(self) -> None:
        """Test that conjunct characters are preserved within tokens."""
        text = "സംസ്ഥാനം തിരുവനന്തപുരം"
        tokens = self.tokenizer.word_tokenize(text)
        self.assertEqual(tokens, ["സംസ്ഥാനം", "തിരുവനന്തപുരം"])


if __name__ == "__main__":
    unittest.main()
