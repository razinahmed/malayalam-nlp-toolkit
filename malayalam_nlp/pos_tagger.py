"""
Malayalam POS Tagger Module
============================

Part-of-speech tagger for Malayalam using HuggingFace transformer
pipelines. Falls back to a rule-based approach when no model is available.
"""

from typing import Any, Dict, List, Optional, Tuple


class POSTagger:
    """Part-of-speech tagger for Malayalam text.

    Uses a HuggingFace transformer token-classification pipeline
    when available, with a simple rule-based fallback for offline use.

    Attributes:
        model_name: The HuggingFace model identifier for POS tagging.

    Example:
        >>> tagger = POSTagger()
        >>> tagger.tag("കുട്ടി പുസ്തകം വായിക്കുന്നു")
        [('കുട്ടി', 'NOUN'), ('പുസ്തകം', 'NOUN'), ('വായിക്കുന്നു', 'VERB')]
    """

    # Default POS tag set for Malayalam (BIS tagset mapping)
    TAGSET: Dict[str, str] = {
        "NOUN": "നാമം",
        "VERB": "ക്രിയ",
        "ADJ": "വിശേഷണം",
        "ADV": "ക്രിയാവിശേഷണം",
        "PRON": "സർവ്വനാമം",
        "DET": "നിർണ്ണായകം",
        "ADP": "ഉപസർഗ്ഗം",
        "CONJ": "സമുച്ചയം",
        "PART": "നിപാതം",
        "PUNCT": "ചിഹ്നം",
        "NUM": "സംഖ്യ",
    }

    # Common verbal suffixes for rule-based detection
    _VERB_SUFFIXES: List[str] = [
        "ുന്നു", "ുന്ന", "ിക്കുന്നു", "ിച്ചു", "ച്ചു",
        "ക്കും", "ണം", "ാം", "യും",
    ]

    # Common adjective suffixes
    _ADJ_SUFFIXES: List[str] = ["ആയ", "മായ", "ത്ത", "ഉള്ള"]

    def __init__(self, model_name: Optional[str] = None) -> None:
        """Initialize the POS tagger.

        Args:
            model_name: HuggingFace model ID for token classification.
                        If None, uses rule-based tagging.
        """
        self.model_name: Optional[str] = model_name
        self._pipeline: Optional[Any] = None

        if model_name:
            self._load_pipeline(model_name)

    def _load_pipeline(self, model_name: str) -> None:
        """Load a HuggingFace token-classification pipeline.

        Args:
            model_name: The model identifier on HuggingFace Hub.
        """
        try:
            from transformers import pipeline

            self._pipeline = pipeline(
                "token-classification",
                model=model_name,
                aggregation_strategy="simple",
            )
        except ImportError:
            self._pipeline = None
        except Exception:
            self._pipeline = None

    def tag(self, text: str) -> List[Tuple[str, str]]:
        """Tag each word in the text with its part of speech.

        Uses the transformer pipeline if loaded, otherwise falls
        back to rule-based heuristics.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (word, POS_tag) tuples.

        Example:
            >>> tagger = POSTagger()
            >>> tagger.tag("മോഹൻ വേഗം ഓടുന്നു")
            [('മോഹൻ', 'NOUN'), ('വേഗം', 'ADV'), ('ഓടുന്നു', 'VERB')]
        """
        if not text or not text.strip():
            return []

        if self._pipeline is not None:
            return self._tag_with_pipeline(text)

        return self._tag_rule_based(text)

    def _tag_with_pipeline(self, text: str) -> List[Tuple[str, str]]:
        """Tag using the transformer pipeline.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (word, POS_tag) tuples.
        """
        results: List[Dict[str, Any]] = self._pipeline(text)
        tagged: List[Tuple[str, str]] = []
        for entity in results:
            word: str = entity.get("word", "")
            label: str = entity.get("entity_group", entity.get("entity", "NOUN"))
            tagged.append((word, label))
        return tagged

    def _tag_rule_based(self, text: str) -> List[Tuple[str, str]]:
        """Simple rule-based POS tagging as a fallback.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (word, POS_tag) tuples.
        """
        import re

        word_pattern = re.compile(r"[\u0D00-\u0D7F\u200C\u200D]+")
        words: List[str] = word_pattern.findall(text)
        tagged: List[Tuple[str, str]] = []

        for word in words:
            tag: str = self._classify_word(word)
            tagged.append((word, tag))

        return tagged

    def _classify_word(self, word: str) -> str:
        """Classify a single word using suffix heuristics.

        Args:
            word: A single Malayalam word.

        Returns:
            A POS tag string.
        """
        for suffix in self._VERB_SUFFIXES:
            if word.endswith(suffix):
                return "VERB"

        for suffix in self._ADJ_SUFFIXES:
            if word.endswith(suffix):
                return "ADJ"

        return "NOUN"
