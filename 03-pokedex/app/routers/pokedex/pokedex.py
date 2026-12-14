import random
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse
from app.models import Pokemon, PokemonId, PokemonName
from app.db import db

router = APIRouter(prefix="/pokedex")

@router.get("/all")
def all(limit: int = db.count(), offset: int = 0):
    ids = db.ids()[offset:offset + limit]
    return [Pokemon(id=id, name=name) for id in ids if (name := db.get(id)) != None]

@router.get("/get/{id}")
def get(id: PokemonId):
    name = db.get(id)

    if name is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Pokemon with ID {id} not found")

    return Pokemon(id=id, name=name)

@router.get("/random")
def get_random():
    ids = db.ids()

    if len(ids) == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"No pokemon available")

    return RedirectResponse(f"/pokedex/get/{random.choice(ids)}")