from fastapi import FastAPI,Depends
from pydantic import BaseModel
from fastapi import APIRouter
from models import Users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from typing import Annotated
from database import SessionLocal
from sqlalchemy.orm import Session


router = APIRouter()

bcrypt_contex = CryptContext(schemes=['bcrypt'], deprecated='auto') #password hash korar jonno


#For create make Pydantic basemodel and OBJ
class CreateUsers(BaseModel):
     email : str
     username : str
     firstname : str
     lastname : str
     password : str
     role : str

def get_db():
    db = SessionLocal()
    try:
        yield db   #database nea kaj korar por jatea ses of kora jai ai jonno for security
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]



@router.post("/createuser")
def create_users(db: db_dependency, new_user: CreateUsers):
  User_model = Users(
      email=new_user.email,
      username=new_user.username,
      firstname=new_user.firstname,
      lastname=new_user.lastname,
      hash_password=bcrypt_contex.hash(new_user.password),  # hash korar jonno
      is_active=True,
      role=new_user.role,
  )
  db.add(User_model)
  db.commit()
  return JSONResponse(status_code=201, content={"message": "User added Successfully"})