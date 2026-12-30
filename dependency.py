from fastapi import FastAPI, Depends, HTTPException, Header

app = FastAPI()

#chechk if the token is valid or not

def verify_token(token: str = Header()):
    if token != 'mykey':
        raise HTTPException(
            status_code=401,
            detail='Invalid token'
        )
    return{
        'user':'Authorized user'
    }
#protected route that requires a valid token to access
@app.get('/secure-data')
def secure_data(user = Depends(verify_token)):
    return{
        'message': 'This is secure data',
        'user': user
    }


def common_logic():
    return 'common logic executed'

@app.get('/home')
def get_home(data = Depends(common_logic)):
    return{
        'data': data
    }

#data dependency injection: same user used into 2 diff routes

def get_current_user():
    return{
        'user': 'anushka'
    }

@app.get('/profile')
def profile(user = Depends(get_current_user)):
    return{
        'user': user
    }

@app.get('/dashboard')
def dashboard(user = Depends(get_current_user)):
    return{
        'user': user
    }
