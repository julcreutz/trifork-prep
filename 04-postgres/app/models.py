from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base
from app.schemas import PokemonId, PokemonName

class Pokemon(Base):
    __tablename__ = "pokemon"

    id: Mapped[PokemonId] = mapped_column(primary_key=True)
    name: Mapped[PokemonName] = mapped_column()