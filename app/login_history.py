from datetime import datetime

LOGIN_HISTORY = []


def add_login(username):
    LOGIN_HISTORY.append({
        "username": username,
        "time": str(datetime.now())
    })


def get_login_history():
    return LOGIN_HISTORY