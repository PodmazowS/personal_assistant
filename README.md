# Personal Assistant

## Project Overview

Personal Assistant is a Python-based command-line application designed to help users manage personal contacts, notes, and upcoming birthdays. This project was developed as part of a collaborative academic project at Neoversity.

The main goal of the application is to provide a simple and convenient tool for organizing personal information, with data validation, centralized error handling, and automatic data persistence.

## Main Features

### Contact Management
- Create, edit, and delete contacts.
- Add and manage multiple phone numbers per contact.
- Store email addresses and physical addresses.
- Add and display birthdays.
- Search contacts by name, phone number, email, address, or birthday.
- Rename existing contacts.
- Display upcoming birthdays within a specified period.

### Note Management
- Create, edit, and delete personal notes.
- Search notes by title, content, or tags.
- Add and remove tags.
- Sort notes by tags.
- Display all saved notes.

### Additional Features
- Phone number, email, address, and birthday validation.
- Automatic data saving and loading between sessions.
- User-friendly error handling.
- Smart command suggestions for mistyped commands.
- Formatted terminal interface with tables and colored output.

## Technologies

- **Python 3.10+** (Python 3.13 recommended) — Core programming language.
- **OOP** — Object-oriented application architecture.
- **Rich** — Terminal interface and formatted table output.
- **Pickle** — Data serialization and persistence.
- **Regex (`re`)** — Input data validation.
- **Datetime** — Date and birthday processing.
- **Difflib** — Smart command suggestions.
- **UserDict** — Management of object collections.
- **Git & GitHub** — Version control and collaborative software development.
- **Trello** — Task and project management.
- **Scrum** — Agile team workflow.

