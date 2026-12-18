"""Analyze a news article and report basic text statistics."""

from collections import Counter
from pathlib import Path
import re


_WORD_PATTERN = re.compile(r"[^\W_]+(?:['’][^\W_]+)*", re.UNICODE)


def _words(text: str) -> list[str]:
    return _WORD_PATTERN.findall(text.casefold())


def count_specific_word(text: str, search_word: str) -> int:
    """Return case-insensitive substring occurrences of search_word."""
    if not search_word:
        return 0
    return text.casefold().count(search_word.casefold())


def identify_most_common_word(text: str) -> str | None:
    """Return the most frequent word, or None when the text has no words."""
    words = _words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Return the mean word length, excluding punctuation and symbols."""
    words = _words(text)
    if not words:
        return 0.0
    lengths = [
        sum(len(part) for part in re.findall(r"[^\W_]+", word, re.UNICODE))
        for word in words
    ]
    return sum(lengths) / len(lengths)


def count_paragraphs(text: str) -> int:
    """Count non-empty text blocks separated by one or more blank lines."""
    stripped_text = text.strip()
    if not stripped_text:
        return 1
    paragraphs = re.split(r"(?:\r?\n)[ \t]*(?:\r?\n)+", stripped_text)
    return sum(bool(paragraph.strip()) for paragraph in paragraphs)


def count_sentences(text: str) -> int:
    """Count sentence-like segments separated by ., !, or ?."""
    if not text.strip():
        return 1
    sentences = re.split(r"[.!?]+", text)
    return sum(bool(sentence.strip()) for sentence in sentences)


def main() -> None:
    article_path = Path(__file__).with_name("news_article.txt")
    article_text = article_path.read_text(encoding="utf-8")

    print(f"Article: {article_path.name}")
    most_common_word = identify_most_common_word(article_text)
    if most_common_word is None:
        print("Most common word: no words found")
    else:
        print(f"Most common word: {most_common_word}")

    statistics = (
        ("Average word length", f"{calculate_average_word_length(article_text):.2f}"),
        ("Paragraph count", count_paragraphs(article_text)),
        ("Sentence count", count_sentences(article_text)),
    )
    for label, value in statistics:
        print(f"{label}: {value}")

    while True:
        search_word = input(
            "\nEnter a word to count (press Enter when finished): "
        ).strip()
        if not search_word:
            break
        occurrences = count_specific_word(article_text, search_word)
        if occurrences:
            print(f"Occurrences of {search_word!r}: {occurrences}")
        else:
            print(f"No occurrences of {search_word!r} were found.")

    print("\nAnalysis complete.")


if __name__ == "__main__":
    main()
