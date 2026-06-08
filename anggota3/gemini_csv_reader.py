import csv
import sys

def read_csv(file_path):
    """Reads and prints the contents of a CSV file."""
    try:
        with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            
            # Print each row in the CSV
            for row in reader:
                print(", ".join(row))
                
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example usage: Replace 'data.csv' with your actual file path
    # or pass it as a command line argument
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    else:
        # Create a dummy file for demonstration purposes if no file is provided
        target_file = 'example.csv'
        with open(target_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Name', 'Department'])
            writer.writerow(['1', 'Alice', 'Engineering'])
            writer.writerow(['2', 'Bob', 'Marketing'])
        print(f"Created '{target_file}' for demonstration.\n")

    read_csv(target_file)