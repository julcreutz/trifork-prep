import random
from typing import Annotated
from annotated_types import Ge
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy import func, select
from app.models import Pokemon
from app.schemas import PokemonOut, PokemonId, PokemonIn
from app.db import SessionDep

router = APIRouter(prefix="/pokedex")

@router.get("")
async def all(session: SessionDep, limit: Annotated[int, Ge(0)] | None = None, offset: Annotated[int, Ge(0)] = 0):
    result = await session.scalars(
        select(Pokemon)
        .order_by(Pokemon.id)
        .offset(offset)
        .limit(limit)
    )

    return result.all()

@router.get("/random")
async def get_random(session: SessionDep):
    id = await session.scalar(
        select(Pokemon.id)
        .order_by(func.random())
        .limit(1)
    )

    if id is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No pokemon available")

    return RedirectResponse(f"/pokedex/{id}")

@router.get("/{id}")
async def get(id: PokemonId, session: SessionDep):
    pokemon = await session.get(Pokemon, id)

    if pokemon is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Pokemon with ID {id} not found")

    return PokemonOut.model_validate(pokemon)

@router.put("/{id}")
async def put(id: PokemonId, pokemon_in: PokemonIn, session: SessionDep) -> PokemonOut:
    await session.merge(Pokemon(id=id, name=pokemon_in.name))
    await session.commit()
    return PokemonOut(id=id, name=pokemon_in.name)