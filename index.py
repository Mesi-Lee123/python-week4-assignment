# File Read & Write with Error Handling and Modification Menu
# This program reads a file, allows the user to modify its content,
# and writes the modified content into a new file.

def modify_content(content, choice):
    """
    Modify text content based on user choice.
    1 = UPPERCASE, 2 = lowercase, 3 = reverse text, 4 = Title Case
    """
    if choice == "1":
        return content.upper()       # Convert to uppercase
    elif choice == "2":
        return content.lower()       # Convert to lowercase
    elif choice == "3":
        return content[::-1]         # Reverse the text
    elif choice == "4":
        return content.title()       # Convert to title case
    else:
        print("⚠️ Invalid choice. No modification applied.")
        return content               # Return original content if choice invalid


def main():
    """Main function to handle file reading, modifying, and writing."""
    
    # Ask the user for the filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as infile:
            content = infile.read()   # Read entire file content
            print("\n📄 Original File Content:\n")
            print(content)            # Display original content

        # Show modification options to the user
        print("\n🔧 Choose how to modify the file content:")
        print("1. Convert to UPPERCASE")
        print("2. Convert to lowercase")
        print("3. Reverse text")
        print("4. Title Case")

        # Take user choice
        choice = input("\nEnter your choice (1-4): ")

        # Modify the content based on user choice
        modified_content = modify_content(content, choice)

        # Create a new filename for the modified file
        new_filename = "modified_" + filename

        # Write the modified content into the new file
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"\n✅ Modified content written to '{new_filename}'")

    # Handle possible errors
    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program when executed
if __name__ == "__main__":
    main()
