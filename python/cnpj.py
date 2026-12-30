"""CNPJ numérico e alfanumérico: limpar, formatar e conferir o dígito verificador.

Sem dependências. Vale para o formato antigo (só números) e para o de 2026,
em que as 12 primeiras posições aceitam letras.
"""
import re

_PESOS = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def limpar(texto):
    """Tira a máscara e passa para maiúsculas. Não apague as letras do CNPJ."""
    return re.sub(r"[^0-9A-Z]", "", str(texto).upper())


def calcular_dv(base):
    """Dois dígitos verificadores de uma base de 12 caracteres."""
    base = limpar(base)
    if not re.fullmatch(r"[0-9A-Z]{12}", base):
        raise ValueError("A base precisa ter 12 letras ou números.")
    dv = ""
    for _ in range(2):
        atual = base + dv
        # O valor de cada caractere é o código ASCII menos 48: '0' vale 0, 'A' vale 17.
        soma = sum((ord(c) - 48) * p for c, p in zip(atual, _PESOS[-len(atual):]))
        resto = soma % 11
        dv += "0" if resto < 2 else str(11 - resto)
    return dv


def valido(cnpj):
    cnpj = limpar(cnpj)
    if not re.fullmatch(r"[0-9A-Z]{12}[0-9]{2}", cnpj) or cnpj == "0" * 14:
        return False
    return calcular_dv(cnpj[:12]) == cnpj[12:]


def formatar(cnpj):
    c = limpar(cnpj)
    return f"{c[:2]}.{c[2:5]}.{c[5:8]}/{c[8:12]}-{c[12:]}" if len(c) == 14 else c
