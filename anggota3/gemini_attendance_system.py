import datetime

class AttendanceSystem:
    def __init__(self):
        # Dictionary to store attendance records: {student_id: [list of timestamps]}
        self.records = {}
        # Dictionary to store student names: {student_id: name}
        self.students = {}

    def register_student(self, student_id, name):
        """Registers a new student in the system."""
        if student_id not in self.students:
            self.students[student_id] = name
            self.records[student_id] = []
            print(f"Student {name} (ID: {student_id}) registered.")
        else:
            print("Error: Student ID already exists.")

    def mark_attendance(self, student_id):
        """Marks attendance for a student with the current timestamp."""
        if student_id in self.students:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.records[student_id].append(timestamp)
            print(f"Attendance marked for {self.students[student_id]} at {timestamp}.")
        else:
            print("Error: Student ID not found.")

    def get_report(self):
        """Displays the attendance report for all students."""
        print("\n--- Attendance Report ---")
        if not self.students:
            print("No students registered.")
            return

        for student_id, name in self.students.items():
            check_ins = self.records[student_id]
            print(f"ID: {student_id} | Name: {name} | Check-ins: {len(check_ins)}")
            for time in check_ins:
                print(f"  - {time}")
        print("-------------------------\n")

# Main execution loop
if __name__ == "__main__":
    system = AttendanceSystem()

    # Pre-registering some students
    system.register_student("001", "Alice")
    system.register_student("002", "Bob")

    # Marking attendance
    system.mark_attendance("001")
    system.mark_attendance("002")
    system.mark_attendance("001")

    # Displaying report
    system.get_report()