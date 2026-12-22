# Week 2 – Data Structures & File Handling

This folder contains the Week 2 Python assignments and mini-project.

## Files

1. `01_contact_book_using_dictionary.py` – Add, search, update, delete, and display contacts using a dictionary.
2. `02_word_counter_from_text_file.py` – Count words, lines, and characters in a text file.
3. `03_json_file_reader.py` – Read JSON data and print it in an indented format.
4. `04_student_management_system.py` – Add, search, delete, and display student records stored in a CSV file.

## Sample files

- `sample_text.txt` is provided for testing the word counter.
- `sample_data.json` is provided for testing the JSON reader.
- `students.csv` starts with a header row. The student management program adds records to it.

## How to run

Use Python 3. Open a terminal in this folder and run a program, for example:

```bash
python3 01_contact_book_using_dictionary.py
```

Run the other files in the same way. For the word counter, enter `sample_text.txt`.
For the JSON reader, enter `sample_data.json`.

The student management program reads and updates `students.csv` in the same folder.

## Notes

- The contact book uses an in-memory dictionary, so its contacts are cleared when the program exits.
- The sample files contain fictional course information only.
- Marks in the student management system are accepted from 0 to 100.
