# Smart Text Analyzer

A menu-driven Python command-line application that analyzes a local text file (`sample.txt`) and computes basic file counts, word frequency rankings, repetition percentages, keyword search results, word-length extremes, and readability metrics.

Built with pure Python using no external dependencies.

## Features

1. **Basic Statistics**
   - Counts total characters, words, and lines in the file.
2. **Word Frequency Analysis**
   - Strips leading/trailing punctuation (`.,!?;:'"()[]{}`) and normalizes words to lowercase.
   - Identifies the most frequent word and prints all words ranked from highest to lowest occurrence.
3. **Find Repeated Words**
   - Lists every word that appears more than once along with its frequency.
   - Calculates the percentage of total words that are repeated.
4. **Search for a Word**
   - Prompts for a target word, normalizes the input, validates against empty entries, and reports its occurrence count.
5. **Find Longest and Shortest Words**
   - Scans cleaned words and displays the longest and shortest valid words in the text.
6. **Readability Statistics**
   - Calculates average word length.
   - Counts terminal punctuation marks (`.`, `?`, `!`) to estimate total sentences (defaults to `1` if none are present).
   - Computes average words per sentence.

## Requirements

- Python 3.x (Standard Library only — no third-party packages required)

## Setup & Usage

1. **Clone the repository and navigate to the project folder:**
   ```bash
   git clone [https://github.com/spdoshi23/python_projects.git](https://github.com/spdoshi23/python_projects.git)
   cd python_projects/Text_Analyzer
   ```

2. **Configure the file path:**
   Open the Python script and update `file_path` to point to your local `sample.txt` (or set it to `"sample.txt"` if running from the same directory):
   ```python
   file_path = "sample.txt"
   ```

3. **Run the script:**
   ```bash
   python text_analyzer.py
   ```
   *(Replace `text_analyzer.py` with your actual filename if different.)*

## Sample Menu

```text
===============SMART TEXT ANALYZER================
File: sample.txt
1. Basic Statistics
2. Word Frequency Analysis
3. Find Repeated Words
4. Search for a Word
5. Find Longest and Shortest Words
6. Readability Statistics
7. Exit
Enter your choice:
```

## Notes

- Make sure `sample.txt` exists at the configured `file_path` before running the program.
- Words consisting solely of punctuation are ignored during frequency, search, length, and readability calculations.

## Author

**Shubham Doshi** — [@spdoshi23](https://github.com/spdoshi23)