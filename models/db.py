from typing import Any

from models.models import Sheep

_sheep_store: dict[int, dict[str, Any]] = {
    1: {"id": 1, "name": "Spice", "breed": "Gotland", "sex": "ewe"},
}


def reset_db():
    global _sheep_store
    _sheep_store = {
        1: {"id": 1, "name": "Spice", "breed": "Gotland", "sex": "ewe"},
    }


class FakeDB:
    @staticmethod
    def get_sheep(sheep_id: int) -> dict[str, Any] | None:
        row = _sheep_store.get(sheep_id)
        return dict(row) if row is not None else None

    @staticmethod
    def add_sheep(sheep: Sheep) -> dict[str, Any]:
        data = sheep.model_dump()
        _sheep_store[data["id"]] = data
        return dict(data)

    @staticmethod
    def update_sheep(sheep_id: int, sheep: Sheep) -> dict[str, Any] | None:
        if sheep_id not in _sheep_store:
            return None
        data = sheep.model_dump()
        data["id"] = sheep_id
        _sheep_store[sheep_id] = data
        return dict(data)

    @staticmethod
    def delete_sheep(sheep_id: int) -> bool:
        if sheep_id in _sheep_store:
            del _sheep_store[sheep_id]
            return True
        return False

    @staticmethod
    def get_all_sheep() -> list[dict[str, Any]]:
        return [dict(row) for row in _sheep_store.values()]
