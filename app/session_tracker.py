SESSIONS = []


def create_session(username):
    SESSIONS.append({
        "username": username,
        "status": "Active"
    })


def get_sessions():
    return SESSIONS


def logout(username):
    for session in SESSIONS:
        if session["username"] == username:
            session["status"] = "Logged Out"