from pathlib import Path
import os


def list_files_and_folders():
    path = Path("")
    items = list(path.rglob("*"))
    for i, item in enumerate(items):
        print(f"{i + 1} : {item}")


def create_file():
    try:
        list_files_and_folders()
        name = input("Please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with open(p, "w") as fs:
                data = input("What you want to write in this file :- ")
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY")
        else:
            print("This file already exists")
    except Exception as err:
        print(f"An error occurred as {err}")


def read_file():
    try:
        list_files_and_folders()
        name = input("Which file you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, "r") as fs:
                data = fs.read()
                print(data)
            print("Read successfully")
        else:
            print("The file does not exist")
    except Exception as err:
        print(f"An error occurred as {err}")


def update_file():
    try:
        list_files_and_folders()
        name = input("Tell which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing the name of your file")
            print("Press 2 for overwriting the data of your file")
            print("Press 3 for appending some content in your file")

            res = int(input("Tell your response :- "))

            if res == 1:
                name2 = input("Tell your new file name :- ")
                p.rename(Path(name2))
                print("File renamed successfully")
            elif res == 2:
                with open(p, "w") as fs:
                    data = input("Tell what you want to write (old data will be removed) :- ")
                    fs.write(data)
                print("Data overwritten successfully")
            elif res == 3:
                with open(p, "a") as fs:
                    data = input("Tell what you want to append :- ")
                    fs.write(" " + data)
                print("Data appended successfully")
            else:
                print("Invalid choice")
        else:
            print("The file does not exist")
    except ValueError:
        print("Please enter a number only")
    except Exception as err:
        print(f"An error occurred as {err}")


def delete_file():
    try:
        list_files_and_folders()
        name = input("Which file you want to delete :- ")
        p = Path(name)

        if p.exists() and p.is_file():
            if input("Type y to confirm delete :- ").lower() == "y":
                os.remove(p)
                print("File removed successfully")
            else:
                print("Cancelled")
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An error occurred as {err}")


while True:
    print("\n1. Create  2. Read  3. Update  4. Delete  5. Exit")
    try:
        check = int(input("Please tell your response :- "))
    except ValueError:
        print("Please enter a number only")
        continue

    if check == 1:
        create_file()
    elif check == 2:
        read_file()
    elif check == 3:
        update_file()
    elif check == 4:
        delete_file()
    elif check == 5:
        print("Goodbye!")
        break
    else:
        print("Invalid choice")