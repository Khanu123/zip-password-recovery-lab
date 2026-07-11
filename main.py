import argparse
import zipfile
from pathlib import Path


def try_password(zip_file, password, extract_to):
    try:
        zip_file.extractall(path=extract_to, pwd=password.encode("utf-8"))
        return True
    except RuntimeError:
        return False
    except zipfile.BadZipFile as exc:
        raise ValueError("The provided file is not a valid ZIP archive.") from exc


def load_passwords(wordlist_path):
    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            password = line.strip()
            if password:
                yield password


def recover_password(zip_path, wordlist_path, extract_to="."):
    with zipfile.ZipFile(zip_path) as zip_file:
        for attempt_count, password in enumerate(load_passwords(wordlist_path), start=1):
            if try_password(zip_file, password, extract_to):
                return password, attempt_count
    return None, attempt_count if "attempt_count" in locals() else 0


def main():
    parser = argparse.ArgumentParser(
        description="Educational ZIP password recovery lab for owned test files."
    )
    parser.add_argument("--zip", default="test.zip", help="Path to the test ZIP file")
    parser.add_argument(
        "--wordlist", default="passlist.txt", help="Path to the candidate password list"
    )
    parser.add_argument(
        "--extract-to", default=".", help="Directory to extract files after recovery"
    )
    args = parser.parse_args()

    zip_path = Path(args.zip)
    wordlist_path = Path(args.wordlist)
    if not zip_path.exists():
        raise SystemExit(f"ZIP file not found: {zip_path}")
    if not wordlist_path.exists():
        raise SystemExit(f"Wordlist not found: {wordlist_path}")

    password, attempts = recover_password(zip_path, wordlist_path, args.extract_to)
    if password:
        print(f"Password found after {attempts} attempts: {password}")
    else:
        print(f"Password not found after {attempts} attempts.")


if __name__ == "__main__":
    main()
