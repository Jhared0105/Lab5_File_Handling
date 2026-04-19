# Step 1: Import Path from pathlib
from pathlib import Path
# Step 2: Define a custom folder in your Documents directory
output_dir = Path.home() / "Documents" / "Dungca_Activity_5"
output_dir.mkdir(exist_ok=True)
# Step 3: Define the file path
file_path = output_dir / "Act5_example.txt"
# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, Welcome to Python Programming!\n")
    file.write("File saved safely with pathlib.\n")
    file.write("Python makes file handling easy!")
# Step 5: Confirm that the file is saved
print(f"File saved to: {file_path.resolve()}")
# Step 1: Read the entire file content if it exists
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
    print("File content:\n", content)
# Step 2: Read line-by-line
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        if "Python" in line:
            print(f"Line {line_number}: {line.strip()}")

with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        word_count = len(line.split())
        print(f"Line {line_number} has {word_count} words")
# Step 1: Open file in append mode
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\nThis line was added!")
# Step 2: Confirm that data was added
print("Data appended successfully.")

# Try It 1: Append multiple lines using a list
lines = ["\nLine A", "\nLine B", "\nLine C"]
with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(lines)
print("Multiple lines appended!")

# Try It 2: Ask user for input and append it
user_input = input("Type something to add to the file: ")
with open(file_path, "a", encoding="utf-8") as file:
    file.write("\n" + user_input)
print("Your text was added to the file!")
# Step 1: Import additional libraries
from datetime import datetime
import shutil
# Step 2: Define working directory
backup_dir = Path.home() / "Documents" / "Dungca_Activity_5"
backup_dir.mkdir(exist_ok=True)
# Step 3: Define a function to write a file with backup
def write_with_backup(filename: str, content: str):
    file_path = backup_dir / filename
    if file_path.exists():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = file_path.with_name(f"{file_path.stem}_Dungca_backup_{timestamp}{file_path.suffix}")
        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"File saved: {file_path.name}")
# Step 4: Define a function to read the file content
def read_file(filename: str):
    file_path = backup_dir / filename
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
    return content
# Step 5: Run demonstration
print("=== File Operations Demo ===")

print("\n1. Creating new file:")
write_with_backup("demo.txt", "Initial content")

print("\n2. Updating file (with backup):")
write_with_backup("demo.txt", "Updated content")

print("\n3. Reading file:")
print(read_file("demo.txt"))

print("\n4. Listing backups:")
for backup in backup_dir.glob("*backup*"):
    print("-", backup.name)
def list_backups(filename: str):
    name = Path(filename).stem
    print(f"\nAll backups for {filename}:")
    for backup in backup_dir.glob(f"{name}*backup*"):
        print("-", backup.name)
choice = input("\nDo you want to (o)verwrite or (a)ppend? ")
file_path = backup_dir / "demo.txt"

if choice == "o":
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("\nOverwritten content!")
    print("File overwritten!")
elif choice == "a":
    with open(file_path, "a", encoding="utf-8") as file:
        file.write("\nAppended content!")
    print("Content appended!")
else:
    print("Invalid choice.")

list_backups("demo.txt")
# Step 1: Import required modules
from pathlib import Path
from datetime import datetime
import shutil
# Step 2: Define your custom working directory in Documents
backup_dir = Path.home() / "Documents" / "Dungca_Activity_5"
backup_dir.mkdir(exist_ok=True)
# Step 3: Define the menu-driven file manager
def file_manager():
    file_name = input("Enter filename (e.g., notes.txt): ")
    file_path = backup_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. List all backup files")  # Try It #2
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        elif choice == "3":
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    print("\nFile Content:\n", f.read())
            else:
                print("File not found.")

        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_file = file_path.with_name(
                    f"{file_path.stem}_Dungca_backup_{timestamp}{file_path.suffix}"
                )
                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        elif choice == "5":  # Try It #2 - List all backups
            print("\nAll backup files:")
            for backup in backup_dir.glob("*backup*"):
                print("-", backup.name)

        elif choice == "6":
            print("Exiting the file manager.")
            break

        else:
            print("Invalid choice. Please try again.")

# Step 4: Run the menu-driven tool
if __name__ == "__main__":
    file_manager()