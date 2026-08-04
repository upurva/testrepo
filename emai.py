"""Email notification helpers -- new file added in this PR.

Contains a validate_email that duplicates an existing (and stricter)
validator already in users/validators.py -- a good search_codebase test.
"""

import re


def validate_email(address: str) -> bool:
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, address) is not None


def send_notification(address: str, subject: str, body: str) -> bool:
    if not validate_email(address):
        return False
    # placeholder -- actual send integration omitted for this test repo
    print(f"[email] to={address} subject={subject!r}")
    return True