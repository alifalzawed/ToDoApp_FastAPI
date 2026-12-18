from fastapi import FastAPI, APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from models import Users
from passlib.context import CryptContext
from db import SessionLocal
from typing import Annotated
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt
from datetime import timedelta, datetime, timezone
from router.auth import get_current_user
from models import Todos


router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get('/admin/all')
def read_todos_by_admin(user: user_dependency, db: db_dependency):
    if user is None or user.get('role') != 'admin':
        raise HTTPException(status_code=403, detail="You dont have the Authority")
    return db.query(Todos).all()

# @router.get('/admin/all')
# def read_all(user: user_dependency, db: db_dependency):
#     if user.get('role') != 'admin':
#         raise HTTPException(status_code=403, detail="Admin access required")
#     return db.query(Todos).all()


@router.delete('/admin/delete/{todo_id}')
def delete_todo_by_admin(user: user_dependency, db: db_dependency, todo_id:int):
    if user is None or user.get('role'):
        raise HTTPException(status_code=401, detail="You dont have the Authority")
    todo = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail='Enter the right Todo ID')
    db.query(Todos).filter(Todos.id == todo_id).delete()
    db.commit()
    return JSONResponse(status_code=204)