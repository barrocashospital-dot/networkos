import subprocess


def ping(ip_address: str, timeout_ms: int = 1000) -> bool:
    command = ["ping", "-4", "-n", "1", "-w", str(timeout_ms), ip_address]
    result = subprocess.run(command, check=False, capture_output=True, text=True, errors="replace")
    return "TTL=" in result.stdout