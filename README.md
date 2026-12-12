# Bank Management System

A command-line banking demo written in Python. It uses classes to represent accounts and stores account records in a CSV file.

## Features

- Create and delete accounts
- List and search accounts
- Deposit and withdraw money
- Save account changes to disk

## Requirements

- Python 3
- No third-party packages; the program uses Python's standard-library `csv` module

## Data file

Run the program from the repository directory. It expects a file named `bank account.csv` in the current working directory, with this comma-separated header:

```csv
account_no,name,balance
```

The repository does not currently include this data file. Create it with the header above before starting the program. Keep a backup of the file if you want to preserve account data.

## Run

```bash
python bank_management.py
```

Follow the numbered menu in the terminal and choose option 7 to exit.

## Project structure

- `bank_management.py` — menu, account operations, and CSV persistence
- `bank account.csv` — local account data file (created separately; not tracked here)

## Disclaimer

This is an educational example, not production banking software. It has no authentication, encryption, audit controls, or safeguards appropriate for real financial data. Do not use it to store real account information.