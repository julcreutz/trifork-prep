from annotated_types import Ge, Le, Len
from pydantic import BaseModel
from typing import Annotated

PokemonId = Annotated[int, Ge(1)]
PokemonName = Annotated[str, Len(min_length=1)]

class Pokemon(BaseModel):
    id: PokemonId
    name: PokemonName