"""Consulta um CNPJ na API da CNPGolden. Só a biblioteca padrão.

    python consultar_cnpj.py 00.000.000/0001-91

Sem chave, a API responde 10 consultas por dia por IP. Com conta grátis, defina
CNPGOLDEN_API_KEY no ambiente.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

from cnpj import formatar, limpar, valido

API = os.getenv("CNPGOLDEN_API_URL", "https://api.cnpgolden.com.br/api/v1")


def consultar(cnpj):
    url = f"{API}/cnpj?" + urllib.parse.urlencode({"cnpj": limpar(cnpj)})
    cabecalhos = {"Accept": "application/json", "User-Agent": "cnpgolden-api-exemplos"}
    if os.getenv("CNPGOLDEN_API_KEY"):
        cabecalhos["X-API-Key"] = os.environ["CNPGOLDEN_API_KEY"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=cabecalhos), timeout=30) as r:
        return json.load(r)["data"]


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python consultar_cnpj.py <CNPJ>")
    cnpj = sys.argv[1]
    if not valido(cnpj):
        sys.exit("CNPJ inválido: confira os dígitos.")
    try:
        e = consultar(cnpj)
    except urllib.error.HTTPError as erro:
        try:
            motivo = json.load(erro).get("message", "")
        except ValueError:
            motivo = ""
        sys.exit(f"A API respondeu {erro.code}. {motivo}")
    print(formatar(e["cnpj_completo"]), "-", e["razao_social"])
    print("Tipo:", e["tipo_estabelecimento"])
    print("Ativa:", "sim" if e["situacao"] == "02" else "não")
    print("Atividade:", e["cnae_principal"], "-", e["atividade_principal"])
    print("Cidade:", f'{e["municipio"]}/{e["uf"]}')
    print("Simples Nacional:", "sim" if e["optante_simples"] == "S" else "não")


if __name__ == "__main__":
    main()
