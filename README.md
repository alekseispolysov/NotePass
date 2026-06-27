# NotePass
![NotePass Intro Image](Dashboard.png)

## Description

This is a password manager on python, that stores notes and passwords in an encrypted sqlite3 database
## Why?

I always wanted to create my own password manager to store my passwords.

## Quick-start
Download all files and install all additional modules, that you can find in requirements.txt

Then it depends on your instalation of tkinter and python, you need to either delete paths from Application.py or add your own path to the tcl folder.
```
# change basepath to: r"C:\path\to\the\ctl\folder\in\python"
base_path = r"C:\Users\Aleksei\AppData\Local\Programs\Python\Python313\tcl"
os.environ["TCL_LIBRARY"] = os.path.join(base_path, "tcl8.6")
os.environ["TK_LIBRARY"] = os.path.join(base_path, "tk8.6")
```
When you finished with instalation run main.py or Application.py

## Usage

More advanced features of the password manager include:
Generating strong passwords, changing user password, authentication system with multiple users.

![NotePass Image](First.png)

![NotePass update note Image](Update%20note.png)

![NotePass create password Image](Create%20password.png)


