import csv

employees = [
    ["Alice", "HR"],
    ["Bob", "IT"],
    ["Charlie", "Finance"]
]

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Department"])

    for employee in employees:
        writer.writerow(employee)

print("CSV file created.")