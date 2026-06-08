class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

employees = [
    Employee("Alice", "HR"),
    Employee("Bob", "IT"),
    Employee("Charlie", "Finance")
]

print("Employee List")

for employee in employees:
    print(employee.name, "-", employee.department)