## Installation and Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/PodmazowS/personal_assistant.git](https://github.com/PodmazowS/personal_assistant.git)
   cd personal_assistant
   ```

2. **Create a virtual environment:**
   Python 3.13 is recommended.
   ```bash
   python3 -m venv .venv
   ```

3. **Activate the virtual environment:**
   - On macOS or Linux:
     ```bash
     source .venv/bin/activate
     ```
   - On Windows (PowerShell):
     ```powershell
     .venv\Scripts\Activate.ps1
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   python main.py
   ```

## Available Commands

### General Commands

| Command | Description |
| :--- | :--- |
| `hello` | Greet the assistant |
| `help` | Display all available commands |
| `exit` | Save data and exit the application |
| `close` | Save data and close the application |

### Contact Commands

| Command | Description |
| :--- | :--- |
| `add <name> <phone>` | Create a contact or add a phone number |
| `change <name> <old> <new>` | Update a phone number |
| `remove-phone <name> <phone>` | Remove a phone number |
| `phone <name>` | Display contact phone numbers |
| `all` | Display all contacts |
| `search <query>` | Search contacts by name, phone, email, address, or birthday |
| `add-email <name> <email>` | Add or update an email address |
| `add-address <name> <address>` | Add or update an address |
| `add-birthday <name> <DD.MM.YYYY>` | Set a birthday |
| `show-birthday <name>` | Display a contact's birthday |
| `birthdays [days]` | Display upcoming birthdays (default: 7 days) |
| `rename <old_name> <new_name>` | Rename a contact |
| `delete <name>` | Delete a contact |

### Note Commands

| Command | Description |
| :--- | :--- |
| `add-note <title> <text>` | Create a new note |
| `all-notes` | Display all notes |
| `edit-note <title> <new_text>` | Edit an existing note |
| `delete-note <title>` | Delete a note |
| `search-note <query>` | Search notes by title, text, or tag |
| `add-tag <title> <tag>` | Add a tag to a note |
| `remove-tag <title> <tag>` | Remove a tag from a note |
| `search-tag <tag>` | Search notes by tag |
| `sort-tags` | Display notes sorted by tags |

## Usage Examples

### Creating and Updating a Contact
```text
add Alex 0671234567
add-email Alex alex@example.com
add-address Alex Kyiv Ukraine
add-birthday Alex 15.12.2000
```

### Viewing and Searching Contacts
```text
all
search Alex
change Alex 0671234567 0951234567
```

### Checking Upcoming Birthdays
```text
birthdays 30
```
*By default, running `birthdays` without arguments displays upcoming birthdays within the next 7 days.*

### Creating and Managing Notes
```text
add-note Meeting Team meeting on Monday
add-tag Meeting work
search-tag work
edit-note Meeting Team meeting at 10 AM
all-notes
```

### Exiting and Saving Data
```text
exit
```

## Data Validation

The application implements input validation through dedicated classes to ensure data consistency and prevent invalid information from being stored.

### Phone Validation
A phone number must contain exactly 10 digits.
- **Valid example:** `0671234567`
- **Invalid example:** `12345`

### Email Validation
Email addresses are validated using regular expressions.
- **Valid example:** `alex@example.com`
- **Invalid example:** `alexexample`

### Address Validation
Physical addresses must be non-empty strings.
- **Valid example:** `Kyiv, Khreshchatyk 1`

### Birthday Validation
Birthdays are entered in the `DD.MM.YYYY` format.
- **Valid example:** `15.12.2000`
- The application checks whether the date exists and prevents users from entering future birthdays.
- The birthday reminder functionality supports configurable time periods and handles leap-year birthdays (`29.02`).

## Data Storage

The application uses Python's `pickle` module to serialize and store contacts and notes automatically in the user's home directory (`Path.home()`):

```text
~/assistant_data.pkl
```

- Saved information is automatically loaded when the application starts.
- To save data and exit the application, use the `exit` or `close` command.
- For security reasons, only trusted pickle files should be loaded.

## Error Handling

The application implements centralized error handling to process invalid user input, missing contacts, incorrect arguments, and validation errors. Custom exceptions and the `@input_error` decorator provide readable error messages and maintain application stability.

## Smart Command Suggestions

The application uses Python's `difflib` module to identify similar commands when users enter an unknown or mistyped command. For example, entering `hlep` suggests `help`, making interaction with the CLI smoother and more forgiving.

## Project Structure

- `main.py` — entry point, main application loop, and command routing
- `README.md` — setup instructions, usage guide, and list of available commands
- `requirements.txt` — project dependencies (`rich==15.0.0`)
- `.gitignore` — exclusion of virtual environments, IDE folders, cache, and local data files from Git
- `models/fields.py` — base `Field` class inherited by all data fields
- `models/contacts.py` — `Name`, `Phone`, `Email`, `Address`, `Birthday`, `Record`, and `AddressBook` classes (CRUD, search, validation, upcoming birthdays)
- `models/notes.py` — `Tag`, `Note`, and `Notebook` classes (CRUD, search, and tag sorting)
- `cli/parser.py` — user input parser splitting raw text into a command and arguments
- `cli/handlers.py` — CLI command handler functions and console output formatting
- `cli/output.py` — `rich` table builder and console output helpers
- `cli/matcher.py` — command suggestion logic for mistyped commands
- `services/storage.py` — data persistence (saving and loading data in `Path.home()`)
- `utils/exceptions.py` — `@input_error` decorator for centralized CLI error handling

---

## Screenshots

**`all` command output:**
<img width="1280" height="230" alt="telegram-cloud-photo-size-2-5208826746663280798-y" src="https://github.com/user-attachments/assets/8be01aa7-f475-48c4-9268-91aa08216e6b" />

**`all-notes` command output:**
<img width="1280" height="181" alt="telegram-cloud-photo-size-2-5208826746663280790-y" src="https://github.com/user-attachments/assets/723965f3-1c45-4121-8014-f1386a0e23a1" />

**`help` command:**
<img width="1280" height="760" alt="telegram-cloud-photo-size-2-5208826746663280791-y" src="https://github.com/user-attachments/assets/6d1f1eba-f61e-4be8-87d1-7cf1a2fdcf95" />

**`matcher` feature:**
<img width="1412" height="76" alt="telegram-cloud-document-2-5208826746203320558" src="https://github.com/user-attachments/assets/5f8cb3a6-6c0c-42e6-9b0e-aeb6c5da2c4c" />
