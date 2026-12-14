from annotated_types import Ge, Le, Len
from pydantic import BaseModel
from typing import Annotated

PokemonId = Annotated[int, Ge(1)]
PokemonName = Annotated[str, Len(min_length=1)]

class PokemonBase(BaseModel):
    name: PokemonName

class Pokemon(PokemonBase):
    id: PokemonId

class PokemonIn(PokemonBase):
    pass