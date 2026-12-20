from fastapi import FastAPI

app = FastAPI()

#user route
@app.get("/users/{user_id}")
def get_users(user_id:int):     
    return {"user id" : user_id}


#query parameter 
#/product?price=100

@app.get('/users')
def get_user(name: str = None):
    return{'Name': name}

@app.get('/products')
def get_product(limit: int = 10):
    return {"limit": limit}

@app.get('/search/items')
def get_items(name : str = None, price: int = 0):
    return{
        'Name' : name,
        'Price' : price
    }
     