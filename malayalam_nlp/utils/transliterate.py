"""
Manglish to Malayalam Transliteration
======================================

Converts romanized Malayalam (Manglish) text to Malayalam Unicode script
using a rule-based mapping of common transliteration patterns.
"""

from typing import Dict, List, Tuple


# Vowel mappings (independent forms)
_VOWELS: Dict[str, str] = {
    "aa": "\u0D06",   # ആ
    "ee": "\u0D08",   # ഈ
    "oo": "\u0D0A",   # ഊ
    "ai": "\u0D10",   # ഐ
    "au": "\u0D14",   # ഔ
    "ou": "\u0D14",   # ഔ
    "a": "\u0D05",    # അ
    "i": "\u0D07",    # ഇ
    "u": "\u0D09",    # ഉ
    "e": "\u0D0E",    # എ
    "o": "\u0D13",    # ഓ
}

# Consonant mappings
_CONSONANTS: Dict[str, str] = {
    "nch": "\u0D1E\u0D4D\u0D1A",    # ഞ്ച
    "nj": "\u0D1E\u0D4D\u0D1C",     # ഞ്ജ
    "ng": "\u0D19\u0D4D\u0D17",     # ങ്ഗ
    "nk": "\u0D19\u0D4D\u0D15",     # ങ്ക
    "nth": "\u0D28\u0D4D\u0D25",    # ന്ഥ
    "nd": "\u0D28\u0D4D\u0D21",     # ന്ഡ
    "mp": "\u0D2E\u0D4D\u0D2A",     # മ്പ
    "kk": "\u0D15\u0D4D\u0D15",     # ക്ക
    "tt": "\u0D1F\u0D4D\u0D1F",     # ട്ട
    "pp": "\u0D2A\u0D4D\u0D2A",     # പ്പ
    "mm": "\u0D2E\u0D4D\u0D2E",     # മ്മ
    "nn": "\u0D28\u0D4D\u0D28",     # ന്ന
    "ll": "\u0D32\u0D4D\u0D32",     # ല്ല
    "th": "\u0D25",    # ഥ
    "ch": "\u0D1A",    # ച
    "sh": "\u0D36",    # ശ
    "zh": "\u0D34",    # ഴ
    "ph": "\u0D2B",    # ഫ
    "bh": "\u0D2D",    # ഭ
    "dh": "\u0D27",    # ധ
    "gh": "\u0D18",    # ഘ
    "kh": "\u0D16",    # ഖ
    "k": "\u0D15",     # ക
    "g": "\u0D17",     # ഗ
    "c": "\u0D15",     # ക
    "j": "\u0D1C",     # ജ
    "t": "\u0D1F",     # ട
    "d": "\u0D21",     # ഡ
    "n": "\u0D28",     # ന
    "p": "\u0D2A",     # പ
    "b": "\u0D2C",     # ബ
    "m": "\u0D2E",     # മ
    "y": "\u0D2F",     # യ
    "r": "\u0D30",     # ര
    "l": "\u0D32",     # ല
    "v": "\u0D35",     # വ
    "w": "\u0D35",     # വ
    "s": "\u0D38",     # സ
    "h": "\u0D39",     # ഹ
    "f": "\u0D2B",     # ഫ
}

# Dependent vowel signs (matras) used after consonants
_VOWEL_SIGNS: Dict[str, str] = {
    "aa": "\u0D3E",    # ാ
    "ee": "\u0D40",    # ീ
    "oo": "\u0D42",    # ൂ
    "ai": "\u0D48",    # ൈ
    "au": "\u0D4C",    # ൌ
    "ou": "\u0D4C",    # ൌ
    "a": "",           # inherent vowel (no matra)
    "i": "\u0D3F",     # ി
    "u": "\u0D41",     # ു
    "e": "\u0D46",     # െ
    "o": "\u0D4B",     # ോ
}

# Common whole-word mappings for accuracy
_WORD_MAP: Dict[str, str] = {
    "malayalam": "മലയാളം",
    "kerala": "കേരള",
    "india": "ഇന്ത്യ",
    "namaskaram": "നമസ്കാരം",
    "nanni": "നന്ദി",
    "sugham": "സുഖം",
    "ente": "എന്റെ",
    "ninte": "നിന്റെ",
    "avante": "അവന്റെ",
    "avalude": "അവളുടെ",
    "veedu": "വീട്",
    "pani": "പണി",
    "vellam": "വെള്ളം",
    "mazha": "മഴ",
    "kaalam": "കാലം",
    "divasam": "ദിവസം",
    "naadu": "നാട്",
    "bhasha": "ഭാഷ",
    "padam": "പദം",
    "pustakam": "പുസ്തകം",
}


def manglish_to_malayalam(text: str) -> str:
    """Convert romanized Malayalam (Manglish) text to Malayalam script.

    Handles word-level dictionary lookups first, then falls back to
    character-level transliteration using consonant and vowel mappings.

    Args:
        text: Input Manglish (romanized Malayalam) text.

    Returns:
        Transliterated Malayalam Unicode text.

    Example:
        >>> manglish_to_malayalam("malayalam")
        'മലയാളം'
        >>> manglish_to_malayalam("kerala")
        'കേരള'
        >>> manglish_to_malayalam("namaskaram")
        'നമസ്കാരം'
    """
    if not text:
        return text

    words: List[str] = text.split()
    result_words: List[str] = []

    for word in words:
        lower_word: str = word.lower().strip()

        # Check whole-word dictionary first
        if lower_word in _WORD_MAP:
            result_words.append(_WORD_MAP[lower_word])
        else:
            result_words.append(_transliterate_word(lower_word))

    return " ".join(result_words)


def _transliterate_word(word: str) -> str:
    """Transliterate a single romanized word to Malayalam.

    Args:
        word: A single Manglish word (lowercase).

    Returns:
        Malayalam script representation.
    """
    result: List[str] = []
    i: int = 0
    after_consonant: bool = False

    while i < len(word):
        matched: bool = False

        # Try multi-character consonant mappings (longest first)
        for length in (3, 2, 1):
            chunk: str = word[i:i + length]

            if chunk in _CONSONANTS:
                if after_consonant:
                    result.append("\u0D4D")  # virama before next consonant
                result.append(_CONSONANTS[chunk])
                i += length
                after_consonant = True
                matched = True
                break

        if matched:
            # Check for following vowel sign
            if i < len(word):
                for vlen in (2, 1):
                    vchunk: str = word[i:i + vlen]
                    if vchunk in _VOWEL_SIGNS:
                        result.append(_VOWEL_SIGNS[vchunk])
                        i += vlen
                        after_consonant = False
                        break
            continue

        # Try vowel mappings (independent form)
        for length in (2, 1):
            chunk = word[i:i + length]
            if chunk in _VOWELS:
                if after_consonant:
                    # Use dependent vowel sign instead
                    if chunk in _VOWEL_SIGNS:
                        result.append(_VOWEL_SIGNS[chunk])
                    else:
                        result.append(_VOWELS[chunk])
                    after_consonant = False
                else:
                    result.append(_VOWELS[chunk])
                i += length
                matched = True
                break

        if not matched:
            # Pass through unrecognized characters
            result.append(word[i])
            after_consonant = False
            i += 1

    return "".join(result)
