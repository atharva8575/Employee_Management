from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base,engine,get_db
from models import Employee
from schemas import Employeecreate
from routes import apiproject 
import os
from dotenv import load_dotenv


app=FastAPI()


load_dotenv()



# origin=[
#     "http://localhost:3000",
#     "http://127.0.0.1:8000",
#     "http://127.0.0.1:5500",
# ]

origin=os.getenv("origin")



app.add_middleware(
    CORSMiddleware,
    allow_origins=origin,
    allow_credentials=True,
    allow_methods=["GET","POST","PUT","DELETE"],
    allow_headers=["*"]
)

# table Create
Base.metadata.create_all(bind=engine)    

@app.get("/")
def home():
    """
    these route is made for checking wether our fast api is work well or not or it connect properly or not
    
    """
    return{
        "hi":"All work Ok"
    }

app.include_router(apiproject)




