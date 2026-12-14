import random
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse
from app.models import Pokemon, PokemonId, PokemonIn
from app.db import db

router = APIRouter(prefix="/pokedex")

@router.get("/")
def all(limit: int = db.count(), offset: int = 0):
    ids = db.ids()[offset:offset + limit]
    return [Pokemon(id=id, name=name) for id in ids if (name := db.get(id)) != None]

@router.get("/random")
def get_random():
    ids = db.ids()

    if len(ids) == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"No pokemon available")

    return RedirectResponse(f"/pokedex/{random.choice(ids)}")

@router.get("/{id}")
def get(id: PokemonId):
    name = db.get(id)

    if name is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Pokemon with ID {id} not found")

    return Pokemon(id=id, name=name)

@router.put("/{id}")
def put(id: PokemonId, pokemon: PokemonIn) -> Pokemon:
    db.set(id, pokemon.name)
    return Pokemon(id=id, name=pokemon.name)