import csv

filename = "people.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Alice", 25])
    writer.writerow(["Bob", 30])

with open(filename, newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"], row["Age"])