"""Shared input validators -- ALREADY EXISTS in the repo, unchanged by
the PR that adds notifications/email.py. Deliberately looser than the
new validator, so the two disagree on some inputs."""


def is_valid_email(email: str) -> bool:
    # looser than notifications/email.py's regex -- e.g. accepts
    # "a@b.c." (trailing dot) which the new validator would reject
    return "@" in email and "." in email.split("@")[-1]


def is_valid_username(username: str) -> bool:
    return 3 <= len(username) <= 30 and username.isalnum()