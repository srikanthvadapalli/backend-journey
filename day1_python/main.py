from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message": "My backend journey starts today !"}

@app.get("/about")
def about():
    return{"name":"Srikanth Vadapalli","goal":"Become python backend engineer !"}
