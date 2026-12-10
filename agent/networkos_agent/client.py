import httpx


def send_device(client: httpx.Client, ip_address: str, mac_address: str | None) -> None:
    response = client.post(
        "/devices", json={"ip_address": ip_address, "mac_address": mac_address}
    )
    response.raise_for_status()
