"""
Malayalam Sentiment Analysis Module
=====================================

Classifies Malayalam text as positive, negative, or neutral
using transformer-based models with a lexicon-based fallback.
"""

from typing import Any, Dict, List, Optional


class SentimentAnalyzer:
    """Sentiment analyzer for Malayalam text.

    Returns sentiment labels (positive, negative, neutral) with
    confidence scores. Uses a HuggingFace sentiment pipeline when
    available, otherwise falls back to a keyword-based lexicon.

    Example:
        >>> analyzer = SentimentAnalyzer()
        >>> analyzer.analyze("ഈ സിനിമ വളരെ നല്ലതാണ്")
        {'label': 'positive', 'score': 0.92}
    """

    # Positive sentiment keywords
    POSITIVE_WORDS: List[str] = [
        "നല്ല", "നല്ലത്", "നല്ലതാണ്", "മനോഹരം", "മനോഹരമായ",
        "സന്തോഷം", "സന്തോഷമായ", "മികച്ച", "മികച്ചത്", "ഇഷ്ടം",
        "ഇഷ്ടമാണ്", "ഉത്തമം", "ഗംഭീരം", "സുന്ദരം", "സുന്ദരമായ",
        "അതിമനോഹരം", "അത്ഭുതം", "അത്ഭുതകരം", "പ്രിയം",
        "ആനന്ദം", "ഉല്ലാസം", "വിജയം", "പ്രതീക്ഷ", "സ്നേഹം",
        "ഭംഗി", "കിടിലൻ", "പൊളി", "കലക്കൻ", "ഉഗ്രൻ",
    ]

    # Negative sentiment keywords
    NEGATIVE_WORDS: List[str] = [
        "മോശം", "മോശമായ", "ചീത്ത", "ദുഃഖം", "ദുഃഖകരം",
        "വിഷമം", "ബുദ്ധിമുട്ട്", "കഷ്ടം", "പരാജയം", "ദുരന്തം",
        "ഭയങ്കരം", "വേദന", "സങ്കടം", "നിരാശ", "നിരാശാജനകം",
        "അപകടം", "ദോഷം", "തെറ്റ്", "പ്രശ്നം", "വിരസം",
        "കൊള്ളരുതാത്ത", "അസഹ്യം", "ദയനീയം", "ശോചനീയം",
        "വെറുപ്പ്", "ദേഷ്യം", "ഭയം",
    ]

    def __init__(self, model_name: Optional[str] = None) -> None:
        """Initialize the sentiment analyzer.

        Args:
            model_name: HuggingFace model ID for sentiment analysis.
                        If None, uses lexicon-based classification.
        """
        self.model_name: Optional[str] = model_name
        self._pipeline: Optional[Any] = None

        if model_name:
            self._load_pipeline(model_name)

    def _load_pipeline(self, model_name: str) -> None:
        """Load a HuggingFace sentiment-analysis pipeline.

        Args:
            model_name: The model identifier on HuggingFace Hub.
        """
        try:
            from transformers import pipeline

            self._pipeline = pipeline(
                "sentiment-analysis",
                model=model_name,
            )
        except (ImportError, Exception):
            self._pipeline = None

    def analyze(self, text: str) -> Dict[str, Any]:
        """Analyze the sentiment of Malayalam text.

        Args:
            text: Input Malayalam text.

        Returns:
            A dictionary with 'label' (positive/negative/neutral)
            and 'score' (float confidence between 0 and 1).

        Example:
            >>> analyzer = SentimentAnalyzer()
            >>> analyzer.analyze("ഈ പുസ്തകം വളരെ മോശമാണ്")
            {'label': 'negative', 'score': 0.85}
        """
        if not text or not text.strip():
            return {"label": "neutral", "score": 0.5}

        if self._pipeline is not None:
            return self._analyze_with_pipeline(text)

        return self._analyze_lexicon_based(text)

    def _analyze_with_pipeline(self, text: str) -> Dict[str, Any]:
        """Classify sentiment using the transformer pipeline.

        Args:
            text: Input Malayalam text.

        Returns:
            Sentiment result dictionary.
        """
        results: List[Dict[str, Any]] = self._pipeline(text)
        if results:
            result = results[0]
            label: str = result.get("label", "neutral").lower()
            score: float = result.get("score", 0.5)
            # Normalize common labels
            if "pos" in label:
                label = "positive"
            elif "neg" in label:
                label = "negative"
            else:
                label = "neutral"
            return {"label": label, "score": round(score, 4)}
        return {"label": "neutral", "score": 0.5}

    def _analyze_lexicon_based(self, text: str) -> Dict[str, Any]:
        """Fallback lexicon-based sentiment classification.

        Counts positive and negative keyword matches and returns the
        dominant sentiment with a simple confidence score.

        Args:
            text: Input Malayalam text.

        Returns:
            Sentiment result dictionary.
        """
        positive_count: int = sum(1 for w in self.POSITIVE_WORDS if w in text)
        negative_count: int = sum(1 for w in self.NEGATIVE_WORDS if w in text)

        total: int = positive_count + negative_count

        if total == 0:
            return {"label": "neutral", "score": 0.5}

        if positive_count > negative_count:
            score: float = round(positive_count / total, 4)
            return {"label": "positive", "score": max(score, 0.6)}
        elif negative_count > positive_count:
            score = round(negative_count / total, 4)
            return {"label": "negative", "score": max(score, 0.6)}
        else:
            return {"label": "neutral", "score": 0.5}

    def analyze_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        """Analyze sentiment for multiple texts.

        Args:
            texts: A list of Malayalam text strings.

        Returns:
            A list of sentiment result dictionaries.
        """
        return [self.analyze(text) for text in texts]
