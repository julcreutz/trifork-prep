from annotated_types import Ge, Le, Len
from pydantic import BaseModel
from app.pokemon import POKEMON_MIN_INDEX, POKEMON_MAX_INDEX
from typing import Annotated

PokemonId = Annotated[int, Ge(POKEMON_MIN_INDEX), Le(POKEMON_MAX_INDEX)]
PokemonName = Annotated[str, Len(min_length=1)]

class Pokemon(BaseModel):
    id: PokemonId
    name: PokemonName