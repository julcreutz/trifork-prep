import random
from fastapi import APIRouter
from fastapi.responses import HTMLResponse, RedirectResponse
from models import Pokemon, PokemonId
from pokemon import POKEMON, POKEMON_MIN_INDEX, POKEMON_MAX_INDEX

router = APIRouter(prefix="/pokedex")

@router.get("/all")
def all(limit: int = max(POKEMON), offset: int = 0):
    ids = list(POKEMON)[offset:offset + limit]
    return [Pokemon(id=id, name=POKEMON[id]) for id in ids]

@router.get("/get/{id}")
def get(id: PokemonId):
    return Pokemon(id=id, name=POKEMON[id])

@router.get("/random")
def get_random():
    return RedirectResponse(f"/pokedex/get/{random.randint(POKEMON_MIN_INDEX, POKEMON_MAX_INDEX)}")