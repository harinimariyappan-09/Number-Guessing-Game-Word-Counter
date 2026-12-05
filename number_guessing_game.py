        if file_name == "sample_text.txt":
            create_sample_file(file_path)
            print("Sample text file created.")
        else:
            print("File not found. Check the file name and try again.")
            return

    try:
        content = file_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Unable to read the file: {error}")
        return

    words = re.findall(r"\b[\w']+\b", content.lower())
    frequency = Counter(words)

    print("\n----- WORD COUNT RESULTS -----")
    print(f"File name: {file_path.name}")
    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(frequency)}")

    if not frequency:
        print("The file contains no words.")
        return

    print("\nWord Frequency:")
    for word, count in frequency.most_common():
        print(f"{word}: {count}")


def main():
    while True:
        print("\n====================================")
        print(" NUMBER GUESSING GAME & WORD COUNTER")
        print("====================================")
        print("1. Play Number Guessing Game")
        print("2. Word Counter (Read a Text File)")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice! Select 1, 2, or 3.")


if __name__ == "__main__":
    main()
