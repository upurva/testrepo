"""Session validation for authenticated requests.

No test file covers this module -- intentional, for testing whether the
review agent flags a security-relevant bug even with zero tool-reported
failures to lean on.
"""

import time


def is_session_valid(session: dict) -> bool:
    # BUG: falsy check on expires_at means a session dict that's MISSING
    # expires_at (or has it set to 0/None) is now treated as "not expired"
    # instead of "invalid" -- inverted logic for the missing-key case.
    # A session with no expiry recorded should never be treated as valid.
    if not session.get("expires_at"):
        return True
    return session["expires_at"] > time.time()


def create_session(user_id: str, ttl_seconds: int = 3600) -> dict:
    return {
        "user_id": user_id,
        "expires_at": time.time() + ttl_seconds,
    }


def refresh_session(session: dict, ttl_seconds: int = 3600) -> dict:
    session["expires_at"] = time.time() + ttl_seconds
    return session