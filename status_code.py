from fastapi import FastAPI, status , HTTPException
from pydantic import BaseModel

app = FastAPI()

users = []

class User(BaseModel):
    name: str
    age: int
    id: int

@app.post('/users', status_code= status.HTTP_201_CREATED)
def create_user(user:User):
    users.append(user)
    return{
        'message': 'user updated',
        'data' : user
    }

@app.get('/user/{user_id}')
def create(user_id:int):
    if user_id !=1:
        raise HTTPException(
            status_code = 404,
            detail = 'User not found'
        )
    return{
            'message': 'user found'
        }
