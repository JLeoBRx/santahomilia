/**
 * São João Maria Vianney, Etapa 3 (distribuição no calendário), tarefa 3-01: estudo.
 * Confere os dados do estudo, as correspondências pela leitura recalculadas e o documento
 * gerado, e que nada foi aplicado ao site enquanto as decisões P1 a P10 estão pendentes.
 */
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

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

  test('nada aplicado ao site: sem distribuição de Vianney, sem Vianney no índice das homilias', () => {
    assert.ok(!fs.existsSync(path.join(V, 'distribuicao.json')));
    assert.ok(!JSON.stringify(ler('dados/homilias/indice.json')).includes('vianney'));
    for (const f of fs.readdirSync(path.join(RAIZ, 'js'))) assert.ok(!fs.readFileSync(path.join(RAIZ, 'js', f), 'utf8').includes('estudo-distribuicao'), f);
    const E3 = ler('dados/homilias/vianney/registro-editorial.json').etapas.etapa_3;
    assert.match(E3.estado, /decisões P1 a P10 aprovadas .*a aplicação ao site, com a integração \(2-02\), aguarda a autorização do responsável; nada aplicado ao site$/);
    assert.equal(E3.tarefas.find((t) => t.id === '3-01').estudo, 'ESTUDO-DISTRIBUICAO.md');
    assert.deepEqual(E3.tarefas.map((t) => t.id), ['3-01', '3-02']);
  });
});
