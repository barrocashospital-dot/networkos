import re
import subprocess

# Acha um IP seguido de um MAC
ARP_LINE = re.compile(r"(\d+\.\d+\.\d+\.\d+)\s+((?:[0-9a-f]{2}-){5}[0-9a-f]{2})", re.IGNORECASE)


def parse_arp_table(arp_output: str) -> dict[str, str]:
    return {ip: mac.upper().replace("-", ":") for ip, mac in ARP_LINE.findall(arp_output)}


def read_arp_table() -> dict[str, str]:
    result = subprocess.run(
        ["arp", "-a"], check=True, capture_output=True, text=True, errors="replace"
    )
    return parse_arp_table(result.stdout)
