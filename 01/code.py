import os
from typing import Generator, Tuple

def extract_lr_data(line):
    """
    Extracts the leading character ('L' or 'R') and the following number 
    from a single line string like "L123" or "R45".

    Args:
        line (str): A string formatted as "L|R"<number>.

    Returns:
        tuple: A tuple containing the character (str) and the number (int).
    """
    # 1. Strip whitespace/newline characters for reliable parsing
    cleaned_line = line.strip()

    # 2. Extract the first character (the letter)
    # 
    letter = cleaned_line[0] 

    # 3. Extract the rest of the string (the number) and convert to int
    # Slicing from index 1 to the end (e.g., "L123"[1:] gives "123")
    try:
        number = int(cleaned_line[1:])
    except ValueError:
        # Handle cases where the part after the letter is not a valid number
        raise ValueError(f"Invalid format: '{cleaned_line}' does not contain a valid number after the first character.")

    return letter, number


def process_file_generator(file_path: str) -> Generator[Tuple[str, int], None, None]:
    """
    A generator function that reads a file line-by-line and yields 
    the extracted (letter, number) tuple for each line.
    
    Args:
        file_path (str): The path to the input file.
        
    Yields:
        tuple: A tuple (letter: str, number: int) for each valid line.
    """
    print(f"--- Starting file read for: {file_path} ---")
    
    try:
        with open(file_path, 'r') as f:
            for line_number, line in enumerate(f, 1):
                # Skip lines that are only whitespace
                if not line.strip():
                    continue

                try:
                    # Use the extraction routine defined above
                    yield extract_lr_data(line)
                    
                except ValueError as e:
                    # Log the error and continue to the next line
                    print(f"Skipping line {line_number}: {e}")
                    
    except FileNotFoundError:
        print(f"Error: File not found at path '{file_path}'")
    except Exception as e:
        print(f"An unexpected error occurred during file processing: {e}")
        
    print("--- File processing complete ---")
    
    
FILE_NAME = "input.txt"
# 2. Process the file using the generator
extracted_results = process_file_generator(FILE_NAME)

# 3. Iterate through the results and print them (This is where the actual work happens)
print("\n--- Iterating through Generator Results ---")
total_records = 0
for letter, number in extracted_results:
    print(f"Record: Letter='{letter}', Number={number}")
    total_records += 1

print(f"\nSuccessfully processed {total_records} records.")