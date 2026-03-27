import os
import sys

# Project root on sys.path (matches PDF troubleshooting snippet)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from fastapi.testclient import TestClient

from main import app
from models import db as db_module


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_database():
    db_module.reset_db()
    yield
