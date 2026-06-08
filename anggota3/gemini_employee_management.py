class Employee:
    """Represents an employee in the organization."""
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        return f"ID: {self.emp_id} | Name: {self.name} | Position: {self.position} | Salary: ${self.salary:,.2f}"


class EmployeeManager:
    """Manages employee records."""
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp_id, name, position, salary):
        if emp_id not in self.employees:
            self.employees[emp_id] = Employee(emp_id, name, position, salary)
            print(f"Employee '{name}' added successfully.")
        else:
            print("Error: Employee ID already exists.")

    def remove_employee(self, emp_id):
        if emp_id in self.employees:
            removed = self.employees.pop(emp_id)
            print(f"Employee '{removed.name}' removed.")
        else:
            print("Error: Employee ID not found.")

    def list_employees(self):
        print("\n--- Employee Records ---")
        if not self.employees:
            print("No employees found.")
        else:
            for emp in self.employees.values():
                print(emp)
        print("------------------------\n")


if __name__ == "__main__":
    manager = EmployeeManager()

    # Demonstration
    manager.add_employee("E001", "Alice Smith", "Software Engineer", 85000)
    manager.add_employee("E002", "Bob Johnson", "Product Manager", 95000)
    
    manager.list_employees()
    
    manager.remove_employee("E001")
    
    manager.list_employees()