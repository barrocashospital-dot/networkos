import json

import httpx
import pytest

from networkos_agent.client import send_device


def make_client(handler):
    return httpx.Client(base_url="http://api.test", transport=httpx.MockTransport(handler))


def test_sends_ip_and_mac():
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200)

    with make_client(handler) as client:
        send_device(client, "10.0.0.5", "AA:BB:CC:DD:EE:01")

    assert len(requests) == 1
    assert requests[0].method == "POST"
    assert requests[0].url.path == "/devices"
    assert json.loads(requests[0].content) == {
        "ip_address": "10.0.0.5",
        "mac_address": "AA:BB:CC:DD:EE:01",
    }


def test_api_error_is_not_ignored():
    client = make_client(lambda request: httpx.Response(500))

    with client, pytest.raises(httpx.HTTPStatusError):
        send_device(client, "10.0.0.5", None)
