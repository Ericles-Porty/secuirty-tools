#!/usr/bin/env python3
"""
dir_fuzz.py - Descobre rotas/arquivos de um servidor web por força de wordlist.

USO ÉTICO: só rode contra alvos seus ou com autorização. Aqui, contra a API do
laboratório (http://localhost:8000).

Ideia: para cada palavra da lista, montar a URL base + palavra e fazer uma
requisição. Códigos diferentes de 404 sugerem que a rota EXISTE (200 = achou,
401/403 = existe mas protegida, 405 = existe mas outro método). É assim que
ferramentas como gobuster/ffuf encontram páginas "escondidas".

Exemplo (a wordlist do laboratório fica em ../../lab-api/wordlists/comum.txt):
    python dir_fuzz.py http://localhost:8000 ../../lab-api/wordlists/comum.txt
"""

import sys
import urllib.error
import urllib.request


def fuzz(base: str, wordlist: str) -> None:
    base = base.rstrip("/")
    with open(wordlist, encoding="utf-8") as f:
        palavras = [linha.strip() for linha in f if linha.strip()]

    print(f"[*] Testando {len(palavras)} caminhos em {base}\n")
    for palavra in palavras:
        url = f"{base}/{palavra}"
        req = urllib.request.Request(url, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                status = resp.status
        except urllib.error.HTTPError as e:
            status = e.code  # 404, 401, 403, 405...
        except urllib.error.URLError as e:
            print(f"[!] Falha de conexão: {e.reason}")
            return

        # Reporta tudo que NÃO for 404 (ou seja, que provavelmente existe).
        if status != 404:
            marca = "+" if status == 200 else "~"
            print(f"[{marca}] {status}  /{palavra}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("uso: python dir_fuzz.py <url_base> <wordlist>")
        sys.exit(1)
    fuzz(sys.argv[1], sys.argv[2])
