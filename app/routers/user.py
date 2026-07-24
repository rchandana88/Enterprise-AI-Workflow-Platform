from app.otp import generate_otp, verify_otp
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.device import register_device, get_devices
from app.database import SessionLocal
from app.models.user import User
from app.schemas.user_schema import UserCreate
from app.session_tracker import create_session, get_sessions, logout
from app.login_history import add_login, get_login_history
from app.security import SECURITY_POLICIES
from app.auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    SECRET_KEY,
    ALGORITHM
)

from app.dependencies import require_role

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- Register ----------------

@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    existing_user = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User Registered Successfully"
    }


# ---------------- Login ----------------

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.username == form_data.username
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid Username"
        )

    if not verify_password(
        form_data.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    access_token = create_access_token({
        "sub": db_user.username,
        "role": db_user.role
    })
    create_session(db_user.username)
    add_login(db_user.username)
    refresh_token = create_refresh_token({
        "sub": db_user.username,
        "role": db_user.role
    })

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


# ---------------- Refresh Token ----------------

@router.post("/refresh")
def refresh(token: str):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=401,
                detail="Invalid Refresh Token"
            )

        new_access = create_access_token({
            "sub": payload["sub"],
            "role": payload.get("role")
        })

        return {
            "access_token": new_access,
            "token_type": "bearer"
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )


# ---------------- Get Users ----------------

@router.get("/")
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(require_role(["Admin", "Manager"]))
):
    return db.query(User).all()



@router.post("/send-otp")
def send_otp(username: str):

    otp = generate_otp(username)

    return {
        "message": "OTP Generated Successfully",
        "otp": otp
    }


@router.post("/verify-otp")
def verify_user_otp(username: str, otp: str):

    if verify_otp(username, otp):
        return {
            "message": "OTP Verified Successfully"
        }

    raise HTTPException(
        status_code=400,
        detail="Invalid OTP"
    )

@router.post("/devices")
def add_device(
    username: str,
    device_name: str
):

    register_device(username, device_name)

    return {
        "message": "Device Registered Successfully"
    }

@router.get("/devices/{username}")
def list_devices(username: str):

    return get_devices(username)

@router.get("/sessions")
def sessions():
    return get_sessions()

@router.post("/logout")
def user_logout(username: str):

    logout(username)

    return {
        "message": "Logged Out Successfully"
    }

@router.get("/login-history")
def login_history():
    return get_login_history()


@router.get("/security-policies")
def security_policies():
    return SECURITY_POLICIES