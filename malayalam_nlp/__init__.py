"""
Malayalam NLP Toolkit
=====================

A comprehensive NLP toolkit for Malayalam language processing including
tokenization, stemming, POS tagging, named entity recognition, and
sentiment analysis powered by deep learning.

Author: Razin Ahmed
GitHub: https://github.com/razinahmed/malayalam-nlp-toolkit
License: MIT
"""

__version__ = "0.1.0"
__author__ = "Razin Ahmed"

from malayalam_nlp.tokenizer import MalayalamTokenizer
from malayalam_nlp.stemmer import MalayalamStemmer
from malayalam_nlp.pos_tagger import POSTagger
from malayalam_nlp.ner import NERTagger
from malayalam_nlp.sentiment import SentimentAnalyzer

__all__ = [
    "MalayalamTokenizer",
    "MalayalamStemmer",
    "POSTagger",
    "NERTagger",
    "SentimentAnalyzer",
]
