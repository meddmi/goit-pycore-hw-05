# goit-pycore-hw-05

Python homework project with four small command-line exercises:

- memoized Fibonacci calculation with closures;
- extracting and summing floating-point numbers from text;
- parsing, counting, and filtering log files;
- a simple interactive contact assistant bot.

## Project files

- `task01.py` - creates a cached Fibonacci function using a closure and prints sample results.
- `task02.py` - extracts decimal numbers from text with a generator and sums them.
- `task03.py` - reads log records from a file, counts them by level, and can filter details by level.
- `task04.py` - runs an interactive assistant bot for storing and managing contacts.
- `requirements.txt` - project dependencies.

## Setup

Use Python 3.10+ and create a virtual environment before running the scripts.
The project depends on `colorama` for colored terminal output in tasks 3 and 4.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run tasks

Task 1:

```bash
python task01.py
python task02.py
python task03.py /path/to/log_file
python task03.py /path/to/log_file error
python task04.py
```

## Assistant bot commands

When running `task04.py`, use these commands in the interactive prompt:

```markdown
- `hello` - prints a greeting.
- `add <name> <phone>` - adds a new contact or updates an existing contact.
- `change <name> <phone>` - changes the phone number of an existing contact.
- `phone <name>` - shows the saved phone number.
- `all` - shows all saved contacts.
- `close` or `exit` - exits the bot.
```
