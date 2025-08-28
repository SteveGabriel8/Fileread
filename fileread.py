
def modify_content(text):
    """Modify the content (example: make all text uppercase)."""
    return text.upper()

filename = input("Enter the filename to read: ")

try:
    # Try opening and reading the file
    with open(filename, "r") as f:
        content = f.read()

    # Modify the content
    modified_content = modify_content(content)

    # Write the modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as f:
        f.write(modified_content)

    print(f"Success! Modified content has been written to '{new_filename}'.")

except FileNotFoundError:
    print("Error: The file does not exist. Please check the filename.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print("An unexpected error occurred:", e)
