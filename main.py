import json
import os

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.json")


def load_students(filename: str = FILE_NAME) -> list[dict]:
    """Load student records from a JSON file safely."""
    try:
        if not os.path.exists(filename):
            with open(filename, "w", encoding="utf-8") as f:
                json.dump([], f, indent=2)
            return []
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                print("Error loading file: students.json must contain a JSON list.")
                return []
            records = []
            for student in data:
                if (
                    isinstance(student, dict)
                    and isinstance(student.get("id"), int)
                    and isinstance(student.get("name"), str)
                    and isinstance(student.get("course"), str)
                    and isinstance(student.get("marks"), (int, float))
                ):
                    records.append(student)
            return records
    except (json.JSONDecodeError, OSError) as e:
        print(f"Error loading file: {e}")
        return []
    finally:
        pass


def save_students(students: list[dict], filename: str = FILE_NAME) -> None:
    """Save student records to a JSON file."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=2)
        print("Saved changes to students.json.")
    except OSError as e:
        print(f"Error saving file: {e}")
    finally:
        pass


def add_student(students: list[dict]) -> None:
    try:
        student_id = int(input("Enter Student ID: ").strip())
        if student_id <= 0:
            print("Student ID must be a positive integer.")
            return
        if any(s["id"] == student_id for s in students):
            print("A student with this ID already exists.")
            return
        name = input("Enter Student Name: ").strip()
        course = input("Enter Course: ").strip()
        if not name or not course:
            print("Student name and course cannot be empty.")
            return
        marks = float(input("Enter Marks (0-100): ").strip())
        if not (0 <= marks <= 100):
            print("Marks must be between 0 and 100.")
            return
        students.append({
            "id": student_id,
            "name": name,
            "course": course,
            "marks": marks,
        })
        save_students(students)
    except ValueError:
        print("Invalid input. ID must be an integer and marks must be a number.")
    finally:
        print("Add operation finished.")


def view_students(students: list[dict]) -> None:
    if not students:
        print("No student records found.", flush=True)
        return
    print("\n--- Student Records ---", flush=True)
    print(f"Total students: {len(students)}", flush=True)
    for s in students:
        print(
            f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']} | Marks: {s['marks']}",
            flush=True,
        )
    # List comprehension & lambda example: top scorers (>= 80)
    top_names = [s["name"] for s in students if (lambda m: m >= 80)(s["marks"])]
    print("Top Scorers (>=80):", ", ".join(top_names) if top_names else "None", flush=True)


def update_student(students: list[dict]) -> None:
    try:
        student_id = int(input("Enter Student ID to update: ").strip())
        for s in students:
            if s["id"] == student_id:
                new_name = input(f"New name (current {s['name']}, Enter to skip): ").strip()
                new_marks = input(f"New marks (current {s['marks']}, Enter to skip): ").strip()
                new_course = input(f"New course (current {s['course']}, Enter to skip): ").strip()
                changed = False
                if new_name:
                    s["name"] = new_name
                    changed = True
                if new_marks:
                    marks_val = float(new_marks)
                    if 0 <= marks_val <= 100:
                        s["marks"] = marks_val
                        changed = True
                    else:
                        print("Marks out of range; keeping old marks.")
                if new_course:
                    s["course"] = new_course
                    changed = True
                if changed:
                    save_students(students)
                else:
                    print("No changes made.")
                return
        print("Student ID not found.")
    except ValueError:
        print("Invalid numeric input.")
    finally:
        print("Update operation finished.")


def delete_student(students: list[dict]) -> None:
    try:
        student_id = int(input("Enter Student ID to delete: ").strip())
        updated = [s for s in students if s["id"] != student_id]
        if len(updated) == len(students):
            print("Student ID not found.")
            return
        students[:] = updated
        save_students(students)
    except ValueError:
        print("Invalid ID.")
    finally:
        print("Delete operation finished.")


def main() -> None:
    students = load_students()
    while True:
        print(
            "\n1. Add Student\n2. View Students\n3. Update Student\n4. Delete Student\n5. Exit",
            flush=True,
        )
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Pick 1-5.")


if __name__ == "__main__":
    main()