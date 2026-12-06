from collections import Counter
import re


def count_specific_word(text: str, search_word: str) -> int:
    """Count occurrences of a word in text, ignoring case."""

    if not text or not search_word:
        print(f"Occurrences of '{search_word}': 0")
        return 0
    else:
        words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())
        target = search_word.strip().lower()
        count = words.count(target)
        print(f"Occurrences of '{search_word}': {count}")
        return count

    
def identify_most_common_word(text: str):
    """Identifies the most frequently occurring word in the given text."""

    if not text or not text.strip():
        print("Most common word: None")
        return None
    else:
        words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

    if not words:
        print("Most common word: None")
        return None
    else:
        most_common_word = Counter(words).most_common(1)[0][0]
        print(f"Most common word: {most_common_word}")
        return most_common_word


def calculate_average_word_length(text: str) -> float:
    """Calculates the average length of words in the text, excluding punctuation
    marks and special characters."""

    if not text or not text.strip():
        print("Average word length: 0")
        return 0.0
    else:
        words = re.findall(r"[a-zA-Z0-9]+", text)

    if not words:
        print("Average word length: 0")
        return 0.0
    else:
        total_characters = sum(len(word) for word in words)
        average_length = total_characters / len(words)

        print(f"Average word length: {average_length:.2f}")
        return float(average_length)


def count_paragraphs(text: str) -> int:
    """Counts the number of paragraphs in the text based on empty lines
    separating blocks of text."""

    if not text or not text.strip():
        print("Number of paragraphs: 1")
        return 1
    else:
        paragraphs = [block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]
        paragraph_count = len(paragraphs)

        print(f"Number of paragraphs: {paragraph_count}")
        return paragraph_count


def count_sentences(text: str) -> int:
    """Counts the number of sentences in the text based on sentence-ending
    punctuation marks (periods, exclamation marks, and question marks)."""

    if not text or not text.strip():
        print("Number of sentences: 1")
        return 1
    else:
        sentences = [
        sentence for sentence in re.split(r"[.!?]+", text.strip()) if sentence.strip()
        ]
        sentence_count = len(sentences) if sentences else 1

        print(f"Number of sentences: {sentence_count}")
        return sentence_count


def main():
    """Prompts the user for a news article file and runs all text analysis tasks."""
    print("=== News Article Text Analyzer ===")

    while True:
        file_path = input("Enter the news article filename (e.g., news_article.txt): ").strip()
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                article_text = file.read()
            break
        except FileNotFoundError:
            print(f"Error: '{file_path}' was not found. Please try again.")

    while True:
        search_word = input("Enter the word you want to count: ").strip()
        if search_word:
            break
        else:
            print("Please enter a valid non-empty word.")

    print("\n--- Text Analysis Results ---")
    count_specific_word(article_text, search_word)
    identify_most_common_word(article_text)
    calculate_average_word_length(article_text)
    count_paragraphs(article_text)
    count_sentences(article_text)


if __name__ == "__main__":
    main()
