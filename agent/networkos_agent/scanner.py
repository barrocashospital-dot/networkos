from concurrent.futures import ThreadPoolExecutor
from ipaddress import ip_network

from networkos_agent.ping import ping


def scan_network(network_cidr: str, max_workers: int = 50) -> list[str]:
    ip_addresses = [str(ip) for ip in ip_network(network_cidr).hosts()]

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(ping, ip_addresses))

    return [ip for ip, is_online in zip(ip_addresses, results, strict=True) if is_online]
