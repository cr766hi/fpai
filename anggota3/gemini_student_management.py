class Student:
    """Represents a student record."""
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | Grade: {self.grade}"


class StudentManagementSystem:
    """Manages student data using a dictionary for quick lookup."""
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, age, grade):
        if student_id not in self.students:
            self.students[student_id] = Student(student_id, name, age, grade)
            print(f"Student '{name}' added.")
        else:
            print("Error: Student ID already exists.")

    def remove_student(self, student_id):
        if student_id in self.students:
            removed = self.students.pop(student_id)
            print(f"Student '{removed.name}' removed.")
        else:
            print("Error: Student ID not found.")

    def view_students(self):
        print("\n--- Student Directory ---")
        if not self.students:
            print("No records found.")
        else:
            for student in self.students.values():
                print(student)
        print("-------------------------\n")


if __name__ == "__main__":
    system = StudentManagementSystem()

    # Demonstration
    system.add_student("101", "Alice", 20, "A")
    system.add_student("102", "Bob", 22, "B")
    
    system.view_students()
    
    system.remove_student("101")
    
    system.view_students()