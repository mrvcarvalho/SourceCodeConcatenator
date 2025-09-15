import os
from pathlib import Path

def get_unique_filename(base_path):
    """
    Generates a unique filename by adding a suffix (1), (2), (3), etc. if the file already exists.
    
    Args:
        base_path (str): The base file path without suffix.
        
    Returns:
        str: A unique file path that doesn't exist yet.
    """
    if not os.path.exists(base_path):
        return base_path
    
    # Split the path into directory, name, and extension
    directory = os.path.dirname(base_path)
    filename = os.path.basename(base_path)
    name, extension = os.path.splitext(filename)
    
    counter = 1
    while True:
        # Create new filename with suffix
        new_filename = f"{name} ({counter}){extension}"
        new_path = os.path.join(directory, new_filename)
        
        if not os.path.exists(new_path):
            return new_path
        
        counter += 1

def concatenate_files(input_directory, project_name, file_encoding, file_extensions):
    """
    Recursively searches for files with specified extensions in a directory and concatenates them into a single output file.
    Files are opened and read with the specified encoding.
    The output file is created in the Windows Downloads folder with the name <project_name>_ALL_FILES.txt.
    If the file already exists, a suffix (1), (2), (3), etc. is added.

    Args:
        input_directory (str): Input directory path.
        project_name (str): Project name to create the output file name.
        file_encoding (str): File encoding to use for reading and writing files.
        file_extensions (list): List of file extensions to search for.
    """

    target_files = []
    for root, _, files in os.walk(input_directory):
        for file in files:
            # Check if file has any of the specified extensions
            if any(file.endswith(f".{ext}") for ext in file_extensions):
                target_files.append(os.path.join(root, file))

    # Get Windows Downloads folder path
    downloads_folder = str(Path.home() / "Downloads")
    
    # Create base output file path
    base_output_file = os.path.join(downloads_folder, f"{project_name}_ALL_FILES.txt")
    
    # Get unique filename (adds suffix if file exists)
    output_file = get_unique_filename(base_output_file)

    try:
        # Open output file with specified encoding
        with open(output_file, "w", encoding=file_encoding) as outfile:
            # Write header with file information
            outfile.write(f"// ===============================================\n")
            outfile.write(f"// CONCATENATED FILES FROM: {input_directory}\n")
            outfile.write(f"// PROJECT: {project_name}\n")
            outfile.write(f"// FILE EXTENSIONS: {', '.join(file_extensions)}\n")
            outfile.write(f"// TOTAL FILES: {len(target_files)}\n")
            outfile.write(f"// GENERATED: {os.path.basename(output_file)}\n")
            outfile.write(f"// ===============================================\n\n")
            
            for target_file in target_files:
                try:
                    # Open target files with specified encoding
                    with open(target_file, "r", encoding=file_encoding) as input_file:
                        outfile.write(f"// --------------- File: {target_file} ---------------\n\n")  # Add separator with file name
                        
                        for line in input_file:
                            trimmed_line = line.rstrip()

                            if trimmed_line != '': 
                                outfile.write(trimmed_line)
                                outfile.write("\n")

                        outfile.write("\n\n")  # Add space between files

                except Exception as e:
                    print(f"Error reading file {target_file}: {e}")
                    raise SystemExit("Intentionally terminating the program.")

        print(f"Files concatenated successfully!")
        print(f"Output file: {os.path.basename(output_file)}")
        print(f"Full path: {output_file}")
        print(f"Total files processed: {len(target_files)}")
        
    except Exception as e:
        print(f"Error creating/writing output file: {e}")
        raise SystemExit("Intentionally terminating the program.")


if __name__ == "__main__":
    # Get file extensions from user
    extensions_input = input("Enter file extensions separated by commas (e.g., cs,json,txt,cpp): ").strip()
    file_extensions = [ext.strip() for ext in extensions_input.split(",") if ext.strip()]
    
    if not file_extensions:
        print("Error: No valid file extensions provided.")
        exit(1)
    
    # Get input directory from user
    input_directory = input("Enter the initial folder path: ").strip()
    
    if not input_directory:
        print("Error: No directory path provided.")
        exit(1)
    
    # Set file encoding
    file_encoding = "UTF-8"
    
    # Extract project name from directory path
    project_name = os.path.basename(os.path.normpath(input_directory))
    
    # Get Downloads folder for display
    downloads_folder = str(Path.home() / "Downloads")
    
    print(f"\nInput directory: {input_directory}")
    print(f"Project name: {project_name}")
    print(f"File extensions: {file_extensions}")
    print(f"File encoding: {file_encoding}")
    print(f"Output will be saved to: {downloads_folder}")

    if not os.path.isdir(input_directory):
        print(f"Error: The input directory '{input_directory}' does not exist.")
    else:
        concatenate_files(input_directory, project_name, file_encoding, file_extensions)