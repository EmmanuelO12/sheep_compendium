from fastapi import FastAPI, HTTPException, status

from models.db import FakeDB
from models.models import Sheep

app = FastAPI(title="Sheep Compendium")


@app.get("/sheep", response_model=list[Sheep])
def list_sheep():
    return [Sheep(**row) for row in FakeDB.get_all_sheep()]


@app.get("/sheep/{sheep_id}", response_model=Sheep)
def get_sheep(sheep_id: int):
    row = FakeDB.get_sheep(sheep_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return Sheep(**row)


@app.post("/sheep", response_model=Sheep, status_code=status.HTTP_201_CREATED)
def create_sheep(sheep: Sheep):
    if FakeDB.get_sheep(sheep.id) is not None:
        raise HTTPException(status_code=400, detail="Sheep already exists")
    return Sheep(**FakeDB.add_sheep(sheep))


@app.put("/sheep/{sheep_id}", response_model=Sheep)
def replace_sheep(sheep_id: int, sheep: Sheep):
    row = FakeDB.update_sheep(sheep_id, sheep)
    if row is None:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return Sheep(**row)


@app.delete("/sheep/{sheep_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_sheep(sheep_id: int):
    if not FakeDB.delete_sheep(sheep_id):
        raise HTTPException(status_code=404, detail="Sheep not found")
    return None
