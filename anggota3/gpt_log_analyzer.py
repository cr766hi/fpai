from collections import Counter


def analyze_log_file(log_path):
    counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})

    try:
        with open(log_path, "r", encoding="utf-8") as log_file:
            for line in log_file:
                for level in counts:
                    if level in line:
                        counts[level] += 1

    except FileNotFoundError:
        print("Log file not found.")
        return None

    return counts


def print_report(counts):
    print("\nLog Summary Report")
    print("-" * 25)

    for level, total in counts.items():
        print(f"{level:<10}: {total}")

    print("-" * 25)
    print("Total Entries:", sum(counts.values()))


def main():
    path = input("Log file path: ").strip()

    summary = analyze_log_file(path)

    if summary:
        print_report(summary)


if __name__ == "__main__":
    main()