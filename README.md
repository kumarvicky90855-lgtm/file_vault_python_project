# FileVault CLI - Python File Handling Manager

A simple Python project that performs file handling operations from the
terminal, with a Streamlit web UI.

## Objective
To understand and practice file handling in Python by building a menu
based file manager.

## Features
- Create a new file and write content in it
- Read the content of a file
- Update a file: rename, overwrite, or append data
- Delete a file (with confirmation)
- List all files and folders (with subfolders)
- Streamlit web UI (app.py) with sidebar menu, dropdowns and delete confirmation

## Technologies Used
- Python 3
- Streamlit
- pathlib module
- os module

## Concepts Covered
- File modes: w, r, a
- with open() context manager
- try-except error handling
- Functions and menu driven programs

## Project Structure
- main.py : CLI version
- app.py : Streamlit UI version
- requirements.txt : Dependencies

## How to Run

**1. Clone the repo**

```bash
git clone https://github.com/kumarvicky90855-lgtm/filevault-cli.git
cd filevault-cli
```

**2. Install dependency**

```bash
pip install -r requirements.txt
```

**3. Run the CLI version**

```bash
python main.py
```

**4. Run the Streamlit UI**

```bash
streamlit run app.py
```

## Sample Output

```
Please tell your response :- 1
Please tell your file name :- notes.txt
What you want to write in this file :- Hello
FILE CREATED SUCCESSFULLY
```

## Future Improvements
- Copy / move file options
- Better input validation
- Folder create and delete options

## Screenshots
![FileVault UI](screenshots/file_vault_python.png)

## Author
Vicky Kumar | [GitHub](https://github.com/kumarvicky90855-lgtm) | [LinkedIn](linkedin.com/in/vicky-kumar-23348231b)