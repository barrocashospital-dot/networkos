from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.modules.devices.models import Device
from app.modules.devices.schemas import DeviceInput, DeviceOutput
from app.modules.devices.service import save_device

router = APIRouter(prefix="/devices", tags=["devices"])


@router.post("", response_model=DeviceOutput)
def register_device(
    device: DeviceInput, session: Annotated[Session, Depends(get_session)]
) -> Device:
    return save_device(session, str(device.ip_address), device.mac_address)