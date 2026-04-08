"""
Basic Usage Example
====================

Demonstrates core features of the Malayalam NLP Toolkit:
tokenization, stemming, POS tagging, and NER.
"""

from malayalam_nlp import (
    MalayalamTokenizer,
    MalayalamStemmer,
    POSTagger,
    NERTagger,
)
from malayalam_nlp.utils.unicode_utils import is_malayalam, normalize_malayalam


def main() -> None:
    """Run basic usage examples for all core modules."""

    # --- Tokenization ---
    print("=" * 60)
    print("Tokenization")
    print("=" * 60)

    tokenizer = MalayalamTokenizer()
    text: str = "മലയാളം ഒരു മനോഹരമായ ഭാഷയാണ്. കേരളത്തിലെ ജനങ്ങൾ മലയാളം സംസാരിക്കുന്നു."

    words = tokenizer.word_tokenize(text)
    print(f"Input:     {text}")
    print(f"Words:     {words}")

    sentences = tokenizer.sentence_tokenize(text)
    print(f"Sentences: {sentences}")
    print()

    # --- Stemming ---
    print("=" * 60)
    print("Stemming")
    print("=" * 60)

    stemmer = MalayalamStemmer()
    test_words = ["കുട്ടികൾ", "പുസ്തകങ്ങൾ", "വീടുകളിൽ", "സംസാരിക്കുന്നു"]

    for word in test_words:
        stem = stemmer.stem(word)
        print(f"  {word} -> {stem}")
    print()

    # --- POS Tagging ---
    print("=" * 60)
    print("POS Tagging")
    print("=" * 60)

    tagger = POSTagger()
    pos_text: str = "കുട്ടി പുസ്തകം വായിക്കുന്നു"
    tags = tagger.tag(pos_text)
    print(f"Input: {pos_text}")
    for word, tag in tags:
        print(f"  {word}: {tag}")
    print()

    # --- Named Entity Recognition ---
    print("=" * 60)
    print("Named Entity Recognition")
    print("=" * 60)

    ner = NERTagger()
    ner_text: str = "മോഹൻലാൽ തിരുവനന്തപുരത്ത് നിന്നാണ് വരുന്നത്"
    entities = ner.tag(ner_text)
    print(f"Input: {ner_text}")
    for entity, etype in entities:
        print(f"  {entity}: {etype}")
    print()

    # --- Unicode Utilities ---
    print("=" * 60)
    print("Unicode Utilities")
    print("=" * 60)

    print(f"is_malayalam('മലയാളം'): {is_malayalam('മലയാളം')}")
    print(f"is_malayalam('Hello'):   {is_malayalam('Hello')}")
    print(f"normalize('  മലയാളം   ഭാഷ  '): '{normalize_malayalam('  മലയാളം   ഭാഷ  ')}'")


if __name__ == "__main__":
    main()
