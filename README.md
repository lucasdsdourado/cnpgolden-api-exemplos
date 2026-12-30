# API de CNPJ da CNPGolden: exemplos

Exemplos prontos em Python, Node.js e cURL para consultar CNPJ pela [API da CNPGolden](https://www.cnpgolden.com.br/api-docs), com os dados abertos da Receita Federal. Também traz uma função pequena, sem dependências, que confere o dígito verificador do CNPJ numérico e do **alfanumérico** (formato de 2026).

## Comece sem cadastro

```bash
curl "https://api.cnpgolden.com.br/api/v1/cnpj?cnpj=00000000000191"
```

Sem chave, a API responde 10 consultas por dia por IP. Resposta (resumida):

```json
{
  "success": true,
  "data": {
    "cnpj_completo": "00000000000191",
    "razao_social": "BANCO DO BRASIL SA",
    "tipo_estabelecimento": "MATRIZ",
    "situacao": "02",
    "data_abertura": "19660801",
    "cnae_principal": "6422100",
    "municipio": "BRASILIA",
    "uf": "DF",
    "optante_simples": "N"
  }
}
```

`situacao` igual a `02` quer dizer ativa.

## Exemplos

| Arquivo | O que faz | Precisa de chave |
|---|---|---|
| [`python/consultar_cnpj.py`](python/consultar_cnpj.py) | Consulta um CNPJ | Não |
| [`python/consultar_lista.py`](python/consultar_lista.py) | Lê um `.txt` com até 1.000 CNPJs e grava um CSV | Sim |
| [`python/cnpj.py`](python/cnpj.py) | Limpa, formata e valida CNPJ, com ou sem letras | Não usa a API |
| [`node/consultar-cnpj.mjs`](node/consultar-cnpj.mjs) | Consulta um CNPJ no Node 18 ou mais novo | Não |

```bash
cd python
python consultar_cnpj.py 00.000.000/0001-91
python -m unittest
```

Para usar a chave, crie uma [conta grátis](https://conta.cnpgolden.com.br/cadastrar) e defina `CNPGOLDEN_API_KEY` no ambiente. Cada chamada gasta créditos; veja [os preços](https://www.cnpgolden.com.br/planos).

## CNPJ alfanumérico: o erro mais comum

Desde 2026, as 12 primeiras posições do CNPJ aceitam letras. Limpar o campo com "só dígitos" estraga o número:

```python
re.sub(r"\D", "", "12.ABC.345/01DE-35")   # "123450135": errado
limpar("12.ABC.345/01DE-35")              # "12ABC34501DE35": certo
```

No cálculo do dígito, cada caractere vale o código ASCII menos 48 (`0` vale 0, `A` vale 17). O resto é igual ao CNPJ antigo. Para testar sem programar, há um [gerador e validador online](https://www.cnpgolden.com.br/cnpj-alfanumerico).

## Documentação e dados

- [Referência completa da API](https://www.cnpgolden.com.br/api-docs) e [spec OpenAPI 3.1](https://www.cnpgolden.com.br/openapi.json), que importa direto no Postman e no Insomnia
- [Empresas por atividade (CNAE)](https://www.cnpgolden.com.br/cnae)
- [Estatísticas por estado e município](https://www.cnpgolden.com.br/estatisticas)
- [Tabelas fiscais: NCM, CEST, CFOP, cClassTrib e LC 116](https://www.cnpgolden.com.br/tabelas-fiscais)

Fonte dos cadastros: dados abertos do CNPJ, publicados todo mês pela Receita Federal. A CNPGolden é um serviço privado, sem vínculo com a Receita Federal.

## Licença

Código sob a licença [MIT](LICENSE). Dúvida ou erro no exemplo: abra uma *issue*.
