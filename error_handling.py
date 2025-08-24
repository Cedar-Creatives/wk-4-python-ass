# Error Handling

name_of_file = input("Enter the name of the file you want to read: ")

try:
    # Try opening the file
    with open(name_of_file, "r") as f:
        content = f.read()
        print("\nFile content:\n", content)

except FileNotFoundError:
    # Handles if the file is missing
    print("Error: File not found. Please check the filename and try again.")


except Exception as e:
    # Handles any other unexpected errors
    print(f"An unexpected error occurred: {e}")
