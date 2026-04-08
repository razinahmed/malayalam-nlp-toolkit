"""
Malayalam Named Entity Recognition Module
==========================================

Identifies named entities (PERSON, LOCATION, ORGANIZATION) in Malayalam
text using transformer models with a dictionary-based fallback.
"""

from typing import Any, Dict, List, Optional, Tuple


class NERTagger:
    """Named entity recognizer for Malayalam text.

    Detects entities of type PERSON, LOCATION, and ORGANIZATION
    using a HuggingFace NER pipeline or a built-in dictionary fallback.

    Example:
        >>> ner = NERTagger()
        >>> ner.tag("മോഹൻലാൽ തിരുവനന്തപുരത്ത് നിന്നാണ് വരുന്നത്")
        [('മോഹൻലാൽ', 'PERSON'), ('തിരുവനന്തപുരത്ത്', 'LOCATION')]
    """

    # Known entities for fallback dictionary-based tagging
    KNOWN_PERSONS: List[str] = [
        "മോഹൻലാൽ", "മമ്മൂട്ടി", "പൃഥ്വിരാജ്", "ദിലീപ്",
        "ഫഹദ് ഫാസിൽ", "തൊവിനോ", "നിവിൻ പോളി", "മഞ്ജു വാര്യർ",
        "നരേന്ദ്ര മോദി", "രാഹുൽ ഗാന്ധി", "പിണറായി വിജയൻ",
        "ഉമ്മൻ ചാണ്ടി", "ശശി തരൂർ", "ഇ.കെ. നായനാർ",
        "വള്ളത്തോൾ", "കുമാരനാശാൻ", "ബഷീർ",
    ]

    KNOWN_LOCATIONS: List[str] = [
        "കേരളം", "തിരുവനന്തപുരം", "കൊച്ചി", "കോഴിക്കോട്",
        "തൃശ്ശൂർ", "കോട്ടയം", "ആലപ്പുഴ", "കണ്ണൂർ",
        "മലപ്പുറം", "പാലക്കാട്", "കൊല്ലം", "ഇടുക്കി",
        "വയനാട്", "മുന്നാർ", "കുമരകം", "ഇന്ത്യ",
        "തിരുവനന്തപുരത്ത്", "കൊച്ചിയിൽ", "കോഴിക്കോട്ട്",
    ]

    KNOWN_ORGANIZATIONS: List[str] = [
        "ഇൻഫോസിസ്", "ടി.സി.എസ്", "കെ.എസ്.ആർ.ടി.സി",
        "കെ.എസ്.ഇ.ബി", "കേരള സർവകലാശാല",
        "കൊച്ചിൻ യൂണിവേഴ്സിറ്റി", "ലോക ബാങ്ക്",
        "ഐക്യരാഷ്ട്ര സഭ", "കോൺഗ്രസ്", "ബി.ജെ.പി",
        "സി.പി.എം", "സി.പി.ഐ",
    ]

    def __init__(self, model_name: Optional[str] = None) -> None:
        """Initialize the NER tagger.

        Args:
            model_name: HuggingFace model ID for NER.
                        If None, uses dictionary-based tagging.
        """
        self.model_name: Optional[str] = model_name
        self._pipeline: Optional[Any] = None

        if model_name:
            self._load_pipeline(model_name)

    def _load_pipeline(self, model_name: str) -> None:
        """Load a HuggingFace NER pipeline.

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
        except (ImportError, Exception):
            self._pipeline = None

    def tag(self, text: str) -> List[Tuple[str, str]]:
        """Extract named entities from Malayalam text.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (entity_text, entity_type) tuples where
            entity_type is one of PERSON, LOCATION, ORGANIZATION.

        Example:
            >>> ner = NERTagger()
            >>> ner.tag("പിണറായി വിജയൻ കേരളം ഭരിക്കുന്നു")
            [('പിണറായി വിജയൻ', 'PERSON'), ('കേരളം', 'LOCATION')]
        """
        if not text or not text.strip():
            return []

        if self._pipeline is not None:
            return self._tag_with_pipeline(text)

        return self._tag_dictionary_based(text)

    def _tag_with_pipeline(self, text: str) -> List[Tuple[str, str]]:
        """Tag using the transformer pipeline.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (entity_text, entity_type) tuples.
        """
        results: List[Dict[str, Any]] = self._pipeline(text)
        entities: List[Tuple[str, str]] = []
        for entity in results:
            word: str = entity.get("word", "")
            label: str = entity.get("entity_group", entity.get("entity", "O"))
            if label != "O":
                # Normalize label to our standard types
                normalized: str = self._normalize_label(label)
                if normalized:
                    entities.append((word, normalized))
        return entities

    def _tag_dictionary_based(self, text: str) -> List[Tuple[str, str]]:
        """Fallback dictionary-based NER tagging.

        Args:
            text: Input Malayalam text.

        Returns:
            A list of (entity_text, entity_type) tuples.
        """
        entities: List[Tuple[str, str]] = []

        for person in self.KNOWN_PERSONS:
            if person in text:
                entities.append((person, "PERSON"))

        for location in self.KNOWN_LOCATIONS:
            if location in text:
                entities.append((location, "LOCATION"))

        for org in self.KNOWN_ORGANIZATIONS:
            if org in text:
                entities.append((org, "ORGANIZATION"))

        return entities

    @staticmethod
    def _normalize_label(label: str) -> str:
        """Normalize a model label to standard entity types.

        Args:
            label: Raw model output label.

        Returns:
            Normalized label string, or empty string if not recognized.
        """
        label_upper: str = label.upper()
        if "PER" in label_upper:
            return "PERSON"
        if "LOC" in label_upper or "GPE" in label_upper:
            return "LOCATION"
        if "ORG" in label_upper:
            return "ORGANIZATION"
        return ""
