from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import  sessionmaker, declarative_base , Session

app = FastAPI()

database_url = 'sqlite:///./test.db'

#db connection

engine = create_engine(  #create engine is amethod that creates a connection to the database using the specified database URL. It returns an Engine object that can be used to interact with the database.
    database_url,
    connect_args = {'check_same_thread': False}  #check_same_thread is a parameter that is specific to SQLite databases. It determines whether the same thread can be used to access the database connection. Setting it to False allows multiple threads to access the database concurrently.

)
#op handdle
sessionLocal = sessionmaker( bind=engine)  #sessionmaker is a function that creates a new session factory. It twll DB to do operations

Base = declarative_base()  #declarative_base is a function that creates a base class for declarative models. It allows you to define your database models as Python classes.

#create model

class Todo(Base):
    __tablename__ = 'todos'  #__tablename__ is a special attribute that specifies the name of the database table associated with the model. In this case, the table name is 'todos'.

    id = Column(Integer, primary_key=True, index=True)  #id is a column in the todos table. It is of type Integer, serves as the primary key, and has an index for faster lookups.
    title = Column(String)  #title is another column in the todos table. It is of type String and also has an index for faster lookups.
    completed = Column(String)

Base.metadata.create_all(bind=engine)  #Base.metadata.create_all is a method that creates the database tables based on the defined models. It uses the engine to connect to the database and create the necessary tables if they don't already exist.

#common fuction to check if we getting the db session or not
def get_db():
    db = sessionLocal()
    try:
        yield db  #yield is used to return the database session as a generator. It allows the function to be used as a dependency in FastAPI routes.
    finally:
        db.close()  #db.close() is called in the finally block to ensure that the database session is closed after it is used, regardless of whether an exception occurred or not.  
#we can access this db at any API route by using Depends(get_db) in the route function parameters. 

@app.get('/')
def home(db: Session = Depends(get_db)):
    return{
        'message': "db connected successfully"
    }
