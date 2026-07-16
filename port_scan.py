#!/usr/bin/env python3
"""
port_scan.py - Scanner de portas TCP simples (socket + threads).

USO ÉTICO: só rode contra alvos seus ou com autorização por escrito.
Aqui, contra a sua própria máquina (localhost) e a API do laboratório.

Ideia: para cada porta, tentar abrir uma conexão TCP. Se o connect tiver
sucesso, a porta está aberta (há um serviço escutando). Threads deixam o
processo rápido, testando várias portas em paralelo.

Exemplos:
    python port_scan.py 127.0.0.1 1 1024
    python port_scan.py 127.0.0.1 8000 8010
"""

import socket
import sys
from concurrent.futures import ThreadPoolExecutor


def testar_porta(host: str, porta: int, timeout: float = 0.5) -> int | None:
    """Retorna a porta se estiver aberta; senão None."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        # connect_ex retorna 0 quando a conexão é aceita (porta aberta).
        if s.connect_ex((host, porta)) == 0:
            return porta
    return None


def escanear(host: str, inicio: int, fim: int) -> list[int]:
    abertas: list[int] = []
    with ThreadPoolExecutor(max_workers=100) as pool:
        futuros = [pool.submit(testar_porta, host, p)
                   for p in range(inicio, fim + 1)]
        for f in futuros:
            porta = f.result()
            if porta is not None:
                abertas.append(porta)
    return sorted(abertas)


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    inicio = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    fim = int(sys.argv[3]) if len(sys.argv) > 3 else 1024

    print(f"[*] Escaneando {host} nas portas {inicio}-{fim}...")
    abertas = escanear(host, inicio, fim)
    if abertas:
        for p in abertas:
            try:
                servico = socket.getservbyport(p)
            except OSError:
                servico = "desconhecido"
            print(f"[+] Porta {p} ABERTA ({servico})")
    else:
        print("[-] Nenhuma porta aberta no intervalo.")
