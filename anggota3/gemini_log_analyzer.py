import re
from collections import Counter

class LogAnalyzer:
    """Parses log files to extract and summarize error patterns."""
    def __init__(self, file_path):
        self.file_path = file_path
        self.error_counts = Counter()
        self.log_pattern = re.compile(r'(ERROR|WARNING|INFO): (.*)')

    def analyze(self):
        """Reads the file and processes log lines."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                for line in file:
                    match = self.log_pattern.search(line)
                    if match:
                        level, message = match.groups()
                        if level == 'ERROR':
                            self.error_counts[message.strip()] += 1
            self.display_report()
        except FileNotFoundError:
            print(f"Error: The file '{self.file_path}' was not found.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def display_report(self):
        """Outputs a summary of error occurrences."""
        print("\n--- Log Analysis Report (Errors) ---")
        if not self.error_counts:
            print("No errors found or log file is empty.")
        else:
            for message, count in self.error_counts.items():
                print(f"Count: {count} | Message: {message}")
        print("------------------------------------\n")

if __name__ == "__main__":
    # Ensure a dummy log file exists for demonstration
    log_filename = "server.log"
    with open(log_filename, 'w', encoding='utf-8') as f:
        f.write("INFO: Server started\n")
        f.write("ERROR: Connection timeout\n")
        f.write("ERROR: Database connection failed\n")
        f.write("ERROR: Connection timeout\n")
        f.write("WARNING: High memory usage\n")

    # Run analysis
    analyzer = LogAnalyzer(log_filename)
    analyzer.analyze()