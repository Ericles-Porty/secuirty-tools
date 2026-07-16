# Ferramentas em Python - Aula 19

Código completo das três ferramentas criadas na Aula 19 (Criando suas próprias
ferramentas). Cada script é a versão executável do "núcleo" mostrado nos slides,
com CLI, tratamento de erro e aviso de uso.

Todas usam **apenas a biblioteca padrão** do Python (nada para instalar).

> ⚠️ **Uso ético:** rode só contra alvos seus ou com autorização por escrito.
> Aqui, o alvo é sempre a API de laboratório em `http://localhost:8000`.

## Requisitos

- Python 3.10 ou superior (os scripts usam anotações como `int | None`).
- Para o `dir_fuzz.py` e o `brute_login.py`: o lab-api no ar.

## Subindo o alvo (lab-api)

Numa aba, a partir da raiz do repositório:

```bash
cd 2026.1/lab-api
pip install -r requirements.txt
uvicorn main:app --reload
```

Deixe rodando e, noutra aba, entre na pasta dos scripts:

```bash
cd 2026.1/19-criando-ferramentas/scripts
```

## 1. port_scan.py - scanner de portas

Para cada porta do intervalo, tenta abrir uma conexão TCP; se o `connect`
tiver sucesso, a porta está aberta. Usa threads para testar em paralelo.

```bash
python port_scan.py <host> <porta_inicial> <porta_final>
```

Exemplo e saída esperada:

```bash
$ python port_scan.py 127.0.0.1 8000 8010
[*] Escaneando 127.0.0.1 nas portas 8000-8010...
[+] Porta 8000 ABERTA (desconhecido)
```

Sem argumentos, o padrão é `127.0.0.1` nas portas `1-1024`.

## 2. dir_fuzz.py - fuzzer de diretórios

Para cada palavra da wordlist, monta `base/palavra` e faz uma requisição.
Respostas diferentes de `404` sugerem que a rota existe (`200` = achou,
`401/403` = existe mas protegida, `405` = existe mas outro método). É o que
o gobuster/ffuf fazem.

```bash
python dir_fuzz.py <url_base> <wordlist>
```

Exemplo e saída esperada:

```bash
$ python dir_fuzz.py http://localhost:8000 ../../lab-api/wordlists/comum.txt
[*] Testando 22 caminhos em http://localhost:8000

[+] 200  /docs
[+] 200  /redoc
[+] 200  /openapi.json
```

## 3. brute_login.py - brute-forcer de login

Testa uma lista de senhas comuns para um usuário no formulário de login.
Detecta o sucesso pela resposta do servidor (`ok: true`). Rode a mesma
ferramenta contra `/vuln/login` e `/seguro/login` para ver a diferença.

```bash
python brute_login.py <usuario> [url_do_login]
```

Ataque na rota vulnerável (acha a senha, sem limite de tentativas):

```bash
$ python brute_login.py joao
[*] Alvo: http://localhost:8000/vuln/login  usuário: joao  (11 senhas)
    [1/11] tentando '123456'...

[+] SENHA ENCONTRADA: joao : 123456
```

Mesmo ataque na rota segura (o rate limit bloqueia):

```bash
$ python brute_login.py admin http://localhost:8000/seguro/login
    ...
    [6/11] tentando '123456789'...
[!] 429 Too Many Requests - o servidor bloqueou (rate limit). Defesa funcionando!
```

Sem o segundo argumento, o padrão é a rota `http://localhost:8000/vuln/login`.

## Usuários de teste do lab-api

| usuário | senha    | papel    |
|---------|----------|----------|
| admin   | admin123 | admin    |
| joao    | 123456   | cliente  |
| maria   | senha    | cliente  |
| suporte | suporte  | suporte  |

As senhas são fracas de propósito, para o brute-force funcionar na demonstração.
