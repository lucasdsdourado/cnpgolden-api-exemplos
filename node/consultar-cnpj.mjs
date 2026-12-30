// Consulta um CNPJ na API da CNPGolden. Node 18 ou mais novo, sem dependências.
//   node consultar-cnpj.mjs 00000000000191
const API = process.env.CNPGOLDEN_API_URL ?? 'https://api.cnpgolden.com.br/api/v1';

// Tira só a máscara: o CNPJ de 2026 tem letras, então não use replace(/\D/g, '').
const limpar = (t) => String(t).toUpperCase().replace(/[^0-9A-Z]/g, '');

const cnpj = limpar(process.argv[2] ?? '');
if (!/^[0-9A-Z]{12}[0-9]{2}$/.test(cnpj)) {
  console.error('Uso: node consultar-cnpj.mjs <CNPJ>');
  process.exit(1);
}

const headers = { Accept: 'application/json', 'User-Agent': 'cnpgolden-api-exemplos' };
if (process.env.CNPGOLDEN_API_KEY) headers['X-API-Key'] = process.env.CNPGOLDEN_API_KEY;

const resposta = await fetch(`${API}/cnpj?cnpj=${cnpj}`, { headers });
const corpo = await resposta.json().catch(() => ({}));
if (!resposta.ok) {
  console.error(`A API respondeu ${resposta.status}. ${corpo.message ?? ''}`);
  process.exitCode = 1;
} else {
  const e = corpo.data;
  console.log(`${e.razao_social} (${e.tipo_estabelecimento})`);
  console.log(`Ativa: ${e.situacao === '02' ? 'sim' : 'não'}`);
  console.log(`Atividade: ${e.cnae_principal} - ${e.atividade_principal}`);
  console.log(`Cidade: ${e.municipio}/${e.uf}`);
}
