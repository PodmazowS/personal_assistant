# personal_assistant


Project Overview
Personal Assistant is a Python-based command-line application designed to help users manage personal contacts, notes, and upcoming birthdays.
This project was developed as part of a collaborative academic project at Neoversity.
The main goal of the application is to provide a simple and convenient tool for organizing personal information, with data validation, error handling, and automatic data persistence.
Main Features

Contact Management
Create, edit, and delete contacts.
Add and manage multiple phone numbers.
Store email addresses and physical addresses.
Add and display birthdays.
Search contacts by name, phone number, email, or address.
Rename existing contacts.
Display upcoming birthdays within a specified period.

Note Management
Create, edit, and delete personal notes.
Search notes by title, content, or tags.
Add and remove tags.
Sort notes by tags.
Display all saved notes.
Additional Features
Phone number, email, and birthday validation.
Automatic data saving and loading.
User-friendly error handling.
Smart command suggestions for mistyped commands.
Formatted terminal interface with tables and colored output.

Technologies
Python — Core programming language.
OOP — Object-oriented application architecture.
Rich — Terminal interface and formatted output.
Pickle — Data serialization and persistence.
Regex (re) — Input data validation.
Datetime — Date and birthday processing.
Difflib — Smart command suggestions.
UserDict — Management of object collections.
Git — Version control.
GitHub — Collaborative software development.
Trello — Task and project management.
Scrum — Agile team workflow.
Installation and Setup

1. Clone the repository
git clone https://github.com/PodmazowS/personal_assistant.git
cd personal_assistant

2. Create a virtual environment
Python 3.13 is recommended.
python3 -m venv .venv

Activate the virtual environment on macOS or Linux:
source .venv/bin/activate
On Windows (PowerShell):
.venv\Scripts\Activate.ps1
Available Commands
General Commands
Command	Description
hello	Greet the assistant
help	Display all available commands
exit	Save data and exit the application
close	Save data and close the application

Contact Commands
Command	Description
add <name> <phone>	Create a contact or add a phone number
change <name> <old> <new>	Update a phone number
remove-phone <name> <phone>	Remove a phone number
phone <name>	Display contact phone numbers
all	Display all contacts
search <query>	Search contacts
add-email <name> <email>	Add or update an email address
add-address <name> <address>	Add or update an address
add-birthday <name> <DD.MM.YYYY>	Set a birthday
show-birthday <name>	Display a contact's birthday
birthdays [days]	Display upcoming birthdays
rename <old_name> <new_name>	Rename a contact
delete <name>	Delete a contact

Note Commands
Command	Description
add-note <title> <text>	Create a new note
all-notes	Display all notes
edit-note <title> <new_text>	Edit an existing note
delete-note <title>	Delete a note
search-note <query>	Search notes
add-tag <title> <tag>	Add a tag to a note
remove-tag <title> <tag>	Remove a tag from a note
search-tag <tag>	Search notes by tag
sort-tags	Display notes sorted by tags

Usage Examples
Creating a Contact
add Alex 0671234567

add-email Alex alex@example.com

add-address Alex Kyiv Ukraine

add-birthday Alex 15.12.2000
Displaying All Contacts
all
Searching for a Contact
search Alex
Updating a Phone Number
change Alex 0671234567 0951234567
Checking Upcoming Birthdays
birthdays 30

By default, the birthdays command displays upcoming birthdays within the next 7 days.
Creating a Note
add-note Meeting Team meeting on Monday

add-tag Meeting work
Searching Notes by Tag
search-tag work
Editing a Note
edit-note Meeting Team meeting at 10 AM
Displaying All Notes
all-notes
Data Validation
The application implements input validation through dedicated classes to ensure data consistency and prevent invalid information from being stored.
Phone Validation
A phone number must contain exactly 10 digits.

Valid example: 0671234567

Invalid example: 12345
Email Validation
Email addresses are validated using regular expressions.

Valid example: alex@example.com

Invalid example: alexexample
Birthday Validation
Birthdays are entered in the DD.MM.YYYY format.

Valid example: 15.12.2000

The application checks whether the date exists and prevents users from entering future birthdays.

The birthday reminder functionality also supports configurable time periods and handles leap-year birthdays.
Data Storage
The application uses Python's pickle module to serialize and store contacts and notes locally.

Data is saved in the following file: assistant_data.pkl.

Saved information is automatically loaded when the application starts.

To save data and exit the application, use the exit or close command.

For security reasons, only trusted pickle files should be loaded.
Error Handling
The application implements centralized error handling to process invalid user input, missing contacts, incorrect arguments, and validation errors.

Exceptions and decorators help provide readable error messages and maintain application stability.
Smart Command Suggestions
The application uses Python's difflib module to identify similar commands when users enter an unknown or mistyped command.

For example, entering hlep may result in a suggestion to use help.

This feature improves usability and makes interaction with the application more convenient.


main.py — entry point, main application loop, and command routing
README.md — setup instructions, usage guide, and list of available commands
.gitignore — exclusion of virtual environments, cache, and local data files from Git

models/fields.py — base Field class inherited by all data fields

models/contacts.py — Name, Phone, Email, Address, Birthday, Record, and AddressBook classes (CRUD, search, validation, upcoming birthdays)

models/notes.py — Tag, Note, and Notebook classes (CRUD, search, and tag sorting)

cli/parser.py — user input parser splitting raw text into a command and arguments

cli/handlers.py — CLI command handler functions and console output formatting

cli/matcher.py — command suggestion logic for mistyped commands

services/storage.py — data persistence (saving and loading data to/from disk)

utils/exceptions.py — custom exceptions and @input_error decorator for CLI error handling

---

**all** command output:
<img width="1280" height="230" alt="telegram-cloud-photo-size-2-5208826746663280798-y" src="https://github.com/user-attachments/assets/8be01aa7-f475-48c4-9268-91aa08216e6b" />

**all-notes** command output:
<img width="1280" height="181" alt="telegram-cloud-photo-size-2-5208826746663280790-y" src="https://github.com/user-attachments/assets/723965f3-1c45-4121-8014-f1386a0e23a1" />

**help** command:
<img width="1280" height="760" alt="telegram-cloud-photo-size-2-5208826746663280791-y" src="https://github.com/user-attachments/assets/6d1f1eba-f61e-4be8-87d1-7cf1a2fdcf95" />

**matcher feature**:
<img width="1412" height="76" alt="telegram-cloud-document-2-5208826746203320558" src="https://github.com/user-attachments/assets/5f8cb3a6-6c0c-42e6-9b0e-aeb6c5da2c4c" />


