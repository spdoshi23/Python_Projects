# Contact Book

A menu-driven Python command-line application for managing contacts with full CRUD (Create, Read, Update, Delete) functionality, case-insensitive name matching, and 10-digit phone number validation.

Built with pure Python using no external dependencies.

## Features

1. **Add Contact**
   - Strips leading/trailing whitespace and rejects empty names.
   - Prevents duplicate entries using case-insensitive name checks.
   - Validates that phone numbers contain exactly 10 numeric digits.
2. **View All Contacts**
   - Displays all stored contacts in `Name: Phone Number` format, or notifies the user if the list is empty.
3. **Search Contact**
   - Performs a case-insensitive lookup and displays the matching contact with its original capitalization preserved.
4. **Update Contact**
   - Finds an existing contact regardless of input casing, validates the new 10-digit phone number, and updates the record without altering the original name's capitalization.
5. **Delete Contact**
   - Locates and removes an existing contact using case-insensitive matching.
6. **Pre-loaded Sample Data**
   - Comes initialized with 10 sample contacts so you can test viewing, searching, updating, and deleting immediately.

## Requirements

- Python 3.x (Standard Library only — no third-party packages required)

## Setup & Usage

1. **Clone the repository and navigate to the project folder:**
   ```bash
   git clone [https://github.com/spdoshi23/python_projects.git](https://github.com/spdoshi23/python_projects.git)
   cd python_projects/Contact_Book
   ```
   *(Adjust the folder name if your directory is named differently.)*

2. **Run the script:**
   ```bash
   python contact_book.py
   ```
   *(Replace `contact_book.py` with your actual filename if different.)*

## Sample Menu

```text
===================CONTACT BOOK===================
1. Add Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
Enter your choice:
```

## Notes

- Contacts are stored in an in-memory Python dictionary (`contacts`), so changes persist only for the current session and reset to the default sample data when the program restarts.

## Author

**Shubham Doshi** — [@spdoshi23](https://github.com/spdoshi23)