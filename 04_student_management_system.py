import csv
import os

FILE_NAME = "students.csv"
FIELD_NAMES = ["roll_number", "name", "marks"]


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()


def load_students():
    create_file()

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_students(students):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()
    roll_number = input("Enter roll number: ").strip()

    if not roll_number:
        print("Roll number cannot be empty.")
        return

    if any(student["roll_number"] == roll_number for student in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter student name: ").strip()

    try:
        marks = float(input("Enter marks: "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter marks as a number.")
        return

    students.append({
        "roll_number": roll_number,
        "name": name,
        "marks": marks
    })
    save_students(students)
    print("Student added successfully.")


def search_student():
    roll_number = input("Enter roll number to search: ").strip()
    students = load_students()

    for student in students:
        if student["roll_number"] == roll_number:
            print("Roll number:", student["roll_number"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def delete_student():
    roll_number = input("Enter roll number to delete: ").strip()
    students = load_students()
    updated_students = [
        student for student in students
        if student["roll_number"] != roll_number
    ]

    if len(updated_students) == len(students):
        print("Student not found.")
    else:
        save_students(updated_students)
        print("Student deleted successfully.")


def display_students():
    students = load_students()

    if not students:
        print("No student records are available.")
        return

    print("\\nSTUDENT RECORDS")
    for student in students:
        print(
            student["roll_number"],
            "-",
            student["name"],
            "-",
            student["marks"]
        )


def main():
    while True:
        print("\\n----- STUDENT MANAGEMENT SYSTEM -----")
        print("1. Add student")
        print("2. Search student")
        print("3. Delete student")
        print("4. Display all students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Student records saved. Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
