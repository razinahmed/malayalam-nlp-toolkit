"""
Sentiment Analysis Demo
========================

Demonstrates Malayalam sentiment analysis with various example texts
covering positive, negative, and neutral sentiments.
"""

from malayalam_nlp import SentimentAnalyzer


def main() -> None:
    """Run sentiment analysis on sample Malayalam texts."""
    analyzer = SentimentAnalyzer()

    sample_texts = [
        ("ഈ സിനിമ വളരെ നല്ലതാണ്, എനിക്ക് ഇഷ്ടമായി", "Movie review (positive)"),
        ("ഈ ഭക്ഷണം മോശമായിരുന്നു, എനിക്ക് വിഷമം തോന്നി", "Food review (negative)"),
        ("ഇന്ന് തിങ്കളാഴ്ചയാണ്, ഓഫീസിൽ പോകണം", "Daily observation (neutral)"),
        ("കേരളത്തിന്റെ പ്രകൃതി സൗന്ദര്യം അതിമനോഹരം ആണ്", "Nature comment (positive)"),
        ("ദുരന്തം! വളരെ ദുഃഖകരം ആയ സംഭവമാണ്", "News reaction (negative)"),
        ("മനോഹരമായ സുന്ദരമായ ദിവസം, സന്തോഷം തോന്നുന്നു", "Personal feeling (positive)"),
    ]

    print("=" * 70)
    print("Malayalam Sentiment Analysis Demo")
    print("=" * 70)
    print()

    for text, description in sample_texts:
        result = analyzer.analyze(text)
        label: str = result["label"]
        score: float = result["score"]

        # Visual indicator
        if label == "positive":
            indicator = "[+]"
        elif label == "negative":
            indicator = "[-]"
        else:
            indicator = "[~]"

        print(f"{indicator} {description}")
        print(f"    Text:      {text}")
        print(f"    Sentiment: {label} (confidence: {score:.2f})")
        print()

    # --- Batch Analysis ---
    print("-" * 70)
    print("Batch Analysis")
    print("-" * 70)

    batch_texts = [t for t, _ in sample_texts]
    results = analyzer.analyze_batch(batch_texts)

    positive_count = sum(1 for r in results if r["label"] == "positive")
    negative_count = sum(1 for r in results if r["label"] == "negative")
    neutral_count = sum(1 for r in results if r["label"] == "neutral")

    print(f"  Total:    {len(results)}")
    print(f"  Positive: {positive_count}")
    print(f"  Negative: {negative_count}")
    print(f"  Neutral:  {neutral_count}")


if __name__ == "__main__":
    main()
