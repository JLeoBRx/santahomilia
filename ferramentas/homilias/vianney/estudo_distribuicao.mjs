/**
 * Etapa 3 de São João Maria Vianney, tarefa 3-01: estudo da distribuição no calendário.
 *
 * Lê dados/homilias/vianney/estudo-distribuicao.json (classes, dias antigos, celebrações de hoje,
 * decisões pendentes), calcula as correspondências pela leitura com os limiares do site
 * (os mesmos de São Gregório e de Santo Antônio) e gera dados/homilias/vianney/ESTUDO-DISTRIBUICAO.md.
 * Nada é aplicado ao site: é um levantamento para as decisões do responsável.
 *
 *   node ferramentas/homilias/vianney/estudo_distribuicao.mjs gerar     escreve o .md
 *   node ferramentas/homilias/vianney/estudo_distribuicao.mjs conferir  confere os dados e o .md (sai com 1 se houver erro)
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { versiculos, intersecao } from '../referencias.mjs';
import { evangelhosDoLecionario, descreverChave } from '../lecionario.mjs';
import { medir } from '../aplicar_distribuicao.mjs';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..', '..');
const V = path.join(RAIZ, 'dados', 'homilias', 'vianney');
const ler = (p) => JSON.parse(fs.readFileSync(path.join(RAIZ, p), 'utf8'));
const md = (s) => String(s ?? '').replace(/\|/g, '\\|').replace(/\n+/g, ' ');
const pct = (x) => `${Math.round(x * 100)}%`;
export const ARQ_MD = path.join(V, 'ESTUDO-DISTRIBUICAO.md');

const CLASSES = {
  A: 'A mesma celebração existe hoje',
  B: 'Domingo do Advento ou da Quaresma que existe hoje com o mesmo nome',
  B2: 'O mesmo domingo existe hoje com outro nome ou número',
  C: 'Domingo que não existe mais',
  D: 'Festa mudada, suprimida ou sem data fixa',
  E: 'Sem ocasião no título',
};
// nomes que o lecionario.mjs não resolve (só os que aparecem neste estudo)
const nome = (chave, SAN) => {
  const m = chave.match(/^santo:transfiguracao-([ABC])-domingo$/);
  return m ? `Transfiguração do Senhor (06/08), quando cai em domingo, Ano ${m[1]}` : descreverChave(chave, SAN);
};
const ehDomingo = (chave) => /domingo|^divinamisericordia|^santissimatrindade|^cristorei|^sagradafamilia|^batismo|^ascensao|^corpuschristi|^pentecostes|^pascoa|^epifania/.test(chave);

export function estudo() {
  const E = ler('dados/homilias/vianney/estudo-distribuicao.json');
  const CAT = ler('dados/homilias/vianney/catalogo.json').sermoes;
  const REF = ler('dados/leituras/indice.json');
  const SAN = ler('dados/calendario/santoral.json');
  const lim = E.limiares_da_leitura;
  const EV = evangelhosDoLecionario(REF);
  const erros = [];
  // correspondências pela leitura de cada dia antigo
  const dias = {};
  for (const [k, d] of Object.entries(E.dias_antigos)) {
    const plenas = [];
    let parciais = 0;
    for (const { chave, ref } of EV) {
      const m = medir(d.evangelho, ref, lim);
      if (m.forca === 'plena') plenas.push({ chave, desc: nome(chave, SAN), ref, doAntigo: m.daHomilia, doDia: m.doDia, domingo: ehDomingo(chave) });
      else if (m.forca === 'parcial') parciais++;
    }
    if (!versiculos(d.evangelho).size) erros.push(`${k}: Evangelho sem versículos (${d.evangelho})`);
    dias[k] = { ...d, plenas, parciais };
  }
  // sermões
  const ids = new Set([...SAN.fixas.map((x) => x.id), ...Object.keys(SAN.moveis)]);
  const chaves = Object.keys(REF.conjuntos);
  const existe = (c) => ids.has(c) || chaves.some((k) => k === c || k.startsWith(`${c}-`) || k === `santo:${c}`);
  if (E.sermoes.length !== CAT.length) erros.push(`${E.sermoes.length} sermões no estudo, ${CAT.length} no catálogo`);
  for (const s of CAT) if (!E.sermoes.some((x) => x.codigo === s.codigo)) erros.push(`${s.codigo}: fora do estudo`);
  const sermoes = E.sermoes.map((s) => {
    const x = { ...s };
    if (!CLASSES[s.classe]) erros.push(`${s.codigo}: classe ${s.classe}`);
    if (['B', 'B2', 'C'].includes(s.classe) && !dias[s.dia_antigo]) erros.push(`${s.codigo}: dia antigo ${s.dia_antigo} sem Evangelho`);
    if (['A', 'B', 'B2'].includes(s.classe) && !existe(s.celebracao_de_hoje)) erros.push(`${s.codigo}: celebração de hoje «${s.celebracao_de_hoje}» não está no calendário nem no lecionário`);
    if (['C', 'D', 'E'].includes(s.classe) && s.celebracao_de_hoje) erros.push(`${s.codigo}: classe ${s.classe} com celebração de hoje`);
    if (['D', 'E'].includes(s.classe) && !E.decisoes_pendentes.some((p) => p.sermoes.includes(s.codigo))) erros.push(`${s.codigo}: sem decisão pendente`);
    if (s.dia_antigo && dias[s.dia_antigo]) {
      const ev = versiculos(dias[s.dia_antigo].evangelho), ep = versiculos(s.epigrafe);
      x.epigrafe_no_evangelho = ep.size > 0 && intersecao(ep, ev).size === ep.size;
    }
    return x;
  });
  for (const p of E.decisoes_pendentes) {
    for (const c of p.sermoes) if (!sermoes.some((s) => s.codigo === c && (s.classe === p.classe))) erros.push(`${p.id}: ${c} não é da classe ${p.classe}`);
    if (!p.opcoes.some((o) => o.id === p.recomendacao)) erros.push(`${p.id}: recomendação sem opção`);
  }
  // decisões do responsável (uma por decisão pendente, numa das opções)
  const DEC = Object.fromEntries((E.decisoes ?? []).map((x) => [x.id, x]));
  for (const x of E.decisoes ?? []) {
    const p = E.decisoes_pendentes.find((q) => q.id === x.id);
    if (!p) erros.push(`decisão ${x.id} sem pergunta`);
    else if (!p.opcoes.some((o) => o.id === x.opcao)) erros.push(`decisão ${x.id}: opção ${x.opcao} não existe`);
  }
  if (E.decisoes && E.decisoes.length !== E.decisoes_pendentes.length) erros.push(`${E.decisoes.length} decisões para ${E.decisoes_pendentes.length} perguntas`);
  // conferência dos Evangelhos em missais do século XIX
  const X = E.conferencia_seculo_xix;
  if (X) {
    const eds = X.edicoes.map((e) => e.id);
    for (const k of Object.keys(E.dias_antigos)) {
      const c = X.dias[k];
      if (!c) { erros.push(`${k}: sem conferência no século XIX`); continue; }
      if (!eds.some((e) => c[e] === true) && !(c.lido_a_mao && eds.includes(c.lido_a_mao.edicao))) erros.push(`${k}: Evangelho não conferido no século XIX`);
    }
    for (const k of Object.keys(X.dias)) if (!E.dias_antigos[k]) erros.push(`${k}: conferido mas não está nos dias antigos`);
  }
  for (const k of ['B', 'B2', 'C']) for (const s of sermoes.filter((x) => x.classe === k)) if (!dias[s.dia_antigo].plenas.length && k === 'C') erros.push(`${s.codigo}: nenhum dia de hoje lê o Evangelho de ${s.dia_antigo}`);
  // classe B, opção (b) da P1: em que anos do mesmo domingo o Evangelho de hoje é o de então
  const anosB = {};
  for (const s of sermoes.filter((x) => ['B', 'B2'].includes(x.classe))) {
    const base = s.celebracao_de_hoje;
    anosB[s.codigo] = dias[s.dia_antigo].plenas.filter((p) => p.chave === base || p.chave.startsWith(`${base}-`)).map((p) => p.chave.replace(`${base}-`, ''));
  }
  return { E, sermoes, dias, anosB, erros, SAN, DEC };
}

function gerar({ E, sermoes, dias, anosB, SAN, DEC }) {
  const L = [];
  const por = (k) => sermoes.filter((s) => s.classe === k);
  const cab = (s) => md(s.cabecalho_pt.join(' — '));
  const plenas = (d, soDomingo) => (soDomingo ? d.plenas.filter((p) => p.domingo) : d.plenas);
  L.push('# Estudo da distribuição dos sermões de São João Maria Vianney no calendário (Etapa 3, tarefa 3-01)', '',
    '> Gerado por `ferramentas/homilias/vianney/estudo_distribuicao.mjs` a partir de `dados/homilias/vianney/estudo-distribuicao.json`. Não edite à mão.', '',
    (Object.keys(DEC).length
      ? `**Situação:** estudo concluído; decisões P1 a P10 tomadas pelo responsável (${md(E.decisoes[0].aprovacao)}). Nada aplicado ao site: a aplicação, com prévia e aprovação antes do merge, depende de nova autorização.`
      : '**Situação:** estudo, sem nada aplicado ao site. As decisões P1 a P10 são do responsável; depois delas vem a aplicação, com prévia e aprovação antes do merge.'), '',
    '## Critério do responsável', '', `> ${md(E.criterio_do_responsavel)}`, '', `Ficou para estudar: ${md(E.a_estudar)}.`, '',
    `Autorização: ${md(E.autorizacao)}.`, '',
    '## Fontes', '',
    `- **Ocasião:** ${md(E.fontes.ocasiao)}.`,
    `- **Evangelho dos domingos antigos:** ${md(E.fontes.evangelho_dos_domingos_antigos.obra)}; ${md(E.fontes.evangelho_dos_domingos_antigos.exemplar)}. ${md(E.fontes.evangelho_dos_domingos_antigos.como)}.`,
    `- **Vulgata:** ${md(E.fontes.vulgata.obra)}; ${md(E.fontes.vulgata.exemplar)}.`,
    `- **Calendário de hoje:** ${md(E.fontes.calendario_de_hoje)}.`, `- **Leituras de hoje:** ${md(E.fontes.leituras_de_hoje)}.`,
    `- **Correspondência pela leitura:** ${md(E.limiares_da_leitura.origem)}: (a) ao menos ${pct(E.limiares_da_leitura.cobre_a_homilia)} do Evangelho antigo é lido no dia; ou (b) ao menos ${pct(E.limiares_da_leitura.cobre_o_dia)} do Evangelho do dia está no antigo, e ele tem ao menos ${E.limiares_da_leitura.minimo_de_versiculos_do_dia} versículos ou cobre ao menos metade do antigo.`, '',
    '**Limites.**', '', ...E.limites.map((x) => `- ${md(x)}`), '');
  L.push('## Resumo', '', '| Classe | O que é | Sermões | Decisão |', '|---|---|---|---|');
  const dec = { A: '— (vai para a celebração)', B: 'P1', B2: 'P2', C: 'P3', D: 'P4 a P9', E: 'P10' };
  for (const k of Object.keys(CLASSES)) L.push(`| ${k} | ${CLASSES[k]} | ${por(k).length} (${por(k).map((s) => s.codigo).join(', ')}) | ${dec[k]} |`);
  L.push(`| | **Total** | **${sermoes.length}** | |`, '');
  // A
  L.push('## Classe A — a mesma celebração existe hoje', '', 'Sem decisão: o sermão vai para a celebração do seu título.', '', '| Sermão | Título | Celebração no calendário do site |', '|---|---|---|');
  const nomeCel = (id) => { const f = SAN.fixas.find((x) => x.id === id); return f ? `${f.nome} (${f.data.split('-').reverse().join('/')})` : SAN.moveis[id]?.nome ?? id; };
  for (const s of por('A')) L.push(`| ${s.codigo} | ${cab(s)} | ${md(nomeCel(s.celebracao_de_hoje))} (\`${s.celebracao_de_hoje}\`) |`);
  L.push('');
  // B e B2
  for (const [k, t, p] of [['B', 'Classe B — domingos do Advento e da Quaresma que existem hoje com o mesmo nome', 'P1'], ['B2', 'Classe B2 — o mesmo domingo existe hoje com outro nome ou número', 'P2']]) {
    L.push(`## ${t}`, '', `Decisão ${p}. A coluna «Pela leitura» mostra os anos em que o Evangelho de hoje desse domingo é o do Missal antigo (opção b) e os outros dias que o leem.`, '',
      '| Sermão | Título | Dia antigo e Evangelho | Domingo de hoje (opção a) | Pela leitura: anos desse domingo | Outros dias que leem o Evangelho |', '|---|---|---|---|---|---|');
    for (const s of por(k)) {
      const d = dias[s.dia_antigo];
      const outros = d.plenas.filter((x) => !(x.chave === s.celebracao_de_hoje || x.chave.startsWith(`${s.celebracao_de_hoje}-`))).map((x) => md(x.desc));
      L.push(`| ${s.codigo} | ${cab(s)} | ${md(d.nome)}: ${d.evangelho} | \`${s.celebracao_de_hoje}\` (anos A, B e C) | ${anosB[s.codigo].length ? anosB[s.codigo].map((a) => `Ano ${a}`).join(', ') : 'nenhum'} | ${outros.join('; ') || '—'} |`);
    }
    L.push('');
  }
  // C
  const C = por('C');
  const nA = C.reduce((n, s) => n + plenas(dias[s.dia_antigo]).length, 0);
  const soDom = (d) => (plenas(d, true).length ? plenas(d, true) : d.plenas);
  const nB = C.reduce((n, s) => n + soDom(dias[s.dia_antigo]).length, 0);
  const semDom = [...new Set(C.map((s) => s.dia_antigo))].filter((k) => !plenas(dias[k], true).length);
  L.push('## Classe C — domingos que não existem mais', '', `Decisão P3. ${C.length} sermões de ${new Set(C.map((s) => s.dia_antigo)).size} domingos antigos; todos têm ao menos um dia de hoje que lê o mesmo Evangelho.`, '',
    `- Opção (a), todos os dias: ${nA} ligações (sermão × dia).`,
    `- Opção (b), só domingos quando houver: ${nB} ligações; ${semDom.length} domingos antigos só têm dia de semana (${semDom.map((k) => md(dias[k].nome)).join('; ')}).`, '',
    '| Dia antigo | Evangelho (Missal de 1962) | Sermões | Dias de hoje que leem o Evangelho |', '|---|---|---|---|');
  for (const k of Object.keys(dias)) {
    const ss = C.filter((s) => s.dia_antigo === k);
    if (!ss.length) continue;
    const d = dias[k];
    L.push(`| ${md(d.nome)} | ${d.evangelho} | ${ss.map((s) => `${s.codigo} (${md(s.cabecalho_pt.slice(1).join(' — ') || '—')})`).join('; ')} | ${d.plenas.map((x) => `${md(x.desc)} [${x.ref}]${x.domingo ? ' **(domingo)**' : ''}`).join('; ')} |`);
  }
  L.push('');
  // D e E
  L.push('## Classes D e E — festas mudadas, suprimidas ou sem data, e sermões sem ocasião', '', '| Sermão | Título | Classe | Decisão |', '|---|---|---|---|');
  for (const s of [...por('D'), ...por('E')]) L.push(`| ${s.codigo} | ${cab(s)} | ${s.classe} | ${E.decisoes_pendentes.find((p) => p.sermoes.includes(s.codigo)).id} |`);
  L.push('');
  // Epígrafe
  const comDia = sermoes.filter((s) => s.dia_antigo);
  const dentro = comDia.filter((s) => s.epigrafe_no_evangelho);
  L.push('## Epígrafe e Evangelho do dia', '', `Em ${dentro.length} dos ${comDia.length} sermões com dia antigo, a epígrafe está dentro do Evangelho desse dia no Missal de 1962: ${dentro.map((s) => s.codigo).join(', ')}.`, '',
    `Nos outros ${comDia.length - dentro.length}, a epígrafe é de outro texto (o critério manda seguir o título): ${comDia.filter((s) => !s.epigrafe_no_evangelho).map((s) => `${s.codigo} (${s.epigrafe ?? 'sem referência'})`).join(', ')}.`, '');
  // Conferência no século XIX
  const X = E.conferencia_seculo_xix;
  if (X) {
    const eds = X.edicoes.map((e) => e.id);
    L.push('## Conferência num missal do século XIX', '', `Tarefa ${X.tarefa} (${X.data}): ${md(X.por_que)}.`, '',
      ...X.edicoes.map((e) => `- **${e.id}:** ${md(e.obra)}; ${md(e.exemplar)}.`), '', md(X.como), '', `**Resultado:** ${md(X.resultado)}.`, '',
      `| Dia antigo | Evangelho | ${eds.join(' | ')} | Lido no texto |`, `|---|---|${eds.map(() => '---|').join('')}---|`);
    for (const [k, d] of Object.entries(dias)) {
      const c = X.dias[k];
      L.push(`| ${md(d.nome)} | ${d.evangelho} | ${eds.map((e) => (c[e] ? 'início e fim' : '—')).join(' | ')} | ${c.lido_a_mao ? `${c.lido_a_mao.edicao}: ${md(c.lido_a_mao.o_que)}` : '—'} |`);
    }
    L.push('');
  }
  // Decisões
  L.push(Object.keys(DEC).length ? '## Decisões do responsável' : '## Decisões pendentes (do responsável)', '');
  for (const p of E.decisoes_pendentes) {
    L.push(`### ${p.id} — ${md(p.pergunta)}`, '', `Sermões: ${p.sermoes.join(', ')}.`, '');
    for (const o of p.opcoes) L.push(`- (${o.id}) ${md(o.texto)}${o.id === p.recomendacao ? ' **Recomendada.**' : ''}`);
    L.push('', `Por quê: ${md(p.porque)}`, '');
    if (DEC[p.id]) L.push(`**Decidido (${DEC[p.id].data}):** opção (${DEC[p.id].opcao}).`, '');
  }
  L.push('## Observações (sem decisão, salvo indicação do responsável)', '', ...E.observacoes.map((x) => `- ${md(x)}`), '');
  L.push('## Os 85 sermões', '', '| Sermão | Tomo | Título | Epígrafe | Classe | Dia antigo | Celebração de hoje | Decisão |', '|---|---|---|---|---|---|---|---|');
  for (const s of sermoes) {
    const p = E.decisoes_pendentes.find((q) => q.sermoes.includes(s.codigo));
    L.push(`| ${s.codigo} | ${s.tomo} | ${cab(s)} | ${s.epigrafe ?? '—'} | ${s.classe} | ${s.dia_antigo ? md(dias[s.dia_antigo].nome) : '—'} | ${s.celebracao_de_hoje ? `\`${s.celebracao_de_hoje}\`` : '—'} | ${p ? p.id : '—'} |`);
  }
  L.push('');
  return L.join('\n');
}

export function montar() { const r = estudo(); return { ...r, md: gerar(r) }; }

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const cmd = process.argv[2];
  const r = montar();
  if (cmd === 'gerar') { fs.writeFileSync(ARQ_MD, r.md); }
  else if (cmd === 'conferir') {
    if (!fs.existsSync(ARQ_MD) || fs.readFileSync(ARQ_MD, 'utf8') !== r.md) r.erros.push('ESTUDO-DISTRIBUICAO.md desatualizado: rode «gerar»');
  } else { console.error('uso: estudo_distribuicao.mjs gerar|conferir'); process.exit(2); }
  for (const e of r.erros) console.log('ERRO', e);
  const n = (k) => r.sermoes.filter((s) => s.classe === k).length;
  console.log(`3-01: ${r.sermoes.length} sermões (A ${n('A')}, B ${n('B')}, B2 ${n('B2')}, C ${n('C')}, D ${n('D')}, E ${n('E')}); ${Object.keys(r.dias).length} dias antigos; ${r.E.decisoes_pendentes.length} decisões pendentes | erros: ${r.erros.length}`);
  process.exit(r.erros.length ? 1 : 0);
}
