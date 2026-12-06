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
        for word in words:
            if word == target:
                count += 1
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
        total_characters = 0
        for word in words:
                total_characters += len(word)
        average_length = total_characters / len(words)
        return average_length


def count_paragraphs(text: str) -> int:
    """Counts the number of paragraphs in the text based on empty lines
    separating blocks of text."""

    if not text or not text.strip():
        print("Number of paragraphs: 1")
        return 1
    else:
        blocks = re.split(r"\n\s*\n", text.strip())
        paragraph_count = 0
        for block in blocks:
            if block.strip():
                paragraph_count += 1
        return paragraph_count


def count_sentences(text: str) -> int:
    """Counts the number of sentences in the text based on sentence-ending
    punctuation marks (periods, exclamation marks, and question marks)."""

    if not text or not text.strip():
        print("Number of sentences: 1")
        return 1
    else:
        raw_sentences = re.split(r"[.!?]+", text.strip())
        sentence_count = 0
        for sentence in raw_sentences:
            if sentence.strip():
                sentence_count += 1
        return sentence_count if sentence_count > 0 else 1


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
    print(f"Occurrences of '{search_word}': {count_specific_word(article_text, search_word)}")
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")

if __name__ == "__main__":
    main()
