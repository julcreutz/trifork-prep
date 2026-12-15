from fastapi import status
import pytest
from app.main import app
from app.schemas import PokemonOut

async def test_root(client):
    response = await client.get("/")
    assert response.status_code == status.HTTP_200_OK

async def test_all(client):
    response = await client.get("/pokedex")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 151

async def test_all_limit(client):
    response = await client.get("/pokedex?limit=10")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 10

async def test_all_offset(client):
    response = await client.get("/pokedex?offset=1")
    assert response.status_code == status.HTTP_200_OK

    ivysaur = PokemonOut.model_validate(response.json()[0])
    assert ivysaur.name == "Ivysaur"

@pytest.mark.parametrize("id", [1, 33, 151])
async def test_get_valid(client, id: int):
    response = await client.get(f"pokedex/{id}")
    assert response.status_code == status.HTTP_200_OK

@pytest.mark.parametrize("id", [152])
async def test_get_invalid(client, id):
    response = await client.get(f"pokedex/{id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND

@pytest.mark.parametrize("id", [-1, 0])
async def test_get_out_of_bounds(client, id):
    response = await client.get(f"pokedex/{id}")
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

async def test_put(client):
    response = await client.get(f"/pokedex/{1}")
    assert response.status_code == status.HTTP_200_OK
    pokemon = PokemonOut.model_validate(response.json())
    assert pokemon.name == "Bulbasaur"

    response = await client.put(f"/pokedex/{1}", json={"name": "Bisasam"})
    assert response.status_code == status.HTTP_200_OK
    pokemon = PokemonOut.model_validate(response.json())
    assert pokemon.name == "Bisasam"

async def test_random(client):
    response = await client.get("/pokedex/random")
    assert response.status_code == status.HTTP_307_TEMPORARY_REDIRECT