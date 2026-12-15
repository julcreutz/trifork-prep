from annotated_types import Ge, Le, Len
from pydantic import BaseModel, ConfigDict
from typing import Annotated

PokemonId = Annotated[int, Ge(1)]
PokemonName = Annotated[str, Len(min_length=1)]

class PokemonBase(BaseModel):
    name: PokemonName

class PokemonOut(PokemonBase):
    model_config = ConfigDict(from_attributes=True)
    id: PokemonId

class PokemonIn(PokemonBase):
    pass