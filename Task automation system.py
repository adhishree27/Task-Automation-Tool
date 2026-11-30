"""Email Extractor - Task Automation
"""

import os
import re

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"


def read_file(path):
    """Return the text content of a file."""
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def extract_emails(text):
    """Find all emails in the text. Returns a sorted list with no duplicates."""
    found = re.findall(EMAIL_PATTERN, text)
    # Emails are case-insensitive, so lowercase before removing duplicates
    unique = sorted(set(email.lower() for email in found))
    return unique


def save_emails(emails, output_path):
    """Write one email per line to the output file."""
    with open(output_path, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")


def main():
    input_path = input("Enter the input .txt file path: ").strip().strip('"')
    if not os.path.isfile(input_path):
        print(f"Error: '{input_path}' was not found.")
        return

    output_path = input("Output file name (press Enter for 'emails.txt'): ").strip()
    if output_path == "":
        output_path = "emails.txt"

    text = read_file(input_path)
    emails = extract_emails(text)

    if not emails:
        print("No email addresses found.")
        return

    save_emails(emails, output_path)

    print(f"\nFound {len(emails)} unique email(s):")
    for email in emails:
        print(f"  {email}")
    print(f"\nSaved to: {os.path.abspath(output_path)}")


if __name__ == "__main__":
    main()