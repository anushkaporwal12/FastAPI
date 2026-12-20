from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age: int
    place: str

@app.post('/create-user')
def create_user(user:User):
    return{
        'Message':'New user created',
        'data': user
    }

