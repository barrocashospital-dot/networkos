from networkos_agent.arp import parse_arp_table

ARP_OUTPUT = """
Interface: 10.0.0.2 --- 0x5
  Endereço IP           Endereço físico       Tipo
  10.0.0.1              aa-bb-cc-dd-ee-01     dinâmico
  10.0.0.9              aa-bb-cc-dd-ee-09     estático
"""


def test_reads_ip_and_mac():
    assert parse_arp_table(ARP_OUTPUT) == {
        "10.0.0.1": "AA:BB:CC:DD:EE:01",
        "10.0.0.9": "AA:BB:CC:DD:EE:09",
    }


def test_empty_output_returns_empty_dict():
    assert parse_arp_table("") == {}
