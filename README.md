# CLI Password Manager

A command-line password manager that stores your passwords locally in an
encrypted file using Fernet encryption. Built for people who want to keep
their passwords on their own machine rather than trusting a large company's
password manager.

## Requirements

- Python 3.10.20
- `cryptography` package

## Installation

1. Clone the repository
   git clone https://github.com/yourusername/CLIPasswordManager.git

2. Install dependencies
   pip install cryptography

3. Optionally, add the script to your PATH and create an alias for your OS

## Usage

Add a password:
   python main.py add <application or website> <password>

Get a password:
   python main.py get <application or website>

List all saved sources (passwords are not shown):
   python main.py list

Delete a password:
   python main.py delete <application or website>

## Shebang Line

The shebang line is set to `#!/usr/bin/env python3` by default, which uses
your system Python. If you have the `cryptography` package installed in a
virtual environment, update the shebang line to point to your virtual
environment's Python executable instead.

## ⚠️ Important Security Warning

Never share or delete the generated `key.key` file. It is the only way to
decrypt your stored passwords. If it is lost or deleted, your passwords
cannot be recovered.