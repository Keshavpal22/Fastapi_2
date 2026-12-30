from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message":"Welcome to FastApi"}

# About route
@app.get("/about")
def about():
    return {"message":"This is about FastApi"}


#  users
@app.get("/users/{user_id}")
def get_user(user_id:int):
    return {"user_id": user_id}