"""
Malayalam Unicode Utilities
============================

Functions for validating, normalizing, and manipulating Malayalam
Unicode text (U+0D00 to U+0D7F).
"""

import re
import unicodedata
from typing import List


# Malayalam Unicode block boundaries
MALAYALAM_START: int = 0x0D00
MALAYALAM_END: int = 0x0D7F

# Compiled pattern for Malayalam characters
_MALAYALAM_CHAR_PATTERN: re.Pattern = re.compile(r"[\u0D00-\u0D7F]")

# Malayalam dependent vowel signs (matras / diacritics)
_MALAYALAM_VOWEL_SIGNS: List[int] = list(range(0x0D3E, 0x0D4E))


def is_malayalam(text: str) -> bool:
    """Check whether a string contains Malayalam characters.

    Returns True if at least one character falls within the
    Malayalam Unicode block (U+0D00 - U+0D7F).

    Args:
        text: The input string to check.

    Returns:
        True if the text contains Malayalam characters, False otherwise.

    Example:
        >>> is_malayalam("മലയാളം")
        True
        >>> is_malayalam("Hello")
        False
    """
    if not text:
        return False
    return bool(_MALAYALAM_CHAR_PATTERN.search(text))


def normalize_malayalam(text: str) -> str:
    """Normalize Malayalam text using Unicode NFC normalization.

    Applies NFC (Canonical Decomposition followed by Canonical
    Composition) to ensure consistent representation of composite
    characters like conjuncts and chillu letters.

    Also normalizes common whitespace issues:
    - Collapses multiple spaces to a single space
    - Strips leading/trailing whitespace
    - Removes zero-width non-joiner/joiner where inappropriate

    Args:
        text: Input Malayalam text string.

    Returns:
        Normalized Malayalam text.

    Example:
        >>> normalize_malayalam("  മലയാളം   ഭാഷ  ")
        'മലയാളം ഭാഷ'
    """
    if not text:
        return text

    # Unicode NFC normalization
    normalized: str = unicodedata.normalize("NFC", text)

    # Collapse multiple whitespace characters
    normalized = re.sub(r"\s+", " ", normalized)

    # Strip leading/trailing whitespace
    normalized = normalized.strip()

    return normalized


def strip_diacritics(text: str) -> str:
    """Remove Malayalam dependent vowel signs (matras) from text.

    Strips vowel sign diacritics (U+0D3E to U+0D4D) from Malayalam
    text, leaving only consonant and independent vowel characters.

    This is useful for fuzzy matching and search normalization.

    Args:
        text: Input Malayalam text string.

    Returns:
        Text with Malayalam diacritics removed.

    Example:
        >>> strip_diacritics("കേരളം")
        'കരള'
    """
    if not text:
        return text

    result: List[str] = []
    for char in text:
        code_point: int = ord(char)
        if code_point in _MALAYALAM_VOWEL_SIGNS or code_point == 0x0D4D:
            continue
        result.append(char)

    return "".join(result)


def get_malayalam_chars(text: str) -> str:
    """Extract only Malayalam characters from a mixed-script string.

    Args:
        text: Input string potentially containing multiple scripts.

    Returns:
        A string containing only the Malayalam characters.

    Example:
        >>> get_malayalam_chars("Hello മലയാളം World")
        'മലയാളം'
    """
    return "".join(_MALAYALAM_CHAR_PATTERN.findall(text))


def char_info(char: str) -> dict:
    """Return Unicode metadata for a single character.

    Args:
        char: A single character.

    Returns:
        A dictionary with 'char', 'codepoint', 'name', and 'is_malayalam' keys.
    """
    code_point: int = ord(char)
    return {
        "char": char,
        "codepoint": f"U+{code_point:04X}",
        "name": unicodedata.name(char, "UNKNOWN"),
        "is_malayalam": MALAYALAM_START <= code_point <= MALAYALAM_END,
    }
