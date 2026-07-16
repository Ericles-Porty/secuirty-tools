# Ferramentas de Segurança em Python

Três ferramentas ofensivas didáticas, escritas em **Python puro** — usam
**apenas a biblioteca padrão**, nada para instalar. Cada uma reimplementa, em
poucas linhas, o núcleo de uma ferramenta clássica de pentest, para você
entender *por dentro* o que elas fazem:

| Script           | O que faz                          | Equivalente de mercado |
|------------------|------------------------------------|------------------------|
| `port_scan.py`   | Scanner de portas TCP              | nmap                   |
| `dir_fuzz.py`    | Descobre rotas/arquivos web        | gobuster / ffuf        |
| `brute_login.py` | Brute-force de senha em login      | hydra                  |

> ⚠️ **Uso ético:** rode **apenas** contra alvos seus ou com autorização por
> escrito. Varredura, fuzzing ou brute-force em sistemas de terceiros sem
> permissão é crime.

## O alvo de treino (lab-api)

Estas ferramentas foram feitas para atacar uma **API de laboratório
propositalmente vulnerável** (exercícios do OWASP Top 10), que roda em
`http://localhost:8000`. Essa API **não faz parte deste repositório** — ela vive
no repositório do curso, na pasta `2026.1/lab-api`:

<https://github.com/Ericles-Porty/aulas-auditoria-e-seguranca-de-sistemas>

Para subir o alvo, siga o README de lá. Em resumo, dentro da pasta `lab-api`:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Com o alvo no ar em `http://localhost:8000`, rode os scripts deste repositório.
Você também pode apontá-los para **qualquer alvo seu** (um host, uma URL, um
formulário de login).

## Requisitos

- **Python 3.10 ou superior** (os scripts usam anotações como `int | None`).
- Nenhuma dependência externa.

## 1. port_scan.py — scanner de portas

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

## 2. dir_fuzz.py — fuzzer de diretórios

Para cada palavra da wordlist, monta `base/palavra` e faz uma requisição.
Respostas diferentes de `404` sugerem que a rota existe (`200` = achou,
`401/403` = existe mas protegida, `405` = existe mas outro método). É o que o
gobuster/ffuf fazem. Uma wordlist inicial já vem em `wordlists/comum.txt`.

```bash
python dir_fuzz.py <url_base> <wordlist>
```

Exemplo e saída esperada:

```bash
$ python dir_fuzz.py http://localhost:8000 wordlists/comum.txt
[*] Testando 22 caminhos em http://localhost:8000

[+] 200  /docs
[+] 200  /redoc
[+] 200  /openapi.json
```

## 3. brute_login.py — brute-forcer de login

Testa uma lista de senhas comuns (embutida no script) para um usuário no
formulário de login. Detecta o sucesso pela resposta do servidor (campo
`ok: true`).

```bash
python brute_login.py <usuario> [url_do_login]
```

Contra uma rota sem proteção (acha a senha, sem limite de tentativas):

```bash
$ python brute_login.py joao
[*] Alvo: http://localhost:8000/vuln/login  usuário: joao  (11 senhas)
    [1/11] tentando '123456'...

[+] SENHA ENCONTRADA: joao : 123456
```

Contra uma rota protegida por rate limit (o servidor bloqueia):

```bash
$ python brute_login.py admin http://localhost:8000/seguro/login
    ...
    [6/11] tentando '123456789'...
[!] 429 Too Many Requests - o servidor bloqueou (rate limit). Defesa funcionando!
```

Sem o segundo argumento, o padrão é `http://localhost:8000/vuln/login`.

## Usuários de teste do lab-api

Se estiver usando a API de laboratório, estes são os usuários já cadastrados
(senhas fracas de propósito, para o brute-force funcionar na demonstração):

| usuário | senha    | papel   |
|---------|----------|---------|
| admin   | admin123 | admin   |
| joao    | 123456   | cliente |
| maria   | senha    | cliente |
| suporte | suporte  | suporte |
