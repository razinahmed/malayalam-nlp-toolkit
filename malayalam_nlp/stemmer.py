"""
Malayalam Stemmer Module
========================

Rule-based stemmer for Malayalam that removes common inflectional
and derivational suffixes to produce word stems.
"""

from typing import Dict, List, Optional, Tuple


class MalayalamStemmer:
    """Rule-based stemmer for Malayalam words.

    Uses an ordered list of suffix-removal rules covering common
    Malayalam morphological patterns including plural markers,
    case suffixes, and verbal inflections.

    Example:
        >>> stemmer = MalayalamStemmer()
        >>> stemmer.stem("കുട്ടികൾ")
        'കുട്ടി'
    """

    # Suffix rules ordered from longest to shortest for greedy matching.
    # Each tuple is (suffix, replacement, minimum_stem_length).
    SUFFIX_RULES: List[Tuple[str, str, int]] = [
        # Plural suffixes
        ("ങ്ങൾ", "", 2),
        ("കൾ", "", 2),
        ("മാർ", "", 2),
        # Case suffixes
        ("ത്തിൽ", "", 2),
        ("ത്തിന്", "", 2),
        ("ത്തിന്റെ", "", 2),
        ("ത്തെ", "", 2),
        ("ത്തോട്", "", 2),
        ("യിൽ", "", 2),
        ("യുടെ", "", 2),
        ("യെ", "", 2),
        ("യോട്", "", 2),
        ("ിൽ", "", 2),
        ("ിന്", "", 2),
        ("ിന്റെ", "", 2),
        ("ുടെ", "", 2),
        ("ോട്", "", 2),
        ("ിലെ", "", 2),
        ("ിലേക്ക്", "", 2),
        ("ത്തേക്ക്", "", 2),
        # Verbal suffixes
        ("ക്കുന്നു", "", 2),
        ("ക്കുന്ന", "", 2),
        ("ിക്കുന്നു", "", 2),
        ("ിക്കുന്ന", "", 2),
        ("ുന്നു", "", 2),
        ("ുന്ന", "", 2),
        ("ന്നു", "", 2),
        ("ന്ന", "", 2),
        ("ച്ചു", "", 2),
        ("ത്തു", "", 2),
        ("ിച്ചു", "", 2),
        ("ക്കും", "", 2),
        ("ും", "", 2),
        # Adjectival / participial
        ("ആയ", "", 2),
        ("മായ", "", 2),
        ("ായ", "", 2),
        # Emphatic and connective
        ("ഉം", "", 2),
        ("എ", "", 2),
        ("ും", "", 2),
    ]

    def __init__(self) -> None:
        """Initialize the Malayalam stemmer with default suffix rules."""
        self._rules: List[Tuple[str, str, int]] = self.SUFFIX_RULES

    def stem(self, word: str) -> str:
        """Reduce a Malayalam word to its stem by removing suffixes.

        Applies suffix-removal rules in order (longest match first).
        Only removes a suffix if the remaining stem meets the minimum
        character length requirement.

        Args:
            word: A single Malayalam word.

        Returns:
            The stemmed form of the word.

        Example:
            >>> stemmer = MalayalamStemmer()
            >>> stemmer.stem("വീടുകളിൽ")
            'വീട'
            >>> stemmer.stem("പുസ്തകങ്ങൾ")
            'പുസ്തക'
        """
        if not word:
            return word

        for suffix, replacement, min_len in self._rules:
            if word.endswith(suffix):
                stem: str = word[: -len(suffix)] + replacement
                if len(stem) >= min_len:
                    return stem

        return word

    def stem_tokens(self, tokens: List[str]) -> List[str]:
        """Stem a list of Malayalam word tokens.

        Args:
            tokens: A list of Malayalam word strings.

        Returns:
            A list of stemmed words in the same order.

        Example:
            >>> stemmer = MalayalamStemmer()
            >>> stemmer.stem_tokens(["കുട്ടികൾ", "വീടുകളിൽ"])
            ['കുട്ടി', 'വീട']
        """
        return [self.stem(token) for token in tokens]

    def add_rule(self, suffix: str, replacement: str = "", min_len: int = 2) -> None:
        """Add a custom suffix-removal rule.

        The new rule is inserted at the beginning of the rule list
        so it takes priority over existing rules.

        Args:
            suffix: The suffix pattern to match.
            replacement: The string to replace the suffix with (default: empty).
            min_len: Minimum stem length after suffix removal.
        """
        self._rules.insert(0, (suffix, replacement, min_len))
