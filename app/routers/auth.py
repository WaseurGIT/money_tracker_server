from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas
from ..security import hash_password, verify_password
from fastapi import Cookie
from ..security import verify_access_token
from fastapi import APIRouter, Depends, HTTPException, Response
from ..security import create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


# registration endpoint
@router.post("/register", response_model=schemas.UserResponse)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_email = (
        db.query(models.User).filter(models.User.email == user.email).first()
    )
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = hash_password(user.password)

    new_user = models.User(
        username=user.username, email=user.email, hashed_password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# login endpoint
@router.post("/login")
def login_user(
    user: schemas.UserLogin, response: Response, db: Session = Depends(get_db)
):
    existing_user = (
        db.query(models.User).filter(models.User.email == user.email).first()
    )

    if not existing_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    is_password_correct = verify_password(user.password, existing_user.hashed_password)

    if not is_password_correct:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Create JWT
    access_token = create_access_token({"sub": str(existing_user.id)})

    # Store JWT in HttpOnly cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,  # True in production with HTTPS
        samesite="lax",
        max_age=30 * 60,
    )

    return {
        "message": "Login successful",
        "user": {
            "id": str(existing_user.id),
            "username": existing_user.username,
            "email": existing_user.email,
        },
    }


@router.post("/logout")
def logout_user(response: Response):
    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=False,
        samesite="lax",
    )
    return {"message": "Logout successful"}


def get_current_user(access_token: str = Cookie(None), db: Session = Depends(get_db)):
    if not access_token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    user_id = verify_access_token(access_token)

    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


@router.post("/logout")
def logout_user(response: Response):
    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=False,  # True in production with HTTPS
        samesite="lax",
    )

    return {"message": "Logged out successfully"}

@router.get("/me")
def get_me(current_user: models.User = Depends(get_current_user)):
    return {
        "id": str(current_user.id),
        "username": current_user.username,
        "email": current_user.email
    }