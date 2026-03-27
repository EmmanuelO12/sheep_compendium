"""Tests for the Sheep Compendium API (TDD activity)."""

from fastapi import status


def test_get_sheep_by_id(client):
    response = client.get("/sheep/1")
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body["name"] == "Spice"
    assert body["breed"] == "Gotland"
    assert body["sex"] == "ewe"
    assert body["id"] == 1


def test_update_sheep(client):
    # Suffolk example from the activity handout
    sheep_data = {
        "id": 1,
        "name": "Clover",
        "breed": "Suffolk",
        "sex": "ewe",
    }
    response = client.put("/sheep/1", json=sheep_data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == sheep_data

    verify = client.get("/sheep/1")
    assert verify.status_code == status.HTTP_200_OK
    assert verify.json() == sheep_data


def test_create_sheep_post_uses_json_kwarg(client):
    sheep_data = {
        "id": 2,
        "name": "Dolly",
        "breed": "Babydoll Southdown",
        "sex": "ewe",
    }
    response = client.post("/sheep", json=sheep_data)
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json() == sheep_data

    fetched = client.get("/sheep/2")
    assert fetched.status_code == status.HTTP_200_OK
    assert fetched.json() == sheep_data


def test_delete_sheep(client):
    removed = client.delete("/sheep/1")
    assert removed.status_code == status.HTTP_204_NO_CONTENT

    missing = client.get("/sheep/1")
    assert missing.status_code == status.HTTP_404_NOT_FOUND


def test_list_all_sheep(client):
    sheep_data = {
        "id": 2,
        "name": "Finn",
        "breed": "F1",
        "sex": "wether",
    }
    client.post("/sheep", json=sheep_data)

    response = client.get("/sheep")
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert len(body) == 2
    ids = {row["id"] for row in body}
    assert ids == {1, 2}
