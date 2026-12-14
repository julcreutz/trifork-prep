from fastapi import FastAPI, Path
from typing import Annotated
from pokedex import POKEDEX

app = FastAPI()

@app.get("/")
def root():
    return "This is a Pokedex for the first generation. Use '/get/{id}' to get more information on a Pokemon!"

@app.get("/get/{id}")
def get(id: Annotated[int, Path(ge=min(POKEDEX), le=max(POKEDEX))]):
    return f"It's {POKEDEX[id]}!"