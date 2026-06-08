import json
import os

def parse_json_file(file_path):
    """Reads and parses a JSON file, displaying its contents."""
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            print(f"\n--- Parsed JSON Data from {file_path} ---")
            print(json.dumps(data, indent=4))
            print("------------------------------------------\n")
            return data
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON. Check file formatting.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def create_sample_json(file_path):
    """Creates a sample JSON file for demonstration."""
    sample_data = {
        "company": "Tech Solutions",
        "employees": [
            {"id": 1, "name": "Alice", "role": "Developer"},
            {"id": 2, "name": "Bob", "role": "Designer"}
        ],
        "active": True
    }
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(sample_data, file, indent=4)
    print(f"Sample file '{file_path}' created.\n")

if __name__ == "__main__":
    filename = "data.json"
    
    # Create sample if it doesn't exist
    if not os.path.exists(filename):
        create_sample_json(filename)
        
    # Parse the JSON
    parse_json_file(filename)