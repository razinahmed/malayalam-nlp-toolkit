# Contributing to Malayalam NLP Toolkit

Thank you for your interest in contributing to the Malayalam NLP Toolkit! This document provides guidelines and instructions for contributing.

## How to Contribute

### Reporting Bugs

- Use the [GitHub Issues](https://github.com/razinahmed/malayalam-nlp-toolkit/issues) page
- Include a clear description of the bug
- Provide steps to reproduce
- Include sample Malayalam text that triggers the issue
- Mention your Python version and OS

### Suggesting Features

- Open a GitHub issue with the **feature request** label
- Describe the use case and expected behavior
- Include examples with Malayalam text where applicable

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes with clear, descriptive commits
4. Add tests for new functionality
5. Ensure all tests pass:
   ```bash
   pytest
   ```
6. Submit a pull request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/malayalam-nlp-toolkit.git
cd malayalam-nlp-toolkit

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
flake8 malayalam_nlp/
black --check malayalam_nlp/
mypy malayalam_nlp/
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Write docstrings for all public classes and methods
- Use real Malayalam text in examples and tests
- Format code with Black (line length: 88)

## Adding Malayalam Language Data

When contributing linguistic data (stopwords, suffix rules, lexicons):

- Ensure text is in proper Malayalam Unicode (U+0D00 to U+0D7F)
- Verify text with native Malayalam speakers when possible
- Include references or sources for linguistic rules
- Use UTF-8 encoding for all text files

## Testing

- Write unit tests for all new functionality
- Place tests in the `tests/` directory
- Use descriptive test method names
- Include edge cases (empty strings, mixed scripts, etc.)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
