import os
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="FileVault CLI - Streamlit UI", page_icon="📁", layout="centered")

PROTECTED = {"app.py", "main.py"}   # in files ko delete/rename nahi karenge


def list_items():
    """Current folder + subfolders ki sab files/folders ki list"""
    return [str(i) for i in Path("").rglob("*") if ".git" not in i.parts and "__pycache__" not in i.parts]


def list_files():
    return [i for i in list_items() if Path(i).is_file()]


st.title("📁 FileVault - File Manager")
st.caption("Create | Read | Update | Delete files using Python (pathlib + os) with Streamlit UI")

menu = st.sidebar.radio("Menu", ["📋 List Files", "➕ Create File", "📖 Read File",
                                 "✏️ Update File", "🗑️ Delete File"])
st.sidebar.info("Project: FileVault CLI\nBuilt with Python & Streamlit")

# ---------------- LIST ----------------
if menu == "📋 List Files":
    st.subheader("All files and folders")
    items = list_items()
    if items:
        for n, item in enumerate(items, 1):
            st.write(f"{n} : {item}")
    else:
        st.warning("Folder khali hai")

# ---------------- CREATE ----------------
elif menu == "➕ Create File":
    st.subheader("Create a new file")
    name = st.text_input("File name (example: notes.txt)")
    data = st.text_area("What you want to write in this file")
    if st.button("Create File"):
        try:
            if not name.strip():
                st.error("File name likho")
            else:
                p = Path(name.strip())
                if not p.exists():
                    with open(p, "w") as fs:
                        fs.write(data)
                    st.success("FILE CREATED SUCCESSFULLY")
                else:
                    st.warning("this file already exist")
        except Exception as err:
            st.error(f"An error occured as {err}")

# ---------------- READ ----------------
elif menu == "📖 Read File":
    st.subheader("Read a file")
    files = list_files()
    if not files:
        st.warning("Koi file nahi mili")
    else:
        name = st.selectbox("Which file you want to read", files)
        if st.button("Read File"):
            try:
                p = Path(name)
                if p.exists() and p.is_file():
                    with open(p, "r") as fs:
                        st.code(fs.read() or "(file empty hai)")
                    st.success("Read successfully")
                else:
                    st.error("the file doesnot exist")
            except Exception as err:
                st.error(f"An error occured as {err}")

# ---------------- UPDATE ----------------
elif menu == "✏️ Update File":
    st.subheader("Update a file")
    files = [f for f in list_files() if f not in PROTECTED]
    if not files:
        st.warning("Koi file nahi mili")
    else:
        name = st.selectbox("Which file you want to update", files)
        choice = st.radio("Choose operation", ["Rename file", "Overwrite data", "Append data"])
        p = Path(name)
        try:
            if choice == "Rename file":
                new_name = st.text_input("New file name")
                if st.button("Rename"):
                    if new_name.strip():
                        p.rename(Path(new_name.strip()))
                        st.success("File renamed successfully")
                    else:
                        st.error("New name likho")
            elif choice == "Overwrite data":
                data = st.text_area("New data (purana data mit jayega)")
                if st.button("Overwrite"):
                    with open(p, "w") as fs:
                        fs.write(data)
                    st.success("Data overwritten successfully")
            else:
                data = st.text_area("Data to append")
                if st.button("Append"):
                    with open(p, "a") as fs:
                        fs.write(" " + data)
                    st.success("Data appended successfully")
        except Exception as err:
            st.error(f"An error occured as {err}")

# ---------------- DELETE ----------------
elif menu == "🗑️ Delete File":
    st.subheader("Delete a file")
    files = [f for f in list_files() if f not in PROTECTED]
    if not files:
        st.warning("Koi file nahi mili")
    else:
        name = st.selectbox("Which file you want to delete", files)
        sure = st.checkbox("Haan, mujhe pata hai ye permanently delete hogi")
        if st.button("Delete File", type="primary"):
            try:
                p = Path(name)
                if not sure:
                    st.error("Pehle checkbox tick karo")
                elif p.exists() and p.is_file():
                    os.remove(p)
                    st.success("File removed successfully")
                    st.rerun()
                else:
                    st.error("No such file exist")
            except Exception as err:
                st.error(f"An error occured as {err}")