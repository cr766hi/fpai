class AttendanceSystem:
    def __init__(self):
        self.attendance = {}

    def mark_present(self, student):
        self.attendance[student] = "Present"

    def report(self):
        print("Attendance Report")
        for student, status in self.attendance.items():
            print(f"{student}: {status}")

system = AttendanceSystem()

for name in ["Alice", "Bob", "Charlie"]:
    system.mark_present(name)

system.report()