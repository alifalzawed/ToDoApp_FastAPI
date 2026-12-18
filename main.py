from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from models import Todos, Users
from typing import Annotated, Optional
from db import engine, SessionLocal, Base
from fastapi.responses import JSONResponse
from router import auth, admin
from router.auth import get_current_user

app = FastAPI()

class Todo(BaseModel):
    id : int
    title : str
    description : str = Field(max_length=100)
    priority : int = Field(gt=0, lt=6)
    completed : bool

class TodoUpdate(BaseModel):
    title : Optional[str] = Field(default=None)
    description : Optional[str] = Field(default=None, max_length=100)
    priority : Optional[int] = Field(default=None, gt=0, lt=6)
    completed : Optional[bool] = Field(default=None)

Base.metadata.create_all(bind=engine)
app.include_router(auth.router)
app.include_router(admin.router)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@app.get('/all')
def read_todos(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail="Please Login")
    return db.query(Todos).filter(Todos.owner_id == user.get('id')).all()

@app.get('/todo/{todo_id}')
def read_one_todo(user: user_dependency, db: db_dependency, todo_id: int):
    if user is None:
        raise HTTPException(status_code=401, detail="Please Login")
    todo = db.query(Todos).filter(Todos.owner_id == user.get('id')).filter(Todos.id == todo_id).first()
    if todo:
        return todo
    else:
        raise HTTPException(status_code=404, detail="Incorrect ID")

@app.post('/create')
def create_todo(user: user_dependency, db: db_dependency, new_todo: Todo):
    if user is None:
        raise HTTPException(status_code=401, detail="Please Login")
    new = Todos(**new_todo.model_dump(), owner_id = user.get('id'))
    db.add(new)
    db.commit()
    return JSONResponse(status_code=201, content={'message': 'ToDo Added Successfully'})

@app.put('/update/{todo_id}')
def update_todo(user: user_dependency, db: db_dependency, todo_id: int, update_todo: TodoUpdate):
    if user is None:
        raise HTTPException(status_code=401, detail="Please Login")
    todo = db.query(Todos).filter(Todos.owner_id == user.get('id')).filter(Todos.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail='todo is not found')
    update_data = update_todo.model_dump(exclude_unset=True)
    for key, val in update_data.items():
        setattr(todo, key, val)

    db.commit()
    return JSONResponse(status_code=200, content={'message':'ToDo Updated Successfully'})

@app.delete('/delete/{todo_id}')
def delete_todo(user: user_dependency, db: db_dependency, todo_id:int):
    if user is None:
        raise HTTPException(status_code=401, detail="Please Login")
    todo = db.query(Todos).filter(Todos.owner_id == user.get('id')).filter(Todos.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail='todo is not found')
    db.query(Todos).filter(Todos.owner_id == user.get('id')).filter(Todos.id == todo_id).delete()
    db.commit()
    return JSONResponse(status_code=204)

@app.get('/user')
def view_user(user: user_dependency, db: db_dependency):
    # if user is None:
    #     raise HTTPException(status_code=403, detail="Please Login")
    all_user_data = db.query(Users).filter(Users.id == user.get('id')).all()
    return all_user_data

# @app.get('/user')
# def view_user(user: user_dependency, db: db_dependency):
#     single_user = db.query(Users).filter(Users.id == user.get('id')).all()
#     if single_user is None:
#         raise HTTPException(status_code=401, detail="Please Login")
#     return single_user