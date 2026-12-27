from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user = []

class User(BaseModel):
    name: str
    age: int
    password: str

class UserRespose(BaseModel):
    name: str
    age: int

@app.get('/users', response_model=UserRespose)
def get_user():
    return{
        'name': 'Anushka',
        'age': 25,
        'password': 12345
    }

    
    