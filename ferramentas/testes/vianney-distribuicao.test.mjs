/**
 * São João Maria Vianney, Etapa 3 (distribuição no calendário).
 * 3-01 e 3-02: confere os dados do estudo, as correspondências pela leitura recalculadas, as
 * decisões e o documento gerado.
 * 2-02 e 3-03: confere a integração ao site e a distribuição (em prévia e, depois da autorização
 * expressa do responsável, publicadas), com dias esperados escritos à mão a partir das decisões.
 */
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as dados from '../../js/dados.js';
import { CalendarioLiturgico } from '../../js/liturgical-calendar.js';
import * as LD from '../../js/leituras.js';
import * as HM from '../../js/homilias.js';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const V = path.join(RAIZ, 'dados', 'homilias', 'vianney');
const ARQ = path.join(V, 'estudo-distribuicao.json');
const ler = (p) => JSON.parse(fs.readFileSync(path.join(RAIZ, p), 'utf8'));

describe('Vianney, Etapa 3: estudo da distribuição (3-01)', { skip: !fs.existsSync(ARQ) }, async () => {
  const { montar, ARQ_MD } = await import('../homilias/vianney/estudo_distribuicao.mjs');
  const R = montar();
  const S = Object.fromEntries(R.sermoes.map((s) => [s.codigo, s]));

  test('dados coerentes e documento atualizado', () => {
    assert.deepEqual(R.erros, []);
    assert.equal(fs.readFileSync(ARQ_MD, 'utf8'), R.md, 'rode: node ferramentas/homilias/vianney/estudo_distribuicao.mjs gerar');
  });

  test('os 85 sermões do catálogo, cada um numa classe', () => {
    const CAT = ler('dados/homilias/vianney/catalogo.json').sermoes;
    assert.deepEqual(R.sermoes.map((s) => s.codigo), CAT.map((s) => s.codigo));
    const n = {};
    for (const s of R.sermoes) n[s.classe] = (n[s.classe] || 0) + 1;
    assert.deepEqual(n, { A: 16, B: 9, B2: 5, C: 39, D: 7, E: 9 });
    // a classe vem do título: os inéditos com ocasião (v14, v17) entram pela ocasião
    assert.equal(S.v14.classe, 'A');
    assert.equal(S.v17.classe, 'B');
    for (const c of ['v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85']) assert.equal(S[c].classe, 'E', c);
  });

  test('Evangelhos dos domingos antigos e correspondências pela leitura', () => {
    assert.equal(Object.keys(R.dias).length, 37);
    const d = R.dias;
    assert.equal(d.PENT3.evangelho, 'Lc 15,1-10');
    assert.equal(d.PENT7.evangelho, 'Mt 7,15-21');
    assert.equal(d.PENT23.evangelho, 'Mt 9,18-26');
    assert.equal(d.SEXA.evangelho, 'Lc 8,4-15');
    // os 26 domingos antigos da classe C têm todos ao menos um dia de hoje
    const diasC = new Set(R.sermoes.filter((s) => s.classe === 'C').map((s) => s.dia_antigo));
    assert.equal(diasC.size, 26);
    for (const k of diasC) assert.ok(d[k].plenas.length > 0, k);
    assert.ok(d.PENT3.plenas.some((p) => p.chave === 'TC-24-domingo-C'));
    assert.ok(d.PENT11.plenas.some((p) => p.chave === 'TC-23-domingo-B'));
    assert.deepEqual(d.PENT7.plenas.map((p) => p.chave), ['TC-12-quarta-I', 'TC-12-quarta-II']);
    // o que a P1 afirma: pela leitura, Advento e 4º da Quaresma sem ano; 1º e 2º da Quaresma só no Ano A
    for (const c of ['v01', 'v02', 'v03', 'v04', 'v18', 'v19']) assert.deepEqual(R.anosB[c], [], c);
    for (const c of ['v15', 'v16', 'v17']) assert.deepEqual(R.anosB[c], ['A'], c);
    assert.deepEqual(R.anosB.v23, ['A', 'B', 'C']);
  });

  test('decisões pendentes: todas as classes B a E cobertas, uma recomendação por decisão', () => {
    const P = R.E.decisoes_pendentes;
    assert.deepEqual(P.map((p) => p.id), ['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'P10']);
    for (const s of R.sermoes) if (s.classe !== 'A') assert.equal(P.filter((p) => p.sermoes.includes(s.codigo)).length, 1, s.codigo);
    for (const s of R.sermoes) if (s.classe === 'A') assert.ok(!P.some((p) => p.sermoes.includes(s.codigo)), s.codigo);
    for (const p of P) assert.ok(p.opcoes.some((o) => o.id === p.recomendacao), p.id);
    assert.match(R.E.autorizacao, /«Iniciar estudo Etapa 3»/);
    assert.match(R.md, /O v42 tem o título do 11º domingo/);
  });

  test('decisões do responsável: P1 a P10 na opção recomendada, com a aprovação', () => {
    const D = R.E.decisoes;
    assert.deepEqual(D.map((x) => x.id), R.E.decisoes_pendentes.map((p) => p.id));
    for (const x of D) {
      assert.equal(x.opcao, R.E.decisoes_pendentes.find((p) => p.id === x.id).recomendacao, x.id);
      assert.match(x.aprovacao, /^«Aprovo simm» \(responsável, 2026-12-23\)/);
    }
    assert.equal((R.md.match(/^\*\*Decidido \(2026-12-23\):\*\* opção \(a\)\.$/gm) || []).length, 10);
  });

  test('Evangelhos conferidos em missais do século XIX (3-02)', () => {
    const X = R.E.conferencia_seculo_xix;
    assert.deepEqual(X.edicoes.map((e) => e.id), ['1835', '1853']);
    assert.deepEqual(Object.keys(X.dias), Object.keys(R.E.dias_antigos));
    const lidos = Object.entries(X.dias).filter(([, c]) => !c['1835'] && !c['1853']).map(([k]) => k);
    assert.deepEqual(lidos, ['EPI3', 'QUA2', 'PENT2', 'PENT9', 'PENT17', 'PENT20']);
    for (const k of lidos) assert.match(X.dias[k].lido_a_mao.o_que, /«/, k);
    assert.match(R.md, /## Conferência num missal do século XIX/);
  });

  test('o site não lê o estudo; o registro guarda as tarefas 3-01 a 3-03 e a publicação', () => {
    for (const f of fs.readdirSync(path.join(RAIZ, 'js'))) assert.ok(!fs.readFileSync(path.join(RAIZ, 'js', f), 'utf8').includes('estudo-distribuicao'), f);
    const E3 = ler('dados/homilias/vianney/registro-editorial.json').etapas.etapa_3;
    assert.match(E3.estado, /^concluída e publicada: .*decisões P1 a P10 aprovadas .*em prévia e publicadas em 2026-12-23, com autorização expressa do responsável; o site ainda precisa de revisão humana$/);
    // a prévia, antes da publicação, continua no histórico
    assert.match(E3.historico_do_estado.at(-1), /em prévia no site .*a publicação aguarda a autorização do responsável; nada publicado$/);
    assert.equal(E3.tarefas.find((t) => t.id === '3-01').estudo, 'ESTUDO-DISTRIBUICAO.md');
    assert.deepEqual(E3.tarefas.map((t) => t.id).slice(0, 3), ['3-01', '3-02', '3-03']);
    assert.match(E3.historico_do_estado.at(-2), /aguarda a autorização do responsável; nada aplicado ao site$/);
    assert.match(E3.tarefas.find((t) => t.id === '3-03').publicacao.aprovacao, /^«pode merger e publicar oficialmente» \(responsável, 2026-12-23\)/);
  });
});

const DIST_ARQ = path.join(V, 'distribuicao.json');
describe('Vianney, Etapa 3: integração e distribuição no site (2-02, 3-03)', { skip: !fs.existsSync(DIST_ARQ) }, async () => {
  const { montarDistribuicao } = await import('../homilias/vianney/montar_distribuicao.mjs');
  const DIST = ler('dados/homilias/vianney/distribuicao.json');
  const INDICE = ler('dados/homilias/indice.json');
  const H = INDICE.homilias.filter((h) => h.obra === 'vianney-sermons');
  const porCod = new Map(H.map((h) => [h.codigo, h]));
  dados.definirCarregador(async (c) => { try { return fs.readFileSync(path.join(RAIZ, c), 'utf8'); } catch { return null; } });
  await LD.iniciar();
  const cal = new CalendarioLiturgico(ler('dados/calendario/santoral.json'));
  const doDia = (iso, previa = true) => {
    HM.definirPrevia(previa);
    const d = cal.dia(iso);
    const ids = new Set();
    for (const op of [null, ...d.opcoes.map((o) => o.id)]) for (const x of HM.homiliasDoDia(LD.resolver(d, op), INDICE)) if (x.homilia.obra === 'vianney-sermons') ids.add(x.homilia.codigo);
    HM.definirPrevia(false);
    return [...ids].sort();
  };

  test('distribuicao.json é o que as decisões aprovadas dão (montar_distribuicao.mjs)', () => {
    assert.equal(fs.readFileSync(DIST_ARQ, 'utf8'), JSON.stringify(montarDistribuicao(), null, 1) + '\n', 'rode: node ferramentas/homilias/vianney/montar_distribuicao.mjs');
    assert.equal(DIST.estado_da_publicacao, 'publicada');
    assert.match(DIST.autorizacao, /^«Autorizar prévia» \(responsável, 2026-12-23\)/);
    assert.equal(DIST.publicacao.data, '2026-12-23');
    assert.match(DIST.publicacao.aprovacao, /«pode merger e publicar oficialmente»/);
    assert.match(DIST.publicacao.fora_da_publicacao, /textos de abertura/);
    assert.deepEqual(DIST.decisoes.map((d) => d.opcao), Array(10).fill('a'));
  });

  test('os 85 sermões no índice, todos publicados, com a tradução e o autor', () => {
    assert.deepEqual(H.map((h) => h.codigo), Array.from({ length: 85 }, (_, i) => `v${String(i + 1).padStart(2, '0')}`));
    assert.deepEqual([...new Set(H.map((h) => h.estado))], ['publicada']);
    // os dois textos de abertura de 1893 não entram no site
    assert.ok(!H.some((h) => /v00/.test(h.codigo) || /v00/.test(h.arquivo)));
    for (const h of H) assert.ok(fs.existsSync(path.join(RAIZ, 'dados', `${h.arquivo}.txt`)), h.codigo);
    assert.equal(INDICE.obras['vianney-sermons'].autor, 'joao-maria-vianney');
    assert.equal(INDICE.autores['joao-maria-vianney'].memoria, '4 de agosto');
    assert.match(INDICE.obras['vianney-sermons'].traducao.revisao_humana, /revisão humana independente/);
    assert.ok(!/recursos/i.test(JSON.stringify(INDICE.obras['vianney-sermons'])));
    const n = (x) => H.filter((h) => h.situacao === x).map((h) => h.codigo);
    assert.deepEqual(n('catalogo'), ['v27', 'v64', 'v66', 'v75', 'v76', 'v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85']);
    for (const c of n('catalogo')) assert.ok(porCod.get(c).motivo_catalogo && !porCod.get(c).correspondencias.length, c);
    assert.equal(n('calendario').length, 71);
  });

  test('publicados: aparecem sem a prévia (catálogo e dias), e nada fica em prévia', () => {
    HM.definirPrevia(false);
    assert.ok(H.every(HM.visivel));
    assert.equal(H.filter(HM.visivel).length, 85);
    assert.ok(!INDICE.homilias.some((h) => h.estado === 'previa'), 'nada deve ficar em prévia');
    assert.deepEqual(doDia('2026-11-29', false), ['v01', 'v02']);
    assert.deepEqual(doDia('2027-11-04', false).filter((c) => ['v31', 'v32'].includes(c)), ['v31', 'v32']);
  });

  test('pela celebração (P1, P2, P6, P9 e classe A): os dias esperados', () => {
    // escritos à mão: datas do calendário de 2027 e 2034 (1º de janeiro de 2034 é domingo)
    const esperado = {
      '2026-12-25': ['v05', 'v06'], '2027-01-03': ['v07', 'v08'], '2027-02-10': ['v14'], '2027-02-14': ['v15', 'v16'], '2027-02-21': ['v17'],
      '2027-03-07': ['v18', 'v19'], '2027-03-14': ['v20'], '2027-03-25': ['v21'], '2027-03-26': ['v22'], '2027-04-04': ['v23'],
      '2027-04-11': ['v24'], '2027-04-18': ['v25'], '2027-05-02': ['v26'], '2027-06-24': ['v65'], '2027-08-15': ['v67'],
      '2027-09-08': ['v68'], '2027-10-07': ['v69'], '2027-11-02': ['v73', 'v74'], '2027-12-05': ['v03'], '2027-12-19': ['v04'],
      '2034-01-01': ['v07'], '2034-01-08': ['v08'],
    };
    for (const [iso, l] of Object.entries(esperado)) assert.deepEqual(doDia(iso).filter((c) => l.includes(c) || ['v07', 'v08'].includes(c)), l, iso);
    // o domingo de Ramos não recebe o sermão do domingo da Paixão (P2)
    assert.ok(!doDia('2027-03-21').includes('v20'));
    // v07 só no primeiro domingo de janeiro
    assert.ok(HM.primeiroDomingoDeJaneiro('2034-01-01') && !HM.primeiroDomingoDeJaneiro('2034-01-08') && !HM.primeiroDomingoDeJaneiro('2027-01-04'));
    // classe A: celebração do título
    for (const [c, cel] of [['v28', 'ascensaodosenhor'], ['v29', 'corpuschristi'], ['v70', 'anjos'], ['v71', 'todosossantos'], ['v72', 'todosossantos']]) {
      assert.deepEqual(porCod.get(c).correspondencias.map((x) => x.celebracao), [cel], c);
    }
    // P2: a nota sobre o nome antigo vai junto
    assert.match(porCod.get('v20').correspondencias[0].observacao_historica, /5º domingo da Quaresma/);
    assert.match(porCod.get('v69').correspondencias[0].observacao_historica, /7 de outubro/);
  });

  test('pelo Evangelho do domingo de então (P3): todos os dias que o leem, e só eles', () => {
    assert.deepEqual(porCod.get('v31').correspondencias.map((c) => c.leituras), ['TC-24-domingo-C', 'TC-31-quinta-I', 'TC-31-quinta-II', 'scj-C']);
    assert.deepEqual(porCod.get('v62').correspondencias.map((c) => c.leituras), ['TC-29-domingo-A']);
    assert.deepEqual(doDia('2027-11-04').filter((c) => ['v31', 'v32'].includes(c)), ['v31', 'v32']);
    assert.deepEqual(doDia('2028-06-23').filter((c) => ['v31', 'v32'].includes(c)), ['v31', 'v32']);
    for (const h of H) for (const c of h.correspondencias.filter((x) => x.tipo === 'biblica')) {
      assert.match(c.descricao, /não foi pregado para este dia/, `${h.codigo} × ${c.leituras}`);
      assert.equal(DIST.sermoes.find((s) => s.codigo === h.codigo).classe, 'C', h.codigo);
    }
    // nenhum sermão de outra classe vai para um dia só pela leitura
    for (const s of DIST.sermoes.filter((x) => x.classe !== 'C')) assert.ok(!s.biblicas, s.codigo);
  });

  test('a página lê o formato da tradução: cabeçalho, epígrafe, parágrafos e notas', async () => {
    HM.definirPrevia(true);
    for (const h of H) {
      const txt = fs.readFileSync(path.join(RAIZ, 'dados', `${h.arquivo}.txt`), 'utf8');
      const t = await HM.carregarTexto(h);
      assert.equal(t.formato, 'vianney');
      assert.equal(t.paragrafos.length, (txt.match(/^@paragrafo /gm) || []).length, h.codigo);
      assert.equal(t.notas.length, (txt.match(/^@nota(-sem-chamada)? /gm) || []).length, h.codigo);
      assert.ok(t.cabecalho.length >= 1, h.codigo);
      for (const n of t.notas) assert.ok(['nota da edição de 1883', 'nota da edição de 1893', 'nota do projeto'].includes(n.rotulo), `${h.codigo}: ${n.origem}`);
      // as chamadas viram partes, sem perder texto
      for (const p of t.paragrafos) assert.equal(HM.partesComNotas(p.texto).map((x) => (x.nota ? `[^${x.nota}]` : x.texto)).join(''), p.texto);
    }
    HM.definirPrevia(false);
  });
});
