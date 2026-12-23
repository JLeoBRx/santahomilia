// Etapa 2 do Vianney: tradução portuguesa dos sermões. Cada sermão traduzido (dados/homilias/vianney/portugues/vNN.txt)
// tem de ter a mesma estrutura do francês revisto pela edição de 1883 (frances/vNN.txt), as chamadas de nota nos mesmos
// lugares, os parênteses de 1883 conservados, o latim da epígrafe intacto, nada de «M.F.» nem de espaçamento francês,
// e uma conferência registrada (revisao-traducao/vNN.json) feita sobre estes mesmos dois textos.
// A ferramenta ferramentas/homilias/vianney/traducao.py faz as mesmas verificações e mede os avisos.
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const RAIZ = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const V = path.join(RAIZ, 'dados', 'homilias', 'vianney');
const ler = (p) => fs.readFileSync(path.join(V, p), 'utf8');
const lerJSON = (p) => JSON.parse(ler(p));
const sha = (t) => crypto.createHash('sha256').update(t, 'utf8').digest('hex');
const REG = lerJSON('registro-editorial.json');
const PT = fs.existsSync(path.join(V, 'portugues')) ? fs.readdirSync(path.join(V, 'portugues')).filter((f) => f.endsWith('.txt')).map((f) => f.slice(0, -4)).sort() : [];

function analisar(texto) {
  const linhas = texto.split('\n');
  const meta = {};
  let i = 0;
  for (; i < linhas.length && linhas[i].trim(); i++) {
    const m = linhas[i].match(/^@(\S+)\s*(.*)$/);
    assert.ok(m, `metadado sem @: ${linhas[i]}`);
    meta[m[1]] = m[2];
  }
  const blocos = [];
  for (const l of linhas.slice(i)) {
    const m = l.match(/^@(\S+)\s*(.*)$/);
    if (m) blocos.push({ tipo: m[1], arg: m[2].trim(), linhas: [] });
    else if (l.trim()) blocos.at(-1).linhas.push(l);
  }
  return { meta, blocos };
}
const chave = (b) => (b.arg ? `${b.tipo} ${b.arg}` : b.tipo);
const chamadas = (t) => [...t.matchAll(/\[\^(\d+)\]/g)].map((m) => m[1]);
const conta = (t, c) => t.split(c).length - 1;

// Fórmulas fixas (oficina/INSTRUCOES-SONNET.md 6.3; FORMULAS em traducao.py): em cada parágrafo ou nota, a forma fixada
// aparece pelo menos tantas vezes quanto a fórmula francesa, e as formas excluídas não aparecem. O \b do JavaScript só
// conhece letras ASCII; aqui a fronteira de palavra conhece as letras acentuadas, como no Python.
const B = '(?<![\\p{L}\\p{N}_])', E = '(?![\\p{L}\\p{N}_])';
const re = (s) => new RegExp(s.replaceAll('<', B).replaceAll('>', E), 'giu');
const FORMULAS = [
  ['«Hélas» → «Ai,»', re('<hélas>'), re('<ai,')],
  ['«Eh bien» → «Pois bem,»', re('<eh bien>'), re('<pois bem,')],
  ['«Eh quoi» → «Como,»', re('<eh quoi>'), re('<como[,!]')],
  ['«gros péché» → «pecado grave»', re('<gros(?:ses)? péchés?'), re('<pecados? (?:mortal |mortais |mais )?graves?>|<graves? pecados?')],
  ['«cabaret» → «taberna»', re('<cabarets?>'), re('<tabernas?>')],
  ['«curé» → «pároco»', re('<curés?>(?! d’Ars)'), re('<párocos?>')],
  ['«Il est rapporté» → «Conta-se»', re('<il est rapporté>'), re('<conta(?:-se)?>|<se conta>')],
  ['«dans la vue de» → «com a intenção de» ou «em vista de»', re('<dans la (?:seule )?vue de>'), re('<intenção de>|<em vista de>')],
];
const EXCLUIDAS = re('<ai!|<pois bem!|<com a (?:só |única )?vista d|<por graça>|<tavernas?>|<soldos?>|<refere-se>|<eh!? quê>|<grandes? pecados? mortais>');
const ANTERIORES = new Set(['v07 paragrafo 1', 'v07 paragrafo 20']); // v07 aprovado antes da regra de «en grâce» (v11)
const formulas = (tipo, tf, tp) => {
  if (!['paragrafo', 'nota'].includes(tipo)) return [];
  const faltam = FORMULAS.filter(([, a, b]) => (tf.match(a) || []).length > (tp.match(b) || []).length).map(([n]) => n);
  return faltam.concat((tp.match(EXCLUIDAS) || []).map((x) => `forma excluída «${x}»`));
};

