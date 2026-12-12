str0 = "SMART TEXT ANALYZER"
str1 = "Basic Statistics"
str2 = "Word Frequency Analysis"
str3 = "Find Repeated Words"
str4 = "Search for a Word"
str5 = "Find Longest and Shortest Words"
str6 = "Readability Statistics"

file_path = r"C:\Users\Shubham\Developer\python_projects\Text_Analyzer\sample.txt"

# Common punctuation characters removed from words
punctuation = ".,!?;:'\"()[]{}"


def read_file():
    with open(file_path, "r") as s:
        text = s.read()
        text_word_list = text.split()
        text_lines = text.splitlines()

    return text, text_word_list, text_lines


def display_menu():
    print(str0.center(50, "="))
    print("File: sample.txt")
    print("1. Basic Statistics\n2. Word Frequency Analysis\n3. Find Repeated Words\n4. Search for a Word\n5. Find Longest and Shortest Words\n6. Readability Statistics\n7. Exit")


def basic_stats():
    print(str1.center(50, "="))

    text, text_word_list, text_lines = read_file()

    print(f"Total characters: {len(text)}")
    print(f"Total words: {len(text_word_list)}")
    print(f"Total lines: {len(text_lines)}")


def word_freq():
    print(str2.center(50, "="))

    text, text_word_list, text_lines = read_file()

    word_occur_dict = {}

    for word in text_word_list:
        word = word.strip(punctuation).lower()

        # Ignore tokens containing only punctuation
        if word:
            if word in word_occur_dict:
                word_occur_dict[word] += 1
            else:
                word_occur_dict[word] = 1

    if len(word_occur_dict) != 0:

        max_occur = 0

        for key, value in word_occur_dict.items():
            if value > max_occur:
                max_occur = value
                max_word = key

        # Sort words according to frequency in descending order
        sorted_words = sorted(word_occur_dict.items(), key=lambda x: x[1], reverse=True)

        print(f"Most frequent word: {max_word}, occurrence: {max_occur}")

        for key, value in sorted_words:
            print(f"{key}: {value}")

    else:
        print("No valid words found.")


def repeated_words():
    print(str3.center(50, "="))

    text, text_word_list, text_lines = read_file()

    word_occur_dict = {}

    for word in text_word_list:
        word = word.strip(punctuation).lower()

        if word:
            if word in word_occur_dict:
                word_occur_dict[word] += 1
            else:
                word_occur_dict[word] = 1

    found = False
    repeated_count = 0

    for key, value in word_occur_dict.items():

        if value > 1:
            print(f"{key}: {value}")
            found = True

            # Count all occurrences belonging to repeated words
            repeated_count += value

    if found:
        total_words = sum(word_occur_dict.values())

        # Calculate percentage of repeated-word occurrences
        percentage = (repeated_count / total_words) * 100

        print(f"Repeated word percentage: {percentage:.2f}%")

    else:
        print("No repeated words found.")


def search_word():
    print(str4.center(50, "="))

    text, text_word_list, text_lines = read_file()

    word_occur_dict = {}

    for word in text_word_list:
        word = word.strip(punctuation).lower()

        if word:
            if word in word_occur_dict:
                word_occur_dict[word] += 1
            else:
                word_occur_dict[word] = 1

    inp_search_word = input("Which word would you like to search for: ")
    inp_search_word = inp_search_word.strip(punctuation).lower()

    if inp_search_word == "":
        print("Please enter a valid word.")

    elif inp_search_word in word_occur_dict:
        print(f"{inp_search_word}: {word_occur_dict[inp_search_word]}")

    else:
        print("Word not found.")


def largest_shortest():
    print(str5.center(50, "="))

    text, text_word_list, text_lines = read_file()

    longest_word = None
    shortest_word = None
    longest_len = 0
    shortest_len = float("inf")

    for i in text_word_list:
        i = i.strip(punctuation)

        # Ignore punctuation-only tokens
        if i != "":

            if len(i) > longest_len:
                longest_len = len(i)
                longest_word = i

            if len(i) < shortest_len:
                shortest_len = len(i)
                shortest_word = i

    if longest_word is not None:
        print(f"Longest word: {longest_word}")
        print(f"Shortest word: {shortest_word}")

    else:
        print("No valid words found.")


def readability_stats():
    print(str6.center(50, "="))

    text, text_word_list, text_lines = read_file()

    total_word_len = 0
    valid_word_count = 0

    for words in text_word_list:
        words = words.strip(punctuation).lower()

        if words != "":
            total_word_len += len(words)
            valid_word_count += 1

    if valid_word_count != 0:

        average = total_word_len / valid_word_count

        fullstops = text.count(".")
        question_marks = text.count("?")
        exclamation_marks = text.count("!")

        # Count sentence-ending punctuation
        total_sentences = fullstops + question_marks + exclamation_marks

        # If punctuation is absent, consider the text one sentence
        if total_sentences == 0:
            total_sentences = 1

        average_words_sentence = valid_word_count / total_sentences

        print(f"Average length of words: {average:.2f}")
        print(f"Number of full stops: {fullstops}")
        print(f"Number of question marks: {question_marks}")
        print(f"Number of exclamation marks: {exclamation_marks}")
        print(f"Total sentences: {total_sentences}")
        print(f"Average words per sentence: {average_words_sentence:.2f}")

    else:
        print("No valid words found.")


while True:
    display_menu()

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        basic_stats()

    elif choice == "2":
        word_freq()

    elif choice == "3":
        repeated_words()

    elif choice == "4":
        search_word()

    elif choice == "5":
        largest_shortest()

    elif choice == "6":
        readability_stats()

    elif choice == "7":
        print("Exiting the Text Analyzer")
        break

    else:
        print("Invalid choice! Please select between 1 and 7.")
