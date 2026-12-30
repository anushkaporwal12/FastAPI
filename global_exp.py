from fastapi import FastAPI , HTTPException, Request
from fastapi.responses import JSONResponse


app = FastAPI()

#custom error handling

class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name = name

#routes for custom error handling

@app.exception_handler(UserNotFoundException)
def user_not_found_exception_handler(request:Request, exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            'status': 'error',
            'message': f'User with name {exc.name} not found'
        }
    )
 
@app.get('/user/{name}')
def get_user(name:str):
    if name != 'anushka':
        raise UserNotFoundException(name=name)
    return{
        'message': 'user found'
    }