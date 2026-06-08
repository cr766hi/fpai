import json


def display_data(data, indent=0):
    prefix = " " * indent

    if isinstance(data, dict):
        for key, value in data.items():
            print(f"{prefix}{key}:")
            display_data(value, indent + 4)

    elif isinstance(data, list):
        for index, item in enumerate(data, start=1):
            print(f"{prefix}[{index}]")
            display_data(item, indent + 4)

    else:
        print(f"{prefix}{data}")


def load_json_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("File not found.")

    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")

    return None


def main():
    filename = input("JSON file path: ").strip()
    data = load_json_file(filename)

    if data is not None:
        print("\nParsed Data")
        print("-" * 30)
        display_data(data)


if __name__ == "__main__":
    main()