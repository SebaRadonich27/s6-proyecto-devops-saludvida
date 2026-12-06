
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "ok"
    assert data["service"] == "SaludVida API"


def test_listar_documentos(client):
    response = client.get("/api/documentos")

    assert response.status_code == 200

    data = response.get_json()

    assert "total" in data
    assert "documentos" in data
    assert data["total"] == len(data["documentos"])
    assert data["total"] > 0
