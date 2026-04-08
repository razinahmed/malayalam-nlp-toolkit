"""
Setup script for malayalam-nlp-toolkit.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="malayalam-nlp-toolkit",
    version="0.1.0",
    author="Razin Ahmed",
    author_email="razinahmed@users.noreply.github.com",
    description=(
        "A comprehensive NLP toolkit for Malayalam language processing — "
        "tokenization, stemming, POS tagging, NER, and sentiment analysis"
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/razinahmed/malayalam-nlp-toolkit",
    project_urls={
        "Bug Tracker": "https://github.com/razinahmed/malayalam-nlp-toolkit/issues",
        "Documentation": "https://github.com/razinahmed/malayalam-nlp-toolkit#readme",
        "Source Code": "https://github.com/razinahmed/malayalam-nlp-toolkit",
    },
    packages=find_packages(exclude=["tests*", "examples*"]),
    package_data={
        "malayalam_nlp": ["data/*.txt"],
    },
    include_package_data=True,
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "flake8>=6.0",
            "black>=23.0",
            "mypy>=1.0",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Text Processing :: Linguistic",
        "Natural Language :: Malayalam",
    ],
    keywords=[
        "malayalam", "nlp", "tokenizer", "stemmer", "pos-tagger",
        "ner", "sentiment-analysis", "dravidian", "indian-languages",
        "deep-learning", "transformers", "kerala",
    ],
)
