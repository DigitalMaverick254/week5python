import os

def process_file():
    """
    Reads a file from the user, modifies its content, and writes the
    modified version to a new file.

    Includes error handling for file not found and other I/O errors.
    """
    source_filename = input("Please enter the name of the file to read: ")
    # Create the output filename by adding a suffix
    dest_filename = os.path.splitext(source_filename)[0] + "_modified" + os.path.splitext(source_filename)[1]

    try:
        # Read the content of the source file
        with open(source_filename, 'r') as file:
            content = file.read()
            print(f"\nSuccessfully read content from '{source_filename}'.")

        # Modify the content (e.g., convert to uppercase and add a header)
        modified_content = f"--- MODIFIED CONTENT ---\n\n{content.upper()}\n\n--- END OF MODIFICATION ---"

        # Write the modified content to the new destination file
        with open(dest_filename, 'w') as new_file:
            new_file.write(modified_content)
            print(f"Successfully wrote modified content to '{dest_filename}'.")

    except FileNotFoundError:
        print(f"\nERROR: The file '{source_filename}' was not found.")
        print("Please check the filename and try again.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    process_file()
