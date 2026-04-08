"""
Malayalam NLP Utilities
=======================

Helper modules for Unicode handling and transliteration.
"""

from malayalam_nlp.utils.unicode_utils import (
    is_malayalam,
    normalize_malayalam,
    strip_diacritics,
)
from malayalam_nlp.utils.transliterate import manglish_to_malayalam

__all__ = [
    "is_malayalam",
    "normalize_malayalam",
    "strip_diacritics",
    "manglish_to_malayalam",
]
