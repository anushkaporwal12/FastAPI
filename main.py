from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():      #def is function
    return {"message":"Hello from FastAPI"}