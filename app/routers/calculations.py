# app/routers/calculations.py
from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/calculations", tags=["calculations"])

def get_current_user_id(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")
    # header expected: "Bearer <token>"
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(status_code=401, detail="Invalid auth header")
    token = parts[1]
    sub = auth.decode_token(token)
    if not sub:
        raise HTTPException(status_code=401, detail="Invalid token")
    try:
        return int(sub)
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid token subject")

@router.get("/", response_model=List[schemas.CalculationRead])
def browse_calculations(db: Session = Depends(get_db)):
    return db.query(models.Calculation).all()

@router.post("/", response_model=schemas.CalculationRead, status_code=status.HTTP_201_CREATED)
def create_calculation(calc_in: schemas.CalculationCreate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    # naive evaluation of expression is not performed here for safety; optionally run in sandbox
    calc = models.Calculation(title=calc_in.title, expression=calc_in.expression, owner_id=user_id)
    db.add(calc)
    db.commit()
    db.refresh(calc)
    return calc

@router.get("/{calc_id}", response_model=schemas.CalculationRead)
def read_calculation(calc_id: int, db: Session = Depends(get_db)):
    calc = db.query(models.Calculation).filter_by(id=calc_id).first()
    if not calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    return calc

@router.put("/{calc_id}", response_model=schemas.CalculationRead)
def update_calculation(calc_id: int, calc_in: schemas.CalculationCreate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    calc = db.query(models.Calculation).filter_by(id=calc_id).first()
    if not calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    # optionally restrict owner-only edits:
    if calc.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed to edit this calculation")
    calc.title = calc_in.title
    calc.expression = calc_in.expression
    db.commit()
    db.refresh(calc)
    return calc

@router.delete("/{calc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_calculation(calc_id: int, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    calc = db.query(models.Calculation).filter_by(id=calc_id).first()
    if not calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    if calc.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this calculation")
    db.delete(calc)
    db.commit()
    return None
