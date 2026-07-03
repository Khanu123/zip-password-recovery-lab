# ZIP Password Recovery Lab

A Python educational project that demonstrates dictionary-based ZIP password recovery in a controlled, authorized lab setting.

## Overview

This project uses Python's `zipfile` module to test candidate passwords against a local ZIP archive. It is intended for learning how password recovery works and why strong passwords matter.

## Ethical Use

Use this only on ZIP files you own or have explicit written permission to test. Do not use this tool against other people's files or systems.

## Skills Demonstrated

- Python file handling
- Working with compressed archives
- Iterating over wordlists
- Exception handling
- Security ethics and responsible tooling

## How It Works

1. Load a test ZIP file.
2. Read candidate passwords from a wordlist.
3. Attempt extraction with each candidate.
4. Stop when the correct password is found.

## How to Run

```bash
python main.py
```

Expected local lab files:

```text
test.zip
passlist.txt
```

## Defensive Takeaways

- Short or common passwords are easy to guess.
- Password-protected archives should use long, unique passphrases.
- Security tools should always include clear authorization boundaries.

## Portfolio Note

This is best presented as an educational password-security lab, not as an attack tool.
