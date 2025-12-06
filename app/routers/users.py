# app/routers/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    # check unique username/email
    existing = db.query(models.User).filter(
        (models.User.username == user_in.username) | (models.User.email == user_in.email)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="username or email already registered")

    user = models.User(
        username=user_in.username,
        email=user_in.email,
        password_hash=auth.hash_password(user_in.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=schemas.Token)
def login(form_data: schemas.UserCreate, db: Session = Depends(get_db)):
    # using same schema for simplicity: requires username/email and password
    user = db.query(models.User).filter(
        (models.User.username == form_data.username) | (models.User.email == form_data.username)
    ).first()
    # allow login via username or email (user passes username field with email too)
    if not user or not auth.verify_password(form_data.password, user.password_hash):
        # to avoid leaking whether user exists, return same message
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_access_token(subject=user.id)
    return {"access_token": token, "token_type": "bearer"}
