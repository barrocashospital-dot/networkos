import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.session import get_session
from app.main import app


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(engine)

    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_registers_device(client):
    payload = {"ip_address": "10.0.0.5", "mac_address": "AA:BB:CC:DD:EE:01"}
    response = client.post("/devices", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert body["ip_address"] == "10.0.0.5"
    assert body["mac_address"] == "AA:BB:CC:DD:EE:01"
    assert body["name"] is None


def test_same_device_keeps_the_same_id(client):
    payload = {"ip_address": "10.0.0.5", "mac_address": "AA:BB:CC:DD:EE:01"}
    first = client.post("/devices", json=payload)
    second = client.post("/devices", json=payload | {"ip_address": "10.0.0.9"})

    assert first.json()["id"] == second.json()["id"]


@pytest.mark.parametrize(
    "payload",
    [
        {"ip_address": "banana"},
        {"ip_address": "10.0.0.5", "mac_address": "aa-bb"},
        {},
    ],
)
def test_rejects_invalid_data(client, payload):
    assert client.post("/devices", json=payload).status_code == 422
