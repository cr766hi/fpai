import csv
import os

def write_to_csv(file_path, data_header, data_rows):
    """Writes a list of data rows to a CSV file."""
    try:
        # Check if file exists to determine if we need to write header
        file_exists = os.path.isfile(file_path)

        with open(file_path, mode='a', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header if the file is new
            if not file_exists:
                writer.writerow(data_header)
            
            # Write the data rows
            writer.writerows(data_rows)
            
        print(f"Successfully wrote {len(data_rows)} rows to '{file_path}'.")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Define file name
    filename = "output.csv"
    
    # Define structure and data
    header = ['ID', 'Name', 'Role']
    rows = [
        ['101', 'Alice', 'Developer'],
        ['102', 'Bob', 'Designer'],
        ['103', 'Charlie', 'Manager']
    ]
    
    # Execute writer
    write_to_csv(filename, header, rows)