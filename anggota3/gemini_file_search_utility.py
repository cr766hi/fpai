import os

def search_files(directory, search_term):
    """
    Searches for files containing the search_term in their name 
    within the specified directory and its subdirectories.
    """
    print(f"\nSearching for '{search_term}' in '{directory}'...\n")
    found_files = []

    try:
        for root, dirs, files in os.walk(directory):
            for file in files:
                if search_term.lower() in file.lower():
                    full_path = os.path.join(root, file)
                    found_files.append(full_path)
                    print(f"Found: {full_path}")
        
        if not found_files:
            print("No matching files found.")
        else:
            print(f"\nTotal files found: {len(found_files)}")
            
    except PermissionError:
        print("Error: Permission denied accessing some directories.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Get user input for directory and file search term
    target_dir = input("Enter directory path to search (or '.' for current): ").strip()
    term = input("Enter part of the filename to search for: ").strip()

    if os.path.exists(target_dir):
        search_files(target_dir, term)
    else:
        print("Invalid directory path.")