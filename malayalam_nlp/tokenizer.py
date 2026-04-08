"""
Malayalam Tokenizer Module
==========================

Provides word-level and sentence-level tokenization for Malayalam text
with full Unicode support for the Malayalam script range (U+0D00-U+0D7F).
"""

import re
from typing import List


class MalayalamTokenizer:
    """Tokenizer for Malayalam text with Unicode-aware splitting.

    Handles Malayalam-specific punctuation, conjuncts, and chillu letters
    to produce accurate word and sentence boundaries.

    Example:
        >>> tokenizer = MalayalamTokenizer()
        >>> tokenizer.word_tokenize("മലയാളം ഒരു മനോഹരമായ ഭാഷയാണ്")
        ['മലയാളം', 'ഒരു', 'മനോഹരമായ', 'ഭാഷയാണ്']
    """

    # Malayalam Unicode block range
    MALAYALAM_RANGE: str = r"\u0D00-\u0D7F"

    # Sentence-ending punctuation (both Malayalam and Latin)
    SENTENCE_DELIMITERS: re.Pattern = re.compile(r"(?<=[.!?।])\s+")

    # Word boundary pattern: split on whitespace and common punctuation
    WORD_PATTERN: re.Pattern = re.compile(
        r"[" + MALAYALAM_RANGE + r"a-zA-Z0-9\u200C\u200D]+"
    )

    def __init__(self) -> None:
        """Initialize the Malayalam tokenizer."""
        pass

    def word_tokenize(self, text: str) -> List[str]:
        """Tokenize Malayalam text into individual words.

        Splits text on whitespace and punctuation while preserving
        Malayalam conjunct characters (chandrakkala, zero-width joiners).

        Args:
            text: Input Malayalam text string.

        Returns:
            A list of word tokens.

        Example:
            >>> tokenizer = MalayalamTokenizer()
            >>> tokenizer.word_tokenize("കേരളത്തിലെ ജനങ്ങൾ മലയാളം സംസാരിക്കുന്നു")
            ['കേരളത്തിലെ', 'ജനങ്ങൾ', 'മലയാളം', 'സംസാരിക്കുന്നു']
        """
        if not text or not text.strip():
            return []

        tokens: List[str] = self.WORD_PATTERN.findall(text)
        return tokens

    def sentence_tokenize(self, text: str) -> List[str]:
        """Tokenize Malayalam text into sentences.

        Splits on sentence-ending punctuation marks including period (.),
        question mark (?), exclamation mark (!), and the Devanagari danda (।).

        Args:
            text: Input Malayalam text string.

        Returns:
            A list of sentence strings.

        Example:
            >>> tokenizer = MalayalamTokenizer()
            >>> text = "മലയാളം ഒരു ഭാഷയാണ്. ഇത് കേരളത്തിൽ സംസാരിക്കുന്നു."
            >>> tokenizer.sentence_tokenize(text)
            ['മലയാളം ഒരു ഭാഷയാണ്.', 'ഇത് കേരളത്തിൽ സംസാരിക്കുന്നു.']
        """
        if not text or not text.strip():
            return []

        sentences: List[str] = self.SENTENCE_DELIMITERS.split(text.strip())
        return [s.strip() for s in sentences if s.strip()]

    def tokenize(self, text: str) -> List[str]:
        """Alias for word_tokenize().

        Args:
            text: Input Malayalam text string.

        Returns:
            A list of word tokens.
        """
        return self.word_tokenize(text)
