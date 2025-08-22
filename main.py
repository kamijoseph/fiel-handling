def modify_file():
    # Ask user for filename
    filename = input("Enter the filename to read: ").strip()

    try:
        # Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        # Generate new filename
        new_filename = filename.rsplit(".", 1)
        if len(new_filename) == 2:
            new_filename = f"{new_filename[0]}_modified.{new_filename[1]}"
        else:
            new_filename = f"{filename}_modified"

        # Write to new file
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when accessing '{filename}'.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    modify_file()
