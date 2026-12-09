# Word Counter Program

import string
from collections import Counter


def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:

            text = file.read().lower()

        # Remove punctuation
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split text into words
        words = text.split()

        # Count word frequency
        frequency = Counter(words)

        # Display total and unique words
        print("\nTotal Words:", sum(frequency.values()))
        print("Unique Words:", len(frequency))

        # Display top 10 common words
        print("\n===== TOP 10 COMMON WORDS =====")
        print(f"{'Word':<15}{'Count':>5}")
        print("-" * 20)

        for word, count in frequency.most_common(10):
            print(f"{word:<15}{count:>5}")

    except FileNotFoundError:
        print("File not found! Please check the file name.")