describe('Vianney, Etapa 2: tradução portuguesa', () => {
  test('registro: etapa 2 iniciada, critérios, um registro por sermão traduzido, e só os traduzidos têm arquivo', () => {
    const E2 = REG.etapas.etapa_2;
    if (!PT.length) {
      assert.ok(!E2.iniciada_em || !E2.traduzidos?.length);
      return;
    }
    assert.equal(E2.iniciada_em, '2026-12-21');
    assert.match(E2.regra_de_commit, /Um commit e push a cada sermão traduzido/);
    assert.equal(E2.tarefas[0].id, '2-01');
    assert.deepEqual(E2.traduzidos.map((t) => t.sermao).sort(), PT);
    for (const t of E2.traduzidos) {
      assert.equal(t.arquivo, `portugues/${t.sermao}.txt`);
      assert.equal(t.conferencia, `revisao-traducao/${t.sermao}.json`);
    }
    assert.match(E2.estado, new RegExp(`traduzidos e conferidos: ${E2.traduzidos.map((t) => t.sermao).join(', ')}$`));
    // critérios e glossário
    const C = ler('TRADUCAO.md');
    for (const s of ['## Base e autoria', '## Como se traduz', '## Citações e referências', '## Glossário (fixo)', '## Verificação de cada sermão', '| M. F. (mes frères) | meus irmãos |']) assert.ok(C.includes(s), s);
    assert.ok(!/recursos/.test(C));
    // piloto aprovado (2026-12-21): critérios valem para todos; o diário das escolhas acompanha cada sermão
    if (E2.tarefas[0].aprovada_em) {
      assert.match(E2.criterios, /aprovados pelo responsável em 2026-12-21/);
      assert.deepEqual(E2.criterios_historico, ['TRADUCAO.md (propostos na 2-01; valem para o piloto até a avaliação do responsável)']);
      assert.match(E2.tarefas[0].avaliacao, /^«Aprovou sim, pode prosseguir\./);
      assert.ok(C.includes('aprovados pelo responsável'));
      const D = ler('DIARIO-DA-TRADUCAO.md');
      assert.ok(D.includes('## Escolhas gerais') && !/recursos/.test(D));
      assert.match(D, /Não substituem uma\s+revisão humana independente/);
      for (const t of E2.traduzidos) {
        const sec = D.split(new RegExp(`^## ${t.sermao} — `, 'm'))[1];
        assert.ok(sec, `diário: falta a entrada de ${t.sermao}`);
        assert.ok(sec.split(/^## /m)[0].includes(`revisao-traducao/${t.sermao}.json`), `diário: ${t.sermao} sem a conferência`);
      }
    }
    // revisão das vírgulas (2-03b): registrada à parte, sem apagar a segunda leitura; cada mudança está no texto
    const t2b = E2.tarefas.find((t) => t.id === '2-03b');
    if (t2b) {
      assert.match(t2b.autorizacao, /^«Pode fazer sim»/);
      for (const cod of t2b.sermoes) {
        const R = JSON.parse(ler(`revisao-traducao/${cod}.json`)), V = R.revisao_das_virgulas;
        if (!V) continue;
        assert.ok(R.mudancas_na_segunda_leitura, `${cod}: a segunda leitura continua registrada`);
        assert.equal(V.tarefa, '2-03b');
        assert.match(V.sha256_traducao_antes, /^[0-9a-f]{64}$/);
        assert.notEqual(V.sha256_traducao_antes, R.sha256_traducao);
        const texto = ler(`portugues/${cod}.txt`);
        for (const m of V.mudancas) assert.ok(texto.includes(m.depois), `${cod} ${m.bloco}: «${m.depois}» não está na tradução`);
        assert.ok(ler('DIARIO-DA-TRADUCAO.md').split(new RegExp(`^## ${cod} — `, 'm'))[1].split(/^## /m)[0].includes('Revisão das vírgulas'), `diário: ${cod} sem a revisão das vírgulas`);
      }
    }
  });

  test('fórmulas fixas: a verificação acusa o que a revisão 1 do lote v29 a v38 acusou e aceita as variantes aprovadas', () => {
    assert.deepEqual(formulas('paragrafo', 'Hélas ! M.F., eh bien ! dans la vue de lui plaire.', 'Ai! meus irmãos, pois bem! com a vista de lhe agradar.'),
      ['«Hélas» → «Ai,»', '«Eh bien» → «Pois bem,»', '«dans la vue de» → «com a intenção de» ou «em vista de»', 'forma excluída «Ai!»', 'forma excluída «pois bem!»', 'forma excluída «com a vista d»']);
    assert.deepEqual(formulas('nota', 'un gros péché ; au cabaret ; le curé', 'um grande pecado; na taverna; o cura'),
      ['«gros péché» → «pecado grave»', '«cabaret» → «taberna»', '«curé» → «pároco»', 'forma excluída «taverna»']);
    assert.deepEqual(formulas('paragrafo', 'Hélas ! Eh bien ! Eh quoi ! un gros péché mortel ; il est rapporté par le Pape ; le Vénérable curé d’Ars',
      'Ai, pois bem, Como! um pecado mortal grave; conta o Papa; o Venerável cura d’Ars'), []);
    assert.deepEqual(formulas('epigrafe', 'Hélas !', 'Ai!'), []);
    assert.deepEqual(formulas('paragrafo', 'un plus gros péché', 'um pecado mais grave'), []); // comparativo (v81, G-09)
  });

  for (const cod of PT) {
    test(`${cod}: fórmulas fixas (6.3) em cada parágrafo e nota`, () => {
      const fr = analisar(ler(`frances/${cod}.txt`)), pt = analisar(ler(`portugues/${cod}.txt`));
      fr.blocos.forEach((f, i) => {
        if (ANTERIORES.has(`${cod} ${chave(f)}`)) return;
        assert.deepEqual(formulas(f.tipo, f.linhas.join('\n'), pt.blocos[i].linhas.join('\n')), [], `${cod} ${chave(f)}`);
      });
    });

    test(`${cod}: mesma estrutura do francês, chamadas e parênteses no lugar, latim intacto, sem «M.F.» nem espaçamento francês`, () => {
      const fr = analisar(ler(`frances/${cod}.txt`)), pt = analisar(ler(`portugues/${cod}.txt`));
      assert.equal(pt.meta.sermao, cod);
      assert.equal(pt.meta.tomo, fr.meta.tomo);
      assert.equal(pt.meta['ordem-no-tomo'], fr.meta['ordem-no-tomo']);
      assert.equal(pt.meta.lingua, 'pt-BR');
      assert.ok(pt.meta.original.startsWith(`frances/${cod}.txt`));
      assert.ok(pt.meta.traducao && pt.meta.conferencia);
      assert.deepEqual(pt.blocos.map(chave), fr.blocos.map(chave), 'blocos');
      fr.blocos.forEach((f, i) => {
        const p = pt.blocos[i], k = chave(f), tf = f.linhas.join('\n'), tp = p.linhas.join('\n');
        if (['cabecalho', 'epigrafe'].includes(f.tipo)) assert.equal(p.linhas.length, f.linhas.length, `${k}: linhas`);
        const latim = f.tipo === 'epigrafe' && f.linhas.length >= 3;
        if (latim) {
          assert.equal(p.linhas[0], f.linhas[0], `${k}: o latim não muda`);
          assert.match(p.linhas.at(-1).trim(), /^\(.+\)(\[\^\d+\])*$/, `${k}: referência`); // com a chamada de nota depois, se o francês a tiver (v20)
        }
        assert.deepEqual(chamadas(tp), chamadas(tf), `${k}: chamadas`);
        assert.deepEqual([conta(tp, '('), conta(tp, ')')], [conta(tf, '('), conta(tf, ')')], `${k}: parênteses`);
        assert.ok(!/\bM\.\s?F\./.test(tp), `${k}: «M.F.» na tradução`);
        // linhas latinas: a primeira e as seguintes que reproduzem letra por letra o começo da linha francesa (v06)
        const lat = new Set(latim ? [0] : []);
        if (latim) for (let j = 1; j < f.linhas.length - 1; j++) {
          const a = p.linhas[j].trim(), b = f.linhas[j].trim();
          if (lat.has(j - 1) && a && (a === b || b.startsWith(a + ' '))) lat.add(j);
          else { let n = 0; while (n < a.length && a[n] === b[n]) n++; assert.ok(n < 12, `${k}: a linha ${j + 1} começa como o latim mas não o reproduz`); }
        }
        const portugues = p.linhas.filter((_, j) => !lat.has(j)).join('\n');
        assert.ok(!/\s[!?;:](?!\S)|“\s|\s”/.test(portugues), `${k}: espaçamento francês`);
      });
    });

    test(`${cod}: conferência registrada sobre estes dois textos, todos os parágrafos, cada aviso examinado`, () => {
      const R = lerJSON(`revisao-traducao/${cod}.json`);
      assert.equal(R.sermao, cod);
      assert.equal(R.sha256_original, sha(ler(`frances/${cod}.txt`)), 'o francês mudou depois da conferência');
      assert.equal(R.sha256_traducao, sha(ler(`portugues/${cod}.txt`)), 'a tradução mudou depois da conferência');
      const n = analisar(ler(`frances/${cod}.txt`)).blocos.filter((b) => b.tipo === 'paragrafo').length;
      assert.deepEqual(R.paragrafos_conferidos, Array.from({ length: n }, (_, i) => i + 1));
      for (const [k, v] of Object.entries(R.avisos_examinados)) assert.ok(v.aviso && v.exame, `${k}: aviso sem exame`);
      for (const d of R.duvidas_de_traducao) assert.ok(d.bloco && d.frances && d.traducao && d.nota);
      for (const m of R.mudancas_na_segunda_leitura) assert.ok(ler(`portugues/${cod}.txt`).includes(m.depois) && !ler(`portugues/${cod}.txt`).includes(m.antes), `${m.bloco}: mudança aplicada`);
      assert.match(R.como, /Não substitui revisão humana independente/);
    });
  }
});
