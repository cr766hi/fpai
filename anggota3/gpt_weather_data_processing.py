import csv


def load_weather_data(csv_file):
    temperatures = []

    try:
        with open(csv_file, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                temperatures.append(float(row["temperature"]))

    except FileNotFoundError:
        print("CSV file not found.")
        return []

    except (KeyError, ValueError):
        print("Invalid CSV format.")
        return []

    return temperatures


def display_statistics(temperatures):
    if not temperatures:
        print("No data available.")
        return

    average_temp = sum(temperatures) / len(temperatures)

    print("\nWeather Summary")
    print("-" * 30)
    print(f"Records: {len(temperatures)}")
    print(f"Average Temperature: {average_temp:.2f}")
    print(f"Highest Temperature: {max(temperatures):.2f}")
    print(f"Lowest Temperature: {min(temperatures):.2f}")


def main():
    filename = input("CSV file path: ").strip()

    temperatures = load_weather_data(filename)
    display_statistics(temperatures)


if __name__ == "__main__":
    main()