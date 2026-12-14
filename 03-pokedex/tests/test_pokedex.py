from fastapi.testclient import TestClient
from fastapi import status
import pytest
from app.main import app
from app.models import Pokemon

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK

def test_all():
    response = client.get("/pokedex/all")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 151

def test_all_limit():
    response = client.get("/pokedex/all?limit=10")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 10

def test_all_offset():
    response = client.get("/pokedex/all?offset=1")
    assert response.status_code == status.HTTP_200_OK

    ivysaur = Pokemon.model_validate(response.json()[0])
    assert ivysaur.name == "Ivysaur"

@pytest.mark.parametrize("id", [1, 33, 151])
def test_get_valid(id: int):
    response = client.get(f"pokedex/get/{id}")
    assert response.status_code == status.HTTP_200_OK

@pytest.mark.parametrize("id", [152])
def test_get_invalid(id):
    response = client.get(f"pokedex/get/{id}")
    assert response.status_code == status.HTTP_400_BAD_REQUEST

@pytest.mark.parametrize("id", [-1, 0])
def test_get_out_of_bounds(id):
    response = client.get(f"pokedex/get/{id}")
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_random():
    response = client.get("/pokedex/random")
    assert response.status_code == status.HTTP_200_OK