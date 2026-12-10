import pytest
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.db.base import Base
from app.modules.devices.models import Device
from app.modules.devices.service import save_device

MAC = "AA:BB:CC:DD:EE:01"


@pytest.fixture
def session():
    engine = create_engine("sqlite://")  # banco temporario, so na memoria
    Base.metadata.create_all(engine)
    with Session(engine) as db_session:
        yield db_session


def count_devices(session):
    return session.scalar(select(func.count()).select_from(Device))


def test_saves_new_device(session):
    device = save_device(session, "10.0.0.5", MAC)

    assert device.id is not None
    assert device.first_seen_at == device.last_seen_at


def test_same_mac_with_new_ip_updates_device(session):
    first = save_device(session, "10.0.0.5", MAC)
    first_seen_at = first.first_seen_at
    updated = save_device(session, "10.0.0.9", MAC)

    assert count_devices(session) == 1
    assert updated.ip_address == "10.0.0.9"
    assert updated.first_seen_at == first_seen_at
    assert updated.last_seen_at >= first_seen_at


def test_different_macs_are_different_devices(session):
    save_device(session, "10.0.0.5", MAC)
    save_device(session, "10.0.0.5", "AA:BB:CC:DD:EE:02")

    assert count_devices(session) == 2


def test_without_mac_uses_ip(session):
    save_device(session, "10.0.0.5", None)
    save_device(session, "10.0.0.5", None)
    save_device(session, "10.0.0.6", None)

    assert count_devices(session) == 2


def test_device_stays_saved_after_rollback(session):
    save_device(session, "10.0.0.5", MAC)
    session.rollback()

    assert count_devices(session) == 1
