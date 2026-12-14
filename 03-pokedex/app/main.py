from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routers.pokedex import pokedex

app = FastAPI()
app.include_router(pokedex.router)

@app.get("/", response_class=HTMLResponse)
def root():
    return """
    <h1>Pokédex</h1>
    <a href='/docs'>API docs</a>
    <p>Use /pokedex/all to get more all Pokemon!</p>
    <p>Use /pokedex/get/{id} to get more information on a Pokemon!</p>
    <p>Use /pokedex/random to get a random Pokemon!</p>
    """