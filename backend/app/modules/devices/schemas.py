from datetime import datetime
from ipaddress import IPv4Address

from pydantic import BaseModel, Field


class DeviceInput(BaseModel):
    ip_address: IPv4Address
    mac_address: str | None = Field(default=None, pattern=r"^([0-9A-F]{2}:){5}[0-9A-F]{2}$")


class DeviceOutput(BaseModel):
    id: int
    ip_address: str
    mac_address: str | None
    name: str | None
    first_seen_at: datetime
    last_seen_at: datetime
  