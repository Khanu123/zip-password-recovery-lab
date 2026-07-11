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
python main.py --zip test.zip --wordlist passlist.txt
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

## Employer Review

| Area | Evidence |
| --- | --- |
| Role relevance | Password Security / Security Awareness / Python Fundamentals |
| Main security lesson | Weak archive passwords can be guessed quickly with common wordlists |
| Defensive value | Demonstrates file handling, wordlist iteration, exception handling, and ethical boundaries |
| Safe scope | Local lab files only; never use against files without explicit permission |

## Professional Reframe

- Keep this repo clearly labelled as a password-strength education lab.
- Use only toy ZIP files created for the project.
- Avoid including large real-world wordlists.
- Add notes explaining why long unique passphrases are safer.
- Add timing output to show how password length and complexity affect guessing.

## Current Code Improvements

- Added command-line options for ZIP path, wordlist path, and extraction directory.
- Replaced broad exception handling with specific ZIP/password failure handling.
- Added a small test for wordlist loading.

## Testing

```bash
python -m unittest discover -v
```

## Interview Talking Points

- Why dictionary attacks work against weak passwords.
- Why password recovery tools require strict authorization.
- How this project led into stronger defensive projects around IAM and security hygiene.
