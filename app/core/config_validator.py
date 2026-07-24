from app.config import SECRET_KEY

def validate_config():
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY is missing")
    