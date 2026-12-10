from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.devices.models import Device


def save_device(session: Session, ip_address: str, mac_address: str | None) -> Device:
    now = datetime.now(UTC).replace(tzinfo=None)

    query = select(Device).where(Device.mac_address == mac_address)
    if mac_address is None:
        query = query.where(Device.ip_address == ip_address)
    device = session.scalars(query).first()

    if device is None:
        device = Device(mac_address=mac_address, first_seen_at=now)
        session.add(device)

    device.ip_address = ip_address
    device.last_seen_at = now
    session.commit()
    return device
