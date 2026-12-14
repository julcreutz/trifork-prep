from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.get("/echo/{msg}")
def echo(msg: str):
    return {"message": f"{msg}!"}