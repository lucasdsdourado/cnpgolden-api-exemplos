"""Consulta até 1.000 CNPJs de um arquivo .txt e grava um CSV. Exige chave.

    CNPGOLDEN_API_KEY=cnpg_live_... python consultar_lista.py cnpjs.txt saida.csv

Gasta créditos: o custo de cada ação está em GET /config/publica.
"""
import csv
import json
import os
import sys
import urllib.error
import urllib.request
import uuid

from cnpj import limpar, valido

API = os.getenv("CNPGOLDEN_API_URL", "https://api.cnpgolden.com.br/api/v1")
COLUNAS = ["cnpj", "found", "razao_social", "nome_fantasia", "situacao", "municipio",
           "uf", "atividade_principal", "optante_simples"]


def consultar(cnpjs, chave):
    limite = uuid.uuid4().hex
    corpo = (f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="cnpjs.txt"\r\n'
             "Content-Type: text/plain\r\n\r\n" + "\n".join(cnpjs) + f"\r\n--{limite}--\r\n").encode()
    pedido = urllib.request.Request(f"{API}/search/bulk", data=corpo, method="POST", headers={
        "Content-Type": f"multipart/form-data; boundary={limite}",
        "User-Agent": "cnpgolden-api-exemplos", "X-API-Key": chave})
    with urllib.request.urlopen(pedido, timeout=120) as r:
        return json.load(r)["data"]


def main():
    chave = os.getenv("CNPGOLDEN_API_KEY")
    if len(sys.argv) != 3 or not chave:
        sys.exit("Uso: CNPGOLDEN_API_KEY=... python consultar_lista.py cnpjs.txt saida.csv")
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        lidos = [limpar(linha) for linha in f if linha.strip()]
    cnpjs = list(dict.fromkeys(c for c in lidos if valido(c)))
    if not cnpjs:
        sys.exit("Nenhum CNPJ válido no arquivo.")
    if len(cnpjs) > 1000:
        sys.exit("O limite é de 1.000 CNPJs por envio.")
    try:
        linhas = consultar(cnpjs, chave)
    except urllib.error.HTTPError as erro:
        sys.exit(f"A API respondeu {erro.code}. {erro.read().decode('utf-8', 'replace')[:300]}")
    with open(sys.argv[2], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLUNAS, extrasaction="ignore", delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    print(f"{len(linhas)} linhas em {sys.argv[2]}. Ignorados (inválidos ou repetidos): {len(lidos) - len(cnpjs)}.")


if __name__ == "__main__":
    main()
