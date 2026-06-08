from dataclasses import dataclass


@dataclass
class Student:
    student_id: str
    name: str
    grade: float = 0.0


class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self, student):
        self.students[student.student_id] = student

    def update_grade(self, student_id, grade):
        student = self.students.get(student_id)

        if not student:
            print("Student not found.")
            return

        student.grade = grade
        print("Grade updated.")

    def display_students(self):
        if not self.students:
            print("No student records.")
            return

        print("\nStudent Records")
        print("-" * 40)

        for student in self.students.values():
            print(
                f"ID: {student.student_id} | "
                f"Name: {student.name} | "
                f"Grade: {student.grade}"
            )


def main():
    manager = StudentManager()

    while True:
        print("\n1. Add Student")
        print("2. Update Grade")
        print("3. Display Students")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            student = Student(
                input("Student ID: "),
                input("Name: ")
            )
            manager.add_student(student)

        elif choice == "2":
            manager.update_grade(
                input("Student ID: "),
                float(input("Grade: "))
            )

        elif choice == "3":
            manager.display_students()

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()