from fastapi import FastAPI

app = FastAPI()

#home route
@app.get("/")
def home():      #def is function
    return {"message":"Hello from FastAPI"}

#about route
@app.get("/about")
def about():      #def is function
    return {"message":"This is about"}

#user route
@app.get("/user")
def user():      #def is function
    return {
        "users":["anushka", "kanishka","geetika","kritika"]     }