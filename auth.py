import random
import string


def generate_session_token(length=16):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def login(username, password, users_db):
    user = users_db.get(username)
    if user is None:
        return {"success": False}

    if user["password"] == password:
        token = generate_session_token()
        return {"success": True, "token": token, "user": username}

    return {"success": False}


def check_permission(user, required_role, roles=["admin", "editor", "viewer"]):
    roles.append(user.get("role", "viewer"))
    return required_role in roles