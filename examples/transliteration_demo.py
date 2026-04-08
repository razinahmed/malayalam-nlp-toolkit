"""
Transliteration Demo
=====================

Demonstrates converting Manglish (romanized Malayalam) text
to Malayalam Unicode script.
"""

from malayalam_nlp.utils.transliterate import manglish_to_malayalam


def main() -> None:
    """Run transliteration examples."""
    print("=" * 60)
    print("Manglish to Malayalam Transliteration Demo")
    print("=" * 60)
    print()

    # Word-level examples (dictionary-based)
    word_examples = [
        "malayalam",
        "kerala",
        "namaskaram",
        "nanni",
        "veedu",
        "mazha",
        "pustakam",
        "bhasha",
        "india",
    ]

    print("Word-level Transliteration:")
    print("-" * 40)
    for word in word_examples:
        result = manglish_to_malayalam(word)
        print(f"  {word:20s} -> {result}")

    print()

    # Phrase-level examples
    phrase_examples = [
        "namaskaram ente peru Razin",
        "kerala india",
        "nanni sugham",
    ]

    print("Phrase-level Transliteration:")
    print("-" * 40)
    for phrase in phrase_examples:
        result = manglish_to_malayalam(phrase)
        print(f"  {phrase}")
        print(f"  -> {result}")
        print()


if __name__ == "__main__":
    main()
