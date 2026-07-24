import random

OTP_STORE = {}


def generate_otp(username: str):
    otp = str(random.randint(100000, 999999))
    OTP_STORE[username] = otp
    return otp


def verify_otp(username: str, otp: str):
    return OTP_STORE.get(username) == otp