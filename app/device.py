DEVICES = []


def register_device(username, device_name):
    DEVICES.append({
        "username": username,
        "device": device_name
    })


def get_devices(username):
    return [
        d for d in DEVICES
        if d["username"] == username
    ]