from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
import models
from models import Todos
from typing import Annotated
from database import engine, SessionLocal
from fastapi.responses import JSONResponse
from typing import Optional
from router import auth

app = FastAPI()

#For create make Pydantic basemodel and OBJ
class Todo(BaseModel):
        id : int
        title : str
        description : str = Field(max_length=100)
        priority : int = Field(gt=0, lt=6)
        completed : bool


class Todoupdate(BaseModel): #For edit spechific kichu 
        # id : Optional[int]
        title : Optional[int] = Field(default=None)
        description : Optional[str] = Field(default=None, max_length=100)
        priority : Optional[int] = Field(default=None,gt=0, lt=6)
        completed : Optional[bool] = Field(default=None)



models.Base.metadata.create_all(bind=engine)#database connect
app.include_router(auth.router) #Authentication connect 



def get_db():
    db = SessionLocal()
    try:
        yield db   #database nea kaj korar por jatea ses of kora jai ai jonno for security
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

@app.get('/') #for Read all the database just(read)
def read_todos(db :db_dependency):
    return db.query(Todos).all()



#show specific data(read)
@app.get('/specific/{todo_id}')
def Show_single(db: db_dependency, todo_id:int):
    specific_todo = db.query(Todos).filter(Todos.id ==todo_id).first()

    if specific_todo is not None:
        return specific_todo
    else:
        raise HTTPException(status_code=404, detail='Data Not Found')


#akhon data making or creating on the dataBase(create)
@app.post('/create/')
def create_todos(db: db_dependency, new_todo : Todo):
     todo_model = Todos(**new_todo.model_dump())
     db.add(todo_model)
     db.commit()

     return JSONResponse(status_code=201, content={'message': 'Data added Successfully'})



#Update the data(update)
@app.put("/edit/{todo_id}")
def update_todos(db: db_dependency, todo_id: int, update_todo: Todoupdate):
  todo = db.query(Todos).filter(Todos.id == todo_id).first()
  if todo is None:
    raise HTTPException(status_code=404, detail="To do not found")

  update_data = update_todo.model_dump(exclude_unset=True)

  for key, value in update_data.items():
    setattr(todo, key, value)

  db.commit()
  db.refresh(todo)
  return JSONResponse(
      status_code=200, content={"message": "To do updated successfully"}
  )



#Delect somthing(Delete)

@app.delete('/delete/{todos_id}')
def delete_todos(db: db_dependency, todo_id: int):
    todo = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="To do not found")

    db.query(Todos).filter(Todos.id == todo_id).delete()

    db.commit()
    return JSONResponse(status_code=201, content={'message': 'Data added Successfully'})


#----------------------------------------------------------------------------------------------------------------------------------
# Authentication 
