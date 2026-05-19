import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def home():
    return {"msg": "welcome to your login page"}

@app.get("/loginpage/")
async def login(name: str, password: str):
    return {
        "name": "your name is " + name,
        "password": "your password is " + password
    }

if __name__ == "__main__":
    uvicorn.run("firstapi:app", host="127.0.0.1", port=8000, reload=True)