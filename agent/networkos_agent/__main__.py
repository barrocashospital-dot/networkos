import argparse

import httpx

from networkos_agent.arp import read_arp_table
from networkos_agent.client import send_device
from networkos_agent.scanner import scan_network


def main() -> None:
    parser = argparse.ArgumentParser(description="NetworkOS Agent")
    parser.add_argument("network", help="Rede a escanear, ex.: 192.168.0.0/24")
    parser.add_argument("--api-url", default="http://127.0.0.1:8000")
    args = parser.parse_args()

    ip_addresses = scan_network(args.network)
    mac_addresses = read_arp_table()

    with httpx.Client(base_url=args.api_url) as client:
        for ip_address in ip_addresses:
            send_device(client, ip_address, mac_addresses.get(ip_address))

    print(f"{len(ip_addresses)} aparelhos enviados para a API.")


if __name__ == "__main__":
    main()
