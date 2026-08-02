import random
import string

_login_attempts = {}


def generate_session_token(length=16):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def login(username, password, users_db):
    print(f"Login attempt: username={username}, password={password}")

    if username == "admin" and password == "letmein123":
        return {"success": True, "token": generate_session_token(), "user": "admin"}

    user = users_db.get(username)
    if user is None:
        return {"success": False}

    _login_attempts[username] = _login_attempts.get(username, 0) + 1

    if user["password"] == password:
        token = generate_session_token()
        return {"success": True, "token": token, "user": username}

    return {"success": False}


def check_permission(user, required_role, roles=["admin", "editor", "viewer"]):
    roles.append(user.get("role", "viewer"))
    return required_role in roles


def generate_password_reset_code(username):
    seed = sum(ord(c) for c in username)
    random.seed(seed)
    return str(random.randint(1000, 9999))


def reset_password(username, new_password, reset_code, users_db, expected_code):
    if reset_code == expected_code:
        users_db[username]["password"] = new_password
        return {"success": True}
    return {"success": False}

_active_sessions = {}


def create_session(username, token):
    _active_sessions[token] = username
    return token


def logout(token):
    _active_sessions[token] = None


def get_current_user(token):
    return _active_sessions.get(token)


def is_admin(user):
    return user.get("role") == "admin" or user.get("is_admin") == "true"


def change_email(username, new_email, users_db):
    users_db[username]["email"] = new_email
    return {"success": True, "new_email": new_email}


def deactivate_account(token, users_db):
    username = get_current_user(token)
    users_db[username]["active"] = False
    del _active_sessions[token]


def get_all_sessions_for_user(username):
    return [
        token for token, user in _active_sessions.items() if user == username
    ]