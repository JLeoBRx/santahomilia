/**
 * São João Maria Vianney — Etapa 1 (texto francês e conferência com 1883).
 * Executar:  node --test "ferramentas/testes/*.test.mjs"
 *
 * Confere a integridade dos arquivos gerados: catálogo dos 85 sermões, texto
 * francês de cada um (cabeçalho, parágrafos, notas), os 8 inéditos de 1893 com
 * a ressalva V1, o sumário corrigido para 85 e a conferência com a edição de
 * 1883. Nada disto está publicado no site.
 */
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const V = path.join(RAIZ, 'dados', 'homilias', 'vianney');
const ler = (p) => JSON.parse(fs.readFileSync(path.join(V, p), 'utf8'));
const CAT = ler('catalogo.json').sermoes;
const REG = ler('registro-editorial.json');
const SUM = ler('sumario.json').sermoes;
const COL = ler('colacao-1883.json').sermoes;
const INEDITOS = ['v14', 'v17', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85'];
const texto = (c) => fs.readFileSync(path.join(V, 'frances', c + '.txt'), 'utf8');
// texto literal dentro de uma expressão regular
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// trocas aplicadas depois de um registro anterior (revisão do tomo 4 pela edição de 1883: 1C2-04 e 1C2-05, palavras;
// 1C2-06, estrutura; 1C2-07; e a correção dos 8 algarismos no lugar de letras, autorizada na 1C2-15, registro-tomo4-e.json):
// um trecho registrado antes continua no texto se estiver lá tal qual, ou com uma dessas trocas aplicada sobre ele. Num sermão em que uma troca registrada juntou parágrafos (v74, 1C2-06), os números dos
// @paragrafo seguintes mudaram: ali o trecho é comparado sem o número do parágrafo (as palavras, a pontuação e o
// lugar da divisão continuam a ser exigidos).
const REVISOES_POSTERIORES = ['registro-tomo4.json', 'registro-tomo4-b.json', 'registro-tomo4-c.json', 'registro-tomo4-d.json', 'registro-tomo4-e.json']
  .filter((f) => fs.existsSync(path.join(V, 'revisao-1883', f)))
  .flatMap((f) => ler('revisao-1883/' + f).itens.filter((r) => r.antes !== r.depois))
  .concat(fs.existsSync(path.join(V, 'revisao-1883', 'registro-notas-tomo4.json'))
    ? ler('revisao-1883/registro-notas-tomo4.json').alteracoes.map((a) => (a.tipo === 'inclusão'
      ? { codigo: a.sermao, antes: a.corpo_antes, depois: a.corpo_depois } : { codigo: a.sermao, antes: a.variante_1893, depois: a.depois }))
    : [])
  // 1C2-11: chamadas de nota postas no vestígio ou movidas (registro-chamadas-tomo4.json)
  .concat(fs.existsSync(path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json'))
    ? ler('revisao-1883/registro-chamadas-tomo4.json').alteracoes.map((a) => ({ codigo: a.sermao, antes: a.antes, depois: a.depois }))
    : []);
const RENUMERADOS = new Set(REVISOES_POSTERIORES.filter((r) => /@paragrafo \d+/.test(r.antes)).map((r) => r.codigo));
// sermões cujas notas a 1C2-09 (inclusões) ou a 1C2-11 (chamadas novas) renumerou: nos trechos, o número da chamada não conta
const NOTAS_RENUMERADAS = new Set((fs.existsSync(path.join(V, 'revisao-1883', 'registro-notas-tomo4.json'))
  ? ler('revisao-1883/registro-notas-tomo4.json').alteracoes.filter((a) => a.tipo === 'inclusão').map((a) => a.sermao) : [])
  .concat(fs.existsSync(path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json'))
    ? Object.entries(ler('revisao-1883/registro-chamadas-tomo4.json').renumeracao).filter(([, m]) => Object.keys(m).length).map(([c]) => c) : []));
// V13 (pontuação), aplicação autorizada em 2026-12-16: as trocas de pontuacao-aplicacao-tomoN.json. Desfeitas, da última para a
// primeira, devolvem o texto do levantamento da V13 (o teste da V13 confere isso e que cada troca muda só a pontuação registrada).
// Um trecho registrado antes da V13 continua no texto se estiver no texto de agora ou no de antes da V13.
const V13AP = [1, 2, 3, 4].filter((t) => fs.existsSync(path.join(V, 'revisao-1883', `pontuacao-aplicacao-tomo${t}.json`)))
  .map((t) => ler(`revisao-1883/pontuacao-aplicacao-tomo${t}.json`));
const desfazerV13 = (t, itens) => {
  if (t === null) return null;
  for (const x of [...itens].sort((a, b) => b.posicao_depois - a.posicao_depois)) {
    const p = x.posicao_depois;
    if (t.slice(p, p + x.depois.length) !== x.depois) return null;
    t = t.slice(0, p) + x.antes + t.slice(p + x.depois.length);
  }
  return t;
};
// camadas posteriores à V13 (revisao-1883/camadas-posteriores.json: documentação da V13, tarefas da 1C3), na ordem; cada
// registro tem trocas com «posicao_depois». Desfeitas da última para a primeira, volta o texto aplicado da V13
// (ferramentas/homilias/vianney/camadas_1883.py faz o mesmo nas ferramentas).
const CAMADAS = fs.existsSync(path.join(V, 'revisao-1883', 'camadas-posteriores.json'))
  ? ler('revisao-1883/camadas-posteriores.json').camadas.map((c) => ({ ...c, itens: ler(c.registro).itens })) : [];
const textoDepoisDe = (cod, camada) => {
  // o texto logo depois da camada indicada (null: o texto aplicado da V13), desfazendo as camadas seguintes
  const k = camada === null ? 0 : CAMADAS.findIndex((c) => c.id === camada) + 1;
  assert.ok(k >= 0, `camada ${camada}`);
  let t = texto(cod);
  for (const c of CAMADAS.slice(k).reverse()) t = desfazerV13(t, c.itens.filter((x) => x.codigo === cod));
  return t;
};
// renumeração das notas feita por uma camada posterior (1C3-02: chamadas novas em v19 e v36): {sermão: {número antigo: novo}}.
// O número de agora, traduzido da última camada para a primeira, é o número de antes das camadas (o das listas de notas-tomoN.json).
const RENUM_CAMADAS = CAMADAS.map((c) => ler(c.registro).renumeracao).filter(Boolean);
const numAntesDasCamadas = (cod, n) => {
  for (const r of [...RENUM_CAMADAS].reverse()) {
    const inv = Object.fromEntries(Object.entries(r[cod] || {}).map(([a, b]) => [b, a]));
    if (n in inv) n = inv[n];
  }
  return n;
};
// o texto antes da paragrafação da 1C3-03 (logo depois da 1C3-02): os testes das tarefas anteriores conferem nele a contagem e a
// posição dos parágrafos do seu tempo; a mudança da 1C3-03 confere-se com o registro dela
const antesDa1C3_03 = (cod) => (CAMADAS.some((c) => c.id === '1C3-03') ? textoDepoisDe(cod, '1C3-02') : texto(cod));
// o texto logo depois da 1C3-03 (antes dos hífens da 1C3-04): o teste da 1C3-03 confere nele que só mudaram espaços e
// cabeçalhos de parágrafo; a mudança da 1C3-04 confere-se com o registro dela
const depoisDa1C3_03 = (cod) => (CAMADAS.some((c) => c.id === '1C3-04') ? textoDepoisDe(cod, '1C3-03') : texto(cod));
// o texto logo depois da 1C3-04 (antes dos algarismos da 1C3-05): o teste da 1C3-04 confere nele que só saíram hífens;
// a mudança da 1C3-05 confere-se com o registro dela
const depoisDa1C3_04 = (cod) => (CAMADAS.some((c) => c.id === '1C3-05') ? textoDepoisDe(cod, '1C3-04') : texto(cod));
// o texto logo depois da 1C3-05 (antes das tarefas seguintes): o teste da 1C3-05 confere nele que só mudaram algarismos
const depoisDa1C3_05 = (cod) => (CAMADAS.some((c) => c.id === '1C3-06') ? textoDepoisDe(cod, '1C3-05') : texto(cod));
// as notas de 1893 que a 1C3-05 muda (V22: «I1» → «Il» na nota 6 de v82), como no registro dela: [sermão, texto antes, texto
// depois]. Os testes que guardam o texto das notas de 1893 (1C2-12, 1C3-01) aceitam essa troca e só ela
const NOTAS_1893_TROCADAS = CAMADAS.some((c) => c.id === '1C3-05')
  ? ler('revisao-1883/algarismos-1c3.json').notas_1893_trocadas.map((x) => [x.sermao, x.antes, x.depois]) : [];
const DEPOIS_V13 = new Map();
const textoDepoisDaV13 = (cod) => {
  if (!DEPOIS_V13.has(cod)) DEPOIS_V13.set(cod, textoDepoisDe(cod, null));
  return DEPOIS_V13.get(cod);
};
const ANTES_V13 = new Map();
const textoAntesDaV13 = (cod) => {
  if (!ANTES_V13.has(cod)) ANTES_V13.set(cod, desfazerV13(textoDepoisDaV13(cod), V13AP.flatMap((r) => r.itens).filter((x) => x.codigo === cod)));
  return ANTES_V13.get(cod);
};
const noTextoOuAntesDaV13 = (cod, trecho) => texto(cod).includes(trecho) || (textoAntesDaV13(cod) ?? '').includes(trecho);
const noTextoComRevisoes = (cod, trecho) => noTextoComRevisoesEm(cod, trecho, texto(cod))
  || (textoAntesDaV13(cod) !== texto(cod) && noTextoComRevisoesEm(cod, trecho, textoAntesDaV13(cod) ?? ''));
const noTextoComRevisoesEm = (cod, trecho, txt) => {
  const sem_numero = (x) => {
    if (RENUMERADOS.has(cod)) x = x.replace(/@paragrafo \d+/g, '@paragrafo #');
    return NOTAS_RENUMERADAS.has(cod) ? x.replace(/\[\^\d+\]/g, '[^#]') : x;
  };
  const t = sem_numero(txt.replace(/\n/g, ' '));
  const s = sem_numero(trecho.replace(/\n/g, ' '));
  if (t.includes(s)) return true;
  for (const r of REVISOES_POSTERIORES.filter((x) => x.codigo === cod)) {
    const de = sem_numero(r.antes.replace(/\n/g, ' ')), para = sem_numero(r.depois.replace(/\n/g, ' '));
    if (de.includes(s) && t.includes(para)) return true; // o trecho estava dentro de um trecho trocado por inteiro
    for (let i = s.indexOf(de); i >= 0 && de; i = s.indexOf(de, i + 1)) if (t.includes(s.slice(0, i) + para + s.slice(i + de.length))) return true;
  }
  return false;
};

// a 1C2-07 (divergências adiadas da V11: v71, v76-b016, v77-s018) foi aplicada? Antes dela, esses trechos ficam como estavam
const APLICADA_1C2_07 = () => !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-07')?.aplicacao;
// a 1C2-09 (notas de 1883 do tomo 4) foi aplicada? Antes dela, as notas ficam com a redação do texto de trabalho
const APLICADA_1C2_09 = () => !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-09')?.aplicacao;
// 1C2-12 aplicada: cada nota de v64–v85 com a marca de origem («@nota N 1883|1893»); os testes anteriores leem o número e o texto da nota com ou sem a marca
const APLICADA_1C2_12 = () => !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-12')?.aplicacao;
// a 1C2-13 (catálogo e medida final do tomo 4) foi feita? Depois dela, a linha @conferencia de v64–v79 diz «revisto pela edição de 1883»
// e o catálogo do tomo 4 tem cabecalho_1893 e revisao_1883; antes, «(revisão pendente)» e nenhum revisao_1883 no tomo 4
const FEITA_1C2_13 = () => !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-13')?.catalogo;
// a 1C2-14 (testes e diffs) foi feita? Depois dela existe revisao-1883/auditoria-tomo4.json: cada mudança do tomo 4 desde b1b5139 refeita a partir do registro da sua tarefa
const FEITA_1C2_14 = () => !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-14')?.auditoria_dos_diffs;
// a 1C2-16 (avaliação do responsável) foi registrada? (aprovação do tomo 4, com ressalvas; nenhum texto muda nela)
const T2_16 = () => REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.some((a) => a.tarefa === '1C2-16');
const conferenciaDoTomo4 = (texto) => {
  for (let n = 64; n <= 79; n++) {
    if (FEITA_1C2_13()) assert.match(texto(`v${n}`), /^@conferencia revisto pela edição de 1883 \(tarefas 1C2-03 a 1C2-12; algarismos no lugar de letras corrigidos na 1C2-15\): .*registro-tomo4-d\.json, registro-tomo4-e\.json, .*medida final em revisao-1883\/medida-tomo4\.json$/m, `v${n}`);
    else assert.match(texto(`v${n}`), /^@conferencia .*\(revisão pendente\)$/m, `v${n}`);
  }
  for (let n = 64; n <= 85; n++) assert.equal(!!CAT.find((s) => s.codigo === `v${n}`).revisao_1883, FEITA_1C2_13() && n <= 79, `v${n}: revisao_1883 no catálogo`);
};
// a 1C2-11 (chamadas de nota do tomo 4) foi aplicada? Depois dela, as notas de v64, v69, v75, v76 e v79 têm número novo
const AP11 = fs.existsSync(path.join(V, 'revisao-1883', 'registro-chamadas-tomo4.json')) ? ler('revisao-1883/registro-chamadas-tomo4.json') : null;
const ren11 = (c, n) => AP11?.renumeracao[c]?.[n] ?? n;

describe('Vianney, Etapa 1: catálogo e texto francês', () => {
  test('85 sermões, v01 a v85, na ordem dos tomos (22, 22, 19, 22)', () => {
    assert.deepEqual(CAT.map((s) => s.codigo), Array.from({ length: 85 }, (_, i) => `v${String(i + 1).padStart(2, '0')}`));
    const porTomo = [1, 2, 3, 4].map((t) => CAT.filter((s) => s.tomo === t).length);
    assert.deepEqual(porTomo, [22, 22, 19, 22]);
    for (const s of CAT) assert.ok(s.titulo && s.ocasiao && s.paragrafos > 0, `${s.codigo}: catálogo incompleto`);
  });

  test('os 8 inéditos de 1893: edição de referência 1893 e ressalva V1; os outros 77: 1883, com as páginas da digitalização', () => {
    assert.deepEqual(CAT.filter((s) => s.inedito).map((s) => s.codigo), INEDITOS);
    for (const s of CAT) {
      if (s.inedito) {
        assert.equal(s.edicao_de_referencia, '1893');
        assert.match(s.ressalva, /decisão V1/);
        assert.equal(s.paginas_1883_pdf, null);
        assert.match(texto(s.codigo), /^@ressalva .*decisão V1/m);
      } else {
        assert.equal(s.edicao_de_referencia, '1883');
        assert.ok(Array.isArray(s.paginas_1883_pdf) && s.paginas_1883_pdf[0] <= s.paginas_1883_pdf[1], `${s.codigo}: páginas de 1883`);
      }
    }
    // as páginas de 1883 avançam dentro de cada tomo
    for (const t of [1, 2, 3, 4]) {
      const ps = CAT.filter((s) => s.tomo === t && !s.inedito).map((s) => s.paginas_1883_pdf[0]);
      assert.deepEqual(ps, [...ps].sort((a, b) => a - b), `tomo ${t}: páginas fora de ordem`);
    }
    assert.ok(REG.decisoes.some((d) => d.id === 'V1'));
  });

  test('Etapas 1A, 1B e 1C1: tomos 1, 2 e 3 revistos por 1883, cada diferença com decisão e registro, nenhuma em dúvida', () => {
    const RD = path.join(V, 'revisao-1883');
    for (const tomo of [1, 2, 3]) {
    const acoes = new Set(['A', 'T', 'S', 'M', 'X', 'D']);
    const registro = [];
    for (const f of fs.readdirSync(RD).filter((n) => new RegExp(`^registro-tomo${tomo}(-[a-z])?\\.json$`).test(n))) registro.push(...ler(path.join('revisao-1883', f)).itens);
    const decididos = new Set();
    for (const f of fs.readdirSync(RD).filter((n) => new RegExp(`^decisoes-tomo${tomo}(-[a-z])?\\.tsv$`).test(n))) {
      for (const l of fs.readFileSync(path.join(RD, f), 'utf8').split('\n')) {
        if (!l.trim() || l.startsWith('#')) continue;
        const [id, acao] = l.split('\t');
        assert.ok(acoes.has(acao), `${f}: ação desconhecida em ${id}`);
        assert.ok(!decididos.has(id), `${id}: decisão repetida`);
        decididos.add(id);
      }
    }
    assert.equal(registro.length, decididos.size, 'cada decisão tem um registro');
    for (const r of registro) {
      assert.ok(decididos.has(r.id), `${r.id}: registro sem decisão`);
      assert.notEqual(r.acao, 'D', `${r.id}: em dúvida`);
      assert.ok(r.paginas_1883_pdf.length > 0 && 'antes' in r && 'depois' in r, `${r.id}: registro incompleto`);
    }
    for (const s of CAT.filter((x) => x.tomo === tomo && !x.inedito)) {
      assert.equal(s.revisao_1883?.estado, 'aplicada', `${s.codigo}: revisão não aplicada`);
      assert.match(texto(s.codigo), /^@conferencia revisto pela edição de 1883/m, s.codigo);
    }
    for (const s of CAT.filter((x) => x.inedito)) assert.ok(!s.revisao_1883, `${s.codigo}: inédito não tem 1883`);
    // decisões V3 e V4: notas de 1883 com «le Vénérable»; cabeçalho de 1883, sem os acréscimos de 1893
    for (const a of ler(`revisao-1883/notas-tomo${tomo}.json`).alteracoes.filter((x) => x.o_que === 'nota')) {
      assert.ok(texto(a.sermao).includes(a.depois), `${a.sermao}: nota de 1883 não aplicada`);
      assert.ok(!/\b(le|du) Saint\b(?![-])/.test(a.depois), `${a.sermao}: «Saint» em nota de 1883`);
    }
    for (const s of CAT.filter((x) => x.tomo === tomo && !x.inedito)) {
      const t = texto(s.codigo);
      assert.ok(!/SERMON\)/.test(t.split('\n\n@epigrafe')[0]), `${s.codigo}: cabeçalho com acréscimo de 1893`);
      assert.deepEqual(s.cabecalho, t.match(/@cabecalho\n([\s\S]*?)\n\n/)[1].split('\n').map((l) => l.replace(/\[\^[^\]]+\]/g, '')), `${s.codigo}: catálogo e cabeçalho`);
    }
    }
    assert.ok(!/\u0000/.test(CAT.map((s) => texto(s.codigo)).join('')), 'caractere nulo no texto');
  });

  test('decisão V10: nos tomos revistos, cada nota tem a origem (1883, 1893, projeto), conferida com as listas de notas-tomoN.json', () => {
    const notasDe = (cod) => [...texto(cod).matchAll(/^@nota(?: (\d+)|-sem-chamada) (1883|1893|projeto)\n(.*)$/gm)].map((m) => ({ num: m[1] || 'sem chamada', origem: m[2], texto: m[3] }));
    for (const tomo of [1, 2, 3]) {
      const N = ler(`revisao-1883/notas-tomo${tomo}.json`);
      const listas = { 1883: N.notas_1883, 1893: N.notas_1893, projeto: N.notas_projeto };
      for (const s of CAT.filter((x) => x.tomo === tomo)) {
        const t = texto(s.codigo);
        assert.equal((t.match(/^@nota/gm) || []).length, notasDe(s.codigo).length, `${s.codigo}: nota sem origem`);
        const cont = { 1883: 0, 1893: 0, projeto: 0 };
        for (const n of notasDe(s.codigo)) {
          cont[n.origem]++;
          const naLista = listas[n.origem].filter((x) => x.sermao === s.codigo && x.texto === n.texto && String(x.nota_no_texto) === numAntesDasCamadas(s.codigo, n.num));
          assert.equal(naLista.length, 1, `${s.codigo}, nota ${n.num}: não está (ou está repetida) na lista «${n.origem}»`);
        }
        for (const o of ['1883', '1893', 'projeto']) assert.equal(listas[o].filter((x) => x.sermao === s.codigo).length, cont[o], `${s.codigo}: lista «${o}»`);
        const porOrigem = Object.fromEntries(Object.entries(cont).filter(([, v]) => v));
        if (Object.keys(porOrigem).length) assert.deepEqual(s.notas_por_origem, porOrigem, `${s.codigo}: notas_por_origem no catálogo`);
        if (s.inedito) assert.equal(cont['1883'], 0, `${s.codigo}: inédito com nota de 1883`);
      }
      for (const n of N.notas_1883) assert.ok(n.origem_1883 && n.pagina_1883_pdf, `${n.sermao}: nota de 1883 sem origem ou página`);
    }
    // V8: v35 conserva a lacuna de 1883, com a nota do projeto
    const v35 = texto('v35');
    const k = v35.match(/écoutez saint \.\.\.\.\.\[\^(\d+)\] qui nous dit/)[1];
    assert.match(v35, new RegExp(`^@nota ${k} projeto\\nNota do projeto: .*1883.*1893 traz «saint Cyrille d’Alexandrie»`, 'm'));
    // V10: v21 sem o comentário retirado, com o registro do trecho retirado
    const v21 = texto('v21');
    assert.match(v21, /^Ce célèbre prodige est connu sous le nom de Miracle des Billettes\.$/m);
    assert.ok(!/repentances|arrogants/.test(v21), 'v21: comentário retirado continua no texto');
    const ret = ler('revisao-1883/notas-tomo1.json').alteracoes.filter((a) => a.sermao === 'v21' && a.decisao === 'V10');
    assert.equal(ret.length, 1);
    assert.match(ret[0].trecho_retirado, /repentances/);
    assert.match(ret[0].motivo, /antijudaico/);
    // V7 e V9: variantes de 1893 registradas
    assert.deepEqual(ler('revisao-1883/notas-tomo2.json').variantes_1893.map((v) => `${v.sermao} ${v.decisao}`).sort(), ['v24 V7', 'v30 V9', 'v35 V8', 'v41 V9']);
    assert.match(texto('v24'), /J’en trouve trois principaux qui sont la prière/);
    assert.match(texto('v30'), /Rodriguez, t\. III, p\. 73\. \(Note du Vénérable\.\)/);
    assert.match(texto('v41'), /Rodriguez rapporte \(p\. 313, tom\. IV\)/);
    // 1C1 (tomo 3): nota de 1883 que faltava, chamada no lugar de 1883, nota I e notas de 1893 com a sua chamada
    const v61 = texto('v61');
    const k61 = v61.match(/je veux qu’il soit mis à mort\[\^(\d+)\]\. Pendant/)[1];
    assert.match(v61, new RegExp(`^@nota ${k61} 1883\\nPère Le Jeune, t\\. II, page 234\\. \\(Note du Vénérable\\.\\)$`, 'm'));
    assert.match(texto('v62'), /Une fille\[\^\d+\] ou un garçon\[\^\d+\] ont dépensé/);
    const N3 = ler('revisao-1883/notas-tomo3.json');
    const notaI = N3.notas_1883.filter((n) => n.sermao === 'v50' && n.origem_1883 === 'Notes, note I');
    assert.equal(notaI.length, 1);
    assert.match(notaI[0].observacao, /v53/);
    for (const [cod, re] of [['v47', /poignée de foin\[\^\d+\]/], ['v58', /produit la virginité\[\^\d+\]/], ['v51', /l’impératrice Élisabeth\[\^\d+\], femme/], ['v52', /secours du Saint-Esprit\[\^\d+\]\./], ['v55', /mourir martyrs\[\^\d+\]\./]]) {
      assert.match(texto(cod), re, cod);
      assert.ok(!/\[\^\?\]/.test(texto(cod)), `${cod}: chamada sem número`);
    }
    assert.match(texto('v51'), /comme nous l’avons dit dans la Préface, que le Vénérable se servait de la Vie des Saints de Ribadénéira\.$/m);
    assert.match(texto('v51'), /qu’ils l’y \(conduiraient\) avec eux/);
    assert.match(texto('v52'), /^@nota-sem-chamada 1893\nMATTH\. XV, 25\.$/m);
  });

  test('decisão V11: parênteses de 1883 nos quatro tomos, cada item conferido, com decisão, registro e catálogo', () => {
    const RD = path.join(V, 'revisao-1883');
    const acoes = new Set(['A', 'T', 'P', 'N', 'F', 'X', 'U', 'D']);
    const PONT = ler('revisao-1883/pontuacao-1883.json').itens;
    const semPont = (x) => x.replace(/[\s,;:.!?]/g, '');
    let repostos = 0;
    const duvida = [];
    const semPar = [];
    for (const tomo of [1, 2, 3, 4]) {
      const dec = new Map();
      for (const l of fs.readFileSync(path.join(RD, `parenteses-tomo${tomo}.tsv`), 'utf8').split('\n')) {
        if (!l.trim() || l.startsWith('#')) continue;
        const [id, acao] = l.split('\t');
        assert.ok(acoes.has(acao), `${id}: ação desconhecida`);
        assert.ok(!dec.has(id), `${id}: decisão repetida`);
        dec.set(id, acao);
      }
      const R = ler(`revisao-1883/parenteses-tomo${tomo}.json`);
      assert.equal(R.itens.length, dec.size, `tomo ${tomo}: cada decisão tem um registro`);
      assert.match(R._leia.join(' '), /não afirma que cada palavra entre parênteses foi acrescentada pelos editores/);
      const cont = {};
      for (const it of R.itens) {
        assert.equal(it.acao, dec.get(it.id), `${it.id}: registro e decisão`);
        cont[it.acao] = (cont[it.acao] || 0) + 1;
        const s = CAT.find((x) => x.codigo === it.sermao);
        assert.ok(s && s.tomo === tomo && !s.inedito, `${it.id}: sermão fora do tomo`);
        assert.ok(it.pagina_1883_pdf.length > 0 && 'antes' in it && 'depois' in it && it.motivo, `${it.id}: registro incompleto`);
        if (it.acao === 'A' || it.acao === 'T' || it.acao === 'U') {
          // itens cuja pontuação foi corrigida depois (opção 1, pontuacao-1883.json): só a pontuação difere
          const pos = PONT.filter((c) => c.item_v11 === it.id);
          if (pos.length) {
            for (const c of pos) assert.ok(noTextoOuAntesDaV13(it.sermao, c.depois), `${it.id}: correção de pontuação ${c.id}`);
            assert.ok(semPont(texto(it.sermao)).includes(semPont(it.depois)) || semPont(textoAntesDaV13(it.sermao) ?? '').includes(semPont(it.depois)), `${it.id}: trecho não aplicado`);
          } else assert.ok(noTextoComRevisoes(it.sermao, it.depois), `${it.id}: trecho não aplicado`);
        }
        if (it.acao === 'A') assert.equal(it.depois.replace(/[()]/g, ''), it.antes.replace(/[()]/g, ''), `${it.id}: muda mais que parênteses`);
        if (it.acao === 'D') duvida.push(it.id);
        if (it.acao === 'U') {
          // sinal sem par em 1883: só o sinal (e o espaço impresso) e a chamada da nota do projeto, logo depois dele
          semPar.push(it.id);
          const m = it.depois.match(/^(.*[()])\[\^(\d+)\](.*)$/);
          assert.ok(m, `${it.id}: chamada logo depois do sinal`);
          assert.equal((m[1] + m[3]).replace(/[()]/, '').replace(/\s/g, ''), it.antes.replace(/\s/g, ''), `${it.id}: muda mais que o sinal`);
          assert.equal((it.depois.match(/[()]/g) || []).length, (it.antes.match(/[()]/g) || []).length + 1, `${it.id}: um sinal só`);
          const nota = texto(it.sermao).match(new RegExp(`^@nota ${m[2]} projeto\\n(.*)$`, 'm'));
          assert.ok(nota && /^Nota do projeto: assim na edição de 1883, que (abre aqui um parêntese e não o fecha|fecha aqui um parêntese sem o ter aberto)\./.test(nota[1]), `${it.id}: nota do projeto`);
          const N = ler(`revisao-1883/notas-tomo${tomo}.json`).notas_projeto.filter((x) => x.item === it.id);
          assert.ok(N.length === 1 && N[0].decisao === 'V11' && N[0].nota_no_texto === m[2], `${it.id}: nota em notas_projeto`);
        }
      }
      assert.equal(R.resumo.repostos, (cont.A || 0) + (cont.T || 0), `tomo ${tomo}: resumo`);
      repostos += R.resumo.repostos;
      for (const s of CAT.filter((x) => x.tomo === tomo && !x.inedito)) {
        const n = R.itens.filter((it) => it.sermao === s.codigo && (it.acao === 'A' || it.acao === 'T')).length;
        assert.equal(s.parenteses_1883?.repostos, n, `${s.codigo}: parênteses no catálogo`);
        const u = R.itens.filter((it) => it.sermao === s.codigo && it.acao === 'U').length;
        assert.equal(s.parenteses_1883.sinais_sem_par || 0, u, `${s.codigo}: sinais sem par no catálogo`);
      }
    }
    for (const s of CAT.filter((x) => x.inedito)) assert.ok(!s.parenteses_1883, `${s.codigo}: inédito não tem 1883`);
    assert.equal(repostos, 1287);
    assert.deepEqual(duvida, []);
    // decisão do responsável (11/12/2026, opção b): o sinal sem par como 1883 o imprime, com nota do projeto
    assert.deepEqual(semPar.sort(), ['v23-p012', 'v26-p009', 'v45-p022', 'v48-p025']);
    // o «(» sem par de 1883 continua; a vírgula depois de «suivre» é de 1883 (V13, v23-s020, p. 12)
    assert.match(texto('v23'), /de Dieu, \(\[\^\d+\]et de suivre,? le chemin/);
    assert.match(texto('v45'), /plus d’\)\[\^\d+\] un an, sans vous confesser/);
    assert.match(texto('v26'), /\(nous le verrons\) au jardin/);
    // exemplos conferidos na imagem; o aparte de v50 também fica (não se retiram parênteses por parecerem do autor)
    // a vírgula antes do parêntese é pontuação de fora, da V13: 1883 não a tem (v51-s018, p. 161)
    assert.match(texto('v51'), /Charles-Quint,? \(mourut\)\. Comme on/);
    assert.match(texto('v51'), /Ils \(lui\) dirent/);
    assert.match(texto('v01'), /malheur \(à moi\.\) Une pierre/);
    assert.match(texto('v50'), /\(ou du moins ils doivent savoir\)/);
    const v11 = REG.decisoes.find((d) => d.id === 'V11');
    assert.match(v11.nota_metodologica_do_site, /Não se afirma que cada ocorrência, individualmente, seja um acréscimo dos editores/);
    assert.ok(!/comprovadamente/.test(v11.nota_metodologica_do_site));
    assert.ok(fs.existsSync(path.join(RD, 'RELATORIO-PARENTESES.md')));
  });

  test('política de pontuação (opção 1, 12/12/2026): só as correções autorizadas, conferidas na imagem e registradas', () => {
    const R = ler('revisao-1883/pontuacao-1883.json');
    assert.match(R._leia.join(' '), /não restaurar automaticamente hífens, maiúsculas ou particularidades ortográficas/);
    assert.match(R._leia.join(' '), /a camada de 1893 \(notas e variantes\) não foi tocada/);
    assert.deepEqual(R.itens.map((c) => c.id), ['v27-pt1', 'v43-pt1', 'v43-pt2', 'v55-pt1']);
    const semPont = (x) => x.replace(/[\s,;:.!?]/g, '');
    const v11 = new Map();
    for (const t of [2, 3]) for (const it of ler(`revisao-1883/parenteses-tomo${t}.json`).itens) v11.set(it.id, it);
    const porSermao = {};
    for (const c of R.itens) {
      const t = texto(c.sermao);
      const s = CAT.find((x) => x.codigo === c.sermao);
      assert.ok(s.tomo === c.tomo && c.tomo <= 3 && !s.inedito, `${c.id}: só tomos 1–3 (o tomo 4 fica para a 1C2)`);
      assert.equal(t.split(c.depois).length, 2, `${c.id}: o trecho novo aparece uma vez`);
      assert.ok(!t.includes(c.antes), `${c.id}: o trecho antigo continua no texto`);
      assert.equal(semPont(c.antes), semPont(c.depois), `${c.id}: muda mais que pontuação`);
      assert.deepEqual(c.antes.match(/\[\^[^\]]+\]/g), c.depois.match(/\[\^[^\]]+\]/g), `${c.id}: chamada de nota`);
      // a pontuação é a de 1883; espaços e maiúsculas seguem o texto de trabalho
      assert.equal(c.depois.replace(/\s/g, '').toLowerCase(), c.leitura_1883.replace(/\s/g, '').toLowerCase(), `${c.id}: pontuação diferente da de 1883`);
      assert.ok(c.pagina_1883_pdf.length === 1 && c.motivo && v11.has(c.item_v11) && v11.get(c.item_v11).sermao === c.sermao, `${c.id}: registro incompleto`);
      porSermao[c.sermao] = (porSermao[c.sermao] || 0) + 1;
    }
    for (const s of CAT) assert.equal(s.pontuacao_1883?.correcoes, porSermao[s.codigo], `${s.codigo}: pontuacao_1883 no catálogo`);
    assert.match(texto('v27'), /Nous \(devons nous\) exciter/);
    assert.match(texto('v43'), /cet enfant ; mais \(dès\) qu’il/);
    assert.match(texto('v43'), /\(je ne veux pas dire, qu’il ne faut pas/);
    assert.match(texto('v55'), /^\(S\. Matth\., V, 8\.\)$/m);
    // divergências adiadas: continuaram como estavam até a 1C3-06 (revisão lexical e ortográfica à parte; tomo 4 na 1C2),
    // que as resolveu pelas decisões V21, V23 e V24, cada uma vista na imagem de 1883 (o teste da 1C3-06 confere o registro)
    assert.match(depoisDa1C3_05('v21'), /\(non seulement\) comme/);
    assert.match(depoisDa1C3_05('v28'), /\(non\) seulement il ne/);
    assert.match(depoisDa1C3_05('v42'), /croyez \(vous que\) Joseph/);
    assert.match(depoisDa1C3_05('v01'), /où vous \(serez\) les victimes de ma colère/);
    assert.match(depoisDa1C3_05('v04'), /l’aumône \[\^4\]\)\. ”/);
    if (CAMADAS.some((c) => c.id === '1C3-06')) {
      assert.match(texto('v21'), /\(non-seulement\) comme/);
      assert.match(texto('v28'), /\(non-\)seulement il ne/);
      assert.match(texto('v42'), /croyez-\(vous que\) Joseph/);
      assert.match(texto('v01'), /où vous \(serez\) la victime de ma colère/);
      assert.match(texto('v04'), /l’aumône \[\^4\]\. ” \(Dan\. IV, 24\)\. Il y a/);
      for (const [c, rx] of [['v21', /\(non seulement\)/], ['v28', /\(non\) seulement/], ['v42', /croyez \(vous que\)/], ['v01', /les victimes de ma colère/], ['v04', /\[\^4\]\)/]]) {
        assert.ok(!rx.test(texto(c)), `${c}: a forma adiada continua no texto depois da 1C3-06`);
      }
    }
    // as do tomo 4 (v71, v76, v77) só mudam na 1C2-07, pelas regras aprovadas (V12 e V11)
    if (!APLICADA_1C2_07()) {
      assert.match(texto('v71'), /^\(LÉVIT\., XIXX, 2\.\)$/m);
      assert.match(texto('v76'), /\(divine\), oh ! qu’elle/);
      assert.match(texto('v77'), /d’un voisin se prêtera/);
    } else {
      assert.match(texto('v71'), /^\(Lévit\., xix, 2\.\)$/m);
      assert.match(texto('v76'), /\(divine\), ô qu’elle est belle/);
      assert.match(texto('v77'), /d’un voisin, se prêtera/);
    }
    const pol = REG.decisoes.find((d) => d.id === 'V11').politica_de_pontuacao;
    assert.equal(pol.opcao, 1);
    assert.match(pol.espacamento, /preserva o espaçamento tipográfico geral do projeto/);
    assert.match(pol.aprovacao.ressalva, /enfant ; mais/);
    assert.deepEqual(pol.aplicadas, ['v27-pt1', 'v43-pt1', 'v43-pt2', 'v55-pt1']);
    assert.deepEqual(pol.adiadas.map((a) => a.sermao), ['v01', 'v04', 'v21', 'v28', 'v42', 'v71', 'v76', 'v77']);
  });

  test('cada arquivo francês: cabeçalho do código, parágrafos numerados e notas com chamada', () => {
    for (const s of CAT) {
      const t = texto(s.codigo);
      assert.match(t, new RegExp(`^@sermao ${s.codigo}\\n@tomo ${s.tomo}\\n`), s.codigo);
      const pars = [...t.matchAll(/^@paragrafo (\d+)$/gm)].map((m) => Number(m[1]));
      assert.deepEqual(pars, Array.from({ length: pars.length }, (_, i) => i + 1), `${s.codigo}: parágrafos fora de ordem`);
      assert.equal(pars.length, s.paragrafos, `${s.codigo}: número de parágrafos`);
      const chamadas = new Set([...t.matchAll(/\[\^(\d+)\]/g)].map((m) => m[1]));
      const notas = new Set([...t.matchAll(/^@nota (\d+)(?: (?:1883|1893|projeto))?$/gm)].map((m) => m[1]));
      for (const l of t.match(/^@nota.*$/gm) || []) assert.match(l, /^@nota(?: \d+|-sem-chamada)(?: (?:1883|1893|projeto))?$/, `${s.codigo}: cabeçalho de nota «${l}»`);
      assert.deepEqual([...chamadas].sort(), [...notas].sort(), `${s.codigo}: chamadas e notas não batem`);
      assert.ok(!/@@/.test(t), `${s.codigo}: marca interna da extração no texto`);
    }
    for (const f of ['v00-aprovacoes-1893.txt', 'v00-prefacio-1893.txt']) assert.ok(fs.existsSync(path.join(V, 'frances', f)), f);
    // nenhum arquivo a mais
    assert.equal(fs.readdirSync(path.join(V, 'frances')).length, 87);
  });

  test('defeitos da transcrição tratados: v05 com parágrafos restaurados; v06 com cabeçalho e epígrafe separados', () => {
    const r = ler('paragrafacao-restaurada.json').sermoes;
    assert.deepEqual(Object.keys(r), ['v05']);
    const v05 = CAT.find((s) => s.codigo === 'v05');
    assert.ok(v05.paragrafos >= 15 && v05.paragrafacao_restaurada.inicios_achados >= 18, 'v05: parágrafos não restaurados');
    const t6 = texto('v06');
    assert.match(t6, /@cabecalho\nPOUR LE JOUR DE NOËL\n\(Deuxième Sermon\)(\[\^\d+\])?\nSur le Mystère\n/);
    assert.match(t6, /@epigrafe\nEvangelizo vobis/);
    assert.match(t6, /@paragrafo 1\nApprendre à un moribond/);
  });
});

describe('Vianney, Etapa 1: sumário e conferência com 1883', () => {
  test('sumário com os 85 sermões, na ordem do catálogo', () => {
    assert.equal(SUM.length, 85);
    assert.deepEqual(SUM.map((s) => s.codigo), CAT.map((s) => s.codigo));
    for (const s of SUM) assert.ok(s.ocasiao && s.titulo && s.pagina, `${s.codigo}: sumário incompleto`);
  });

  test('conferência: os 77 sermões de 1883, com cobertura alta e diferenças classificadas', () => {
    assert.deepEqual(COL.map((s) => s.codigo), CAT.filter((s) => !s.inedito).map((s) => s.codigo));
    const tipos = new Set(['variante', 'variante-pequena', 'trecho-divergente', 'falta-na-transcricao', 'falta-em-1883']);
    for (const s of COL) {
      assert.ok(s.cobertura >= 95, `${s.codigo}: cobertura ${s.cobertura}%`);
      for (const i of s.itens) assert.ok(tipos.has(i.tipo) && i.pagina_1883_pdf && i.contexto, `${s.codigo}: item mal formado`);
    }
    const md = fs.readFileSync(path.join(V, 'COLACAO.md'), 'utf8');
    for (const s of COL) assert.ok(md.includes(`| ${s.codigo} |`), `${s.codigo} fora do relatório`);
  });

  test('1C2-02: levantamento do tomo 4 por categoria, com triagem por dois OCR, sem alterar o texto', () => {
    const LV = ler('revisao-1883/levantamento-tomo4.json');
    const T4 = CAT.filter((s) => s.tomo === 4 && !s.inedito).map((s) => s.codigo);
    assert.equal(LV.tomo, 4);
    assert.deepEqual(Object.keys(LV.sermoes), T4);
    const CATS = ['palavras', 'estrutura', 'chamadas', 'pontuacao', 'hifens', 'ortografia', 'rodape_no_corpo'];
    const ids = LV.itens.map((i) => i.id);
    assert.equal(new Set(ids).size, ids.length, 'ids únicos');
    for (const i of LV.itens) {
      assert.ok(T4.includes(i.sermao), i.id);
      assert.ok(i.id.startsWith(i.sermao + '-'), i.id);
      assert.ok(CATS.includes(i.categoria), i.id);
      assert.ok(['confirmada', 'indeterminada', 'ruido', 'não se aplica'].includes(i.triagem), i.id);
      assert.equal(i.triagem === 'não se aplica', i.categoria === 'rodape_no_corpo', i.id);
      // ids: passadas a e b de revisao_1883.py (as que a 1C2-03 e a 1C2-05 decidem) e as categorias novas
      const m = i.id.match(/^v\d\d-([abseohn]?)\d{3}$/);
      assert.ok(m, i.id);
      if (i.passada) assert.equal(m[1], i.passada === 'a' ? '' : 'b', i.id);
      else assert.equal(m[1], { palavras: 'a', pontuacao: 's', hifens: 'h', ortografia: 'o', estrutura: 'e', chamadas: 'n' }[i.categoria], i.id);
      assert.ok(i.folha && /^folha-[a-z_]+-\d{3}\.png$/.test(i.folha), i.id);
    }
    // o resumo bate com os itens
    const aConferir = (c) => LV.itens.filter((i) => i.categoria === c && ['confirmada', 'indeterminada'].includes(i.triagem)).length;
    for (const c of CATS.slice(0, 6)) assert.equal(LV.resumo.por_categoria[c].a_conferir, aConferir(c), c);
    assert.equal(LV.resumo.a_conferir_total, CATS.slice(0, 6).reduce((s, c) => s + aConferir(c), 0));
    assert.equal(LV.resumo.confirmadas_total, LV.itens.filter((i) => i.triagem === 'confirmada').length);
    // os parênteses da V11 (99 repostos e 13 que já estavam) ficam fora da contagem e continuam no texto
    assert.deepEqual([LV.parenteses_V11.repostos, LV.parenteses_V11.ja_presentes, LV.parenteses_V11.no_texto], [99, 13, 112]);
    assert.ok(LV.fora_da_contagem['parenteses: sinais iguais no texto e no OCR 1'] > 0);
    assert.ok(!('parenteses: o OCR 1 não leu como no texto (V11)' in LV.fora_da_contagem));
    // registro editorial: o levantamento está registrado e o total é o mesmo
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    assert.equal(C2.levantamento.a_conferir_total, LV.resumo.a_conferir_total);
    assert.equal(C2.levantamento.decisoes_pendentes.length, 2);
    // enquanto a 1C2-04 não for feita, o texto do tomo 4 é o do levantamento (nada foi corrigido)
    if (!C2.tarefas.andamento.some((a) => a.tarefa === '1C2-04')) {
      for (const i of LV.itens) assert.ok(texto(i.sermao).includes(i.texto_de_trabalho), i.id + ': trecho do texto de trabalho');
      assert.ok(!CAT.some((s) => s.tomo === 4 && s.revisao_1883), 'tomo 4 sem revisão aplicada no catálogo');
    } else {
      // depois da 1C2-04 (e da 1C2-05): só saem do texto os trechos das decisões aplicadas (antes ≠ depois nos registros)
      // ou os que uma troca aplicada alcança (o trecho tem a troca, ou está dentro do trecho trocado)
      const aplicadas = new Set(REVISOES_POSTERIORES.map((r) => r.id));
      for (const i of LV.itens) if (!texto(i.sermao).includes(i.texto_de_trabalho)) assert.ok(aplicadas.has(i.id) || noTextoComRevisoes(i.sermao, i.texto_de_trabalho), i.id + ': trecho mudado sem decisão');
    }
  });

  test('1C2-03: primeira passada do tomo 4, 88 itens conferidos na imagem e decididos (V13, V14), texto ainda não alterado', () => {
    const LV = ler('revisao-1883/levantamento-tomo4.json');
    const porId = new Map(LV.itens.map((i) => [i.id, i]));
    const dec = new Map();
    for (const l of fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4.tsv'), 'utf8').split('\n')) {
      if (!l.trim() || l.startsWith('#')) continue;
      const [id, acao, ...args] = l.split('\t');
      assert.ok(!dec.has(id), `${id}: decisão repetida`);
      assert.ok(['A', 'T', 'S', 'H', 'M', 'X', 'R', 'D'].includes(acao), `${id}: ação desconhecida`);
      dec.set(id, { acao, args });
    }
    // escopo: as 37 palavras da passada a a conferir e os 51 hífens no meio da palavra; nada de pontuação, compostos ou ortografia
    const palavras = LV.itens.filter((i) => i.passada === 'a' && i.categoria === 'palavras' && i.triagem !== 'ruido').map((i) => i.id);
    const hifens = LV.itens.filter((i) => i.subcategoria.startsWith('hífen no meio da palavra')).map((i) => i.id);
    assert.equal(palavras.length, 37);
    assert.equal(hifens.length, 51);
    assert.deepEqual([...dec.keys()].sort(), [...palavras, ...hifens].sort());
    const conta = (a) => [...dec.values()].filter((d) => d.acao === a).length;
    assert.deepEqual(['A', 'T', 'S', 'M', 'R', 'H', 'D'].map(conta), [21, 1, 1, 12, 2, 51, 0]);
    for (const [id, d] of dec) {
      const it = porId.get(id);
      if (d.acao === 'H') {
        // só sai um hífen de dentro da palavra; o trecho aparece uma vez no texto (ainda não aplicado)
        const [de, para, motivo] = d.args;
        assert.equal(de.replace('-', ''), para, id);
        assert.ok(de.includes(it.texto_de_trabalho), id);
        if (!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.some((a) => a.tarefa === '1C2-04')) assert.equal(texto(it.sermao).split(de).length, 2, `${id}: trecho único`);
        else assert.ok(!texto(it.sermao).includes(de) && texto(it.sermao).includes(para), `${id}: hífen tirado na 1C2-04`);
        assert.match(motivo, /^1883 \(p\. \d+\) tem /, id);
      }
      if (d.acao === 'R') assert.equal(d.args[0], '1C2-06', id);
      if (d.acao === 'M') assert.match(d.args[0], /^1883 \(p\. [\d–]+\)/, id);
    }
    assert.deepEqual([...dec].filter(([, d]) => d.acao === 'R').map(([id]) => id), ['v64-007', 'v74-002']);
    // decisões do responsável e registro da tarefa
    const ids = REG.decisoes.map((d) => d.id);
    assert.ok(ids.includes('V13') && ids.includes('V14'));
    assert.match(REG.etapas.etapa_1.passada_de_pontuacao.estado, /^planejada/);
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t3 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-03');
    assert.equal(t3.estado, 'concluída');
    assert.equal(t3.resultado.trocas_que_a_1C2_04_vai_aplicar, conta('A') + conta('T') + conta('S') + conta('H'));
    assert.equal(t3.resultado.hifens_no_meio_da_palavra.tirados + t3.resultado.hifens_no_meio_da_palavra.indeterminados, 51);
    assert.ok(C2.tarefas.regra_de_execucao.regra);
    // fechamento formal da 1C2-03 (auditoria) e revisão do plano antes da 1C2-04
    assert.equal(t3.fechamento.data, '2026-12-12');
    assert.match(t3.fechamento.texto_de_trabalho, /não alterado/);
    for (const k of ['pendencias_da_1C2_03', 'decisoes_a_aplicar', 'questoes_sem_decisao', 'reservadas', 'riscos']) assert.ok(C2.revisao_do_plano[k], k);
    assert.ok(REG.decisoes.find((d) => d.id === 'V12').atualizacoes.length >= 1);
    assert.match(REG.etapas.etapa_1.passada_de_pontuacao.nao_inclui, /^v77-s018/);
    // fechamento editorial antes da 1C2-04: V15 a V18 registradas e não aplicadas; a 1C2-06, quando aplicada, aplica a V15
    // inteira e a V17 só em v74 (v64 continua pendência); V16 (1C3) e V18 (1C2-13) continuam não aplicadas
    const dec_ = (id) => REG.decisoes.find((d) => d.id === id);
    const aplicada_1C2_06 = !!REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-06')?.aplicacao;
    // a V16 é aplicada na 1C3-04
    if (REG.etapas.etapa_1.subetapas['1C3']?.tarefas?.andamento?.some((a) => a.tarefa === '1C3-04')) assert.match(dec_('V16').estado, /^aplicada na 1C3-04 \(2026-12-17\): 77 hífens tirados/);
    else assert.equal(dec_('V16').estado, 'decidida, não aplicada');
    if (FEITA_1C2_13()) assert.match(dec_('V18').estado, /^aplicada na 1C2-13 \(2026-12-15\): medida final em revisao-1883\/medida-tomo4\.json/);
    else assert.equal(dec_('V18').estado, 'decidida, não aplicada');
    if (!aplicada_1C2_06) for (const id of ['V15', 'V17']) assert.equal(dec_(id).estado, 'decidida, não aplicada', id);
    else {
      assert.match(dec_('V15').estado, /^aplicada na 1C2-06/);
      assert.match(dec_('V17').estado, /^aplicada em parte na 1C2-06 \(v74\); v64 continua pendência/);
      // v64: preservação decidida pelo responsável na 1C2-16 (sem intervenção); o texto continua com «(Note du Saint.)»
      if (dec_('V17').decisao_v64) assert.match(dec_('V17').decisao_v64.texto, /^Manter «\(Note du Saint\.\)» exatamente como está/);
    }
    assert.equal(dec_('V15').opcao_aprovada, '(a)');
    assert.ok(dec_('V15').decisao.some((x) => x.includes('«(Lévit., xix, 2.)»')));
    assert.equal(dec_('V16').estimativa.natureza, 'estimativa, não contagem definitiva');
    const ruido = LV.itens.filter((i) => i.triagem === 'ruido');
    assert.equal(ruido.length, 221);
    for (const [cat, n] of Object.entries(dec_('V18').os_221)) if (typeof n === 'number') assert.equal(ruido.filter((i) => i.categoria === cat).length, n, cat);
    for (const id of ['V12', 'V13', 'V14']) assert.ok(dec_(id).atualizacoes.some((a) => a.origem === 'fechamento editorial antes da 1C2-04'), id);
    const fe = C2.revisao_do_plano.fechamento_editorial;
    for (const k of ['decisoes_consolidadas', 'escopo_por_tarefa', 'pendencias_encerradas', 'pendencias_abertas', 'auditoria_do_plano']) assert.ok(fe[k], k);
    assert.deepEqual(Object.keys(fe.escopo_por_tarefa), Array.from({ length: 13 }, (_, i) => `1C2-${String(i + 4).padStart(2, '0')}`));
    assert.ok(REG.etapas.etapa_1.subetapas['1C3'].acrescimos.some((a) => a.item.includes('V16')));
    // a V15 só é aplicada na 1C2-06: até lá as epígrafes do tomo 4 continuam no cabeçalho; depois, cada uma tem o seu
    // bloco (v64–v84; v85 não tem epígrafe), e a referência de v71 continua a recebida até a 1C2-07 (V12)
    if (!C2.tarefas.andamento.find((a) => a.tarefa === '1C2-06')?.aplicacao) {
      for (let n = 64; n <= 85; n++) assert.ok(!texto(`v${n}`).includes('\n@epigrafe\n'), `v${n}`);
      assert.ok(texto('v71').includes('(LÉVIT., XIXX, 2.)'));
    } else {
      for (let n = 64; n <= 85; n++) assert.equal(texto(`v${n}`).split('\n@epigrafe\n').length, n <= 84 ? 2 : 1, `v${n}`);
      assert.ok(texto('v71').split('\n@epigrafe\n')[1].split('\n\n')[0].endsWith(APLICADA_1C2_07() ? '\n(Lévit., xix, 2.)' : '\n(LÉVIT., XIXX, 2.)'));
    }
    // a aplicação é a 1C2-04: até lá o texto do tomo 4 não muda
    if (!C2.tarefas.andamento.some((a) => a.tarefa === '1C2-04')) {
      for (const [id, d] of dec) if (d.acao === 'H') assert.ok(texto(porId.get(id).sermao).includes(d.args[0]), id);
      assert.ok(texto('v72').includes('monastère de Saint Séride, où'));
      assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'registro-tomo4.json')));
    }
  });

  test('1C2-04: as 74 alterações da primeira passada aplicadas no tomo 4, e só elas', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t4 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-04');
    assert.ok(t4, '1C2-04 registrada');
    assert.equal(t4.estado, 'concluída');
    assert.equal(t4.data, '2026-12-13');
    const R4 = ler('revisao-1883/registro-tomo4.json').itens;
    const dec = new Map();
    for (const l of fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4.tsv'), 'utf8').split('\n')) {
      if (!l.trim() || l.startsWith('#')) continue;
      const [id, acao] = l.split('\t');
      dec.set(id, acao);
    }
    // um registro por decisão, com a mesma ação; 74 trocas e 14 sem mudança
    assert.deepEqual(R4.map((r) => r.id).sort(), [...dec.keys()].sort());
    for (const r of R4) assert.equal(r.acao, dec.get(r.id), r.id);
    assert.equal(R4.filter((r) => r.antes !== r.depois).length, 74);
    assert.ok(R4.filter((r) => r.antes === r.depois).every((r) => ['M', 'R'].includes(r.acao)));
    for (const r of R4) assert.ok(r.motivo && r.paginas_1883_pdf.length, r.id);
    assert.ok(texto('v72').includes('monastère de..... où') && !texto('v72').includes('Saint Séride'));
    assert.ok(texto('v69').includes('tant fait'));
    // catálogo e @conferencia do tomo 4: «revisão pendente» até a 1C2-13; depois, «revisto pela edição de 1883»
    conferenciaDoTomo4(texto);
    // V14 aplicada; V19 (epígrafes dos inéditos) decidida e só aplicada na 1C2-06 (não na 1C2-04); v85 sem epígrafe
    const d = (id) => REG.decisoes.find((x) => x.id === id);
    assert.match(d('V14').estado, /^aplicada na 1C2-04/);
    assert.match(d('V19').alcance, /v85 não tem epígrafe/);
    if (!C2.tarefas.andamento.find((a) => a.tarefa === '1C2-06')?.aplicacao) {
      assert.equal(d('V19').estado, 'decidida, não aplicada');
      for (let n = 80; n <= 85; n++) assert.ok(!texto(`v${n}`).includes('\n@epigrafe\n'), `v${n}`);
    } else {
      assert.match(d('V19').estado, /^aplicada na 1C2-06/);
      for (let n = 80; n <= 85; n++) assert.equal(texto(`v${n}`).includes('\n@epigrafe\n'), n <= 84, `v${n}`);
    }
    // a 1C2-04 não tocou as epígrafes: nenhuma troca da 1C2-04 está num cabeçalho ou numa epígrafe
    for (const r of R4) assert.ok(r.bloco.startsWith('@paragrafo') || r.bloco.startsWith('@nota'), r.id);
    const fe = C2.revisao_do_plano.fechamento_editorial;
    assert.equal(fe.pendencias_abertas.filter((p) => p.encerrada).map((p) => p.encerrada.por).sort().join(), ['V19', 'tarefa 1C2-04'].join());
    assert.match(t4.aprovacao.texto, /e390afa/);
  });

  test('1C2-05: 123 itens da segunda passada conferidos, decididos e aplicados (83 trocas, só palavras)', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t5 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-05');
    assert.ok(t5, '1C2-05 registrada');
    const LEV = new Map(ler('revisao-1883/levantamento-tomo4.json').itens.map((x) => [x.id, x]));
    const dec = new Map();
    for (const l of fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4-b.tsv'), 'utf8').split('\n')) {
      if (!l.trim() || l.startsWith('#')) continue;
      const [id, acao, ...args] = l.split('\t');
      assert.ok(!dec.has(id), `${id} repetido`);
      dec.set(id, { acao, args });
    }
    // escopo: as trocas da passada b, os acentos e as palavras juntas ou separadas que o levantamento não deu como ruído
    const juntas = ['duas palavras no texto, uma em 1883', 'uma palavra no texto, duas em 1883'];
    const escopo = [...LEV.values()].filter((x) => x.triagem !== 'ruido' && (x.passada === 'b' || (x.categoria === 'palavras' && x.subcategoria.startsWith('acento')) || (x.categoria === 'hifens' && juntas.includes(x.subcategoria))));
    assert.deepEqual([...dec.keys()].sort(), escopo.map((x) => x.id).sort());
    assert.equal(dec.size, 123);
    for (const [id, d] of dec) {
      assert.ok(['A', 'T', 'S', 'M', 'D', 'R'].includes(d.acao), id);
      if (['T', 'S', 'M', 'D', 'R'].includes(d.acao)) assert.ok(d.args.length && d.args.every((a) => a.trim()), `${id}: ${d.acao} com argumento`);
    }
    assert.equal(dec.get('v76-b016').acao, 'R');
    assert.equal(dec.get('v76-b016').args[0], '1C2-07');
    // v66-b008: pendência na conferência, depois S no trecho inteiro por decisão do responsável
    assert.deepEqual([dec.get('v66-b008').acao, ...dec.get('v66-b008').args.slice(0, 2)], ['S', 'ne les avaient pas chassés.', 'ne l’avaient pas chassé.']);
    // registro por item: os campos pedidos, a mesma ação do TSV, páginas impressas = PDF − 8
    const CF = ler('revisao-1883/conferencia-tomo4-b.json');
    assert.equal(CF.itens.length, 123);
    for (const c of CF.itens) {
      assert.equal(c.decisao.acao, dec.get(c.id).acao, c.id);
      assert.equal(c.sermao, LEV.get(c.id).sermao, c.id);
      assert.equal(c.bloco, LEV.get(c.id).bloco, c.id);
      assert.ok(c.pagina_1883_pdf.length && c.pagina_1883_impressa.every((p, i) => p === c.pagina_1883_pdf[i] - 8), c.id);
      assert.ok(c.leitura_1883 && c.justificativa && c.recorte.folha_de_conferencia && c.recorte.caixas_no_pdf.length, c.id);
      assert.equal(c.decisao.muda_o_texto, ['A', 'T', 'S'].includes(c.decisao.acao), c.id);
      if (!c.decisao.muda_o_texto) assert.equal(c.decisao.resultado, c.leitura_atual, c.id);
    }
    assert.equal(CF.itens.filter((c) => c.decisao.muda_o_texto).length, 83);
    assert.equal(CF.itens.find((c) => c.id === 'v66-b008').decisao_na_conferencia.acao, 'D');
    // até a aplicação, o texto do tomo 4 é o da 1C2-04: cada trecho ainda está no texto, depois do mesmo contexto do levantamento
    // (só o fim do contexto: a 1C2-04 tirou hífens internos de algumas palavras próximas, como «l’au-raient» em v66-b008)
    if (!/aplica(ção|da) .*conclu/.test(t5.estado) && t5.estado.includes('nada aplicado')) {
      for (const c of CF.itens) {
        const x = LEV.get(c.id);
        const corpo = texto(x.sermao).replace(/\n/g, ' ');
        assert.ok(corpo.includes(x.contexto[0].slice(-25) + x.texto_de_trabalho), `${c.id}: trecho ainda no texto`);
        assert.equal(c.leitura_atual, x.texto_de_trabalho, c.id);
      }
      assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'registro-tomo4-b.json')));
    } else {
      // aplicada: um registro por decisão, com a mesma ação e o resultado da conferência; 83 trocas, 40 sem mudança
      const RB = ler('revisao-1883/registro-tomo4-b.json').itens;
      assert.deepEqual(RB.map((r) => r.id).sort(), [...dec.keys()].sort());
      const porId = new Map(CF.itens.map((c) => [c.id, c]));
      for (const r of RB) {
        assert.equal(r.acao, dec.get(r.id).acao, r.id);
        assert.equal(r.depois, porId.get(r.id).decisao.resultado, r.id);
        assert.ok(r.motivo && r.paginas_1883_pdf.length, r.id);
      }
      assert.equal(RB.filter((r) => r.antes !== r.depois).length, 83);
      assert.ok(RB.filter((r) => r.antes === r.depois).every((r) => ['M', 'R'].includes(r.acao)));
      // cada troca está no texto; os mantidos e o reservado continuam como estavam
      // (no texto revisto pela 1C2: a pontuação que a V13 mudou depois confere-se no teste da V13)
      for (const r of RB) {
        const t = (textoAntesDaV13(r.codigo) ?? '').replace(/\n/g, ' ');
        if (r.antes !== r.depois) assert.ok(noTextoComRevisoes(r.codigo, r.depois), `${r.id}: troca no texto`);
        else if (r.acao === 'R' && APLICADA_1C2_07() && r.id === 'v76-b016') assert.ok(t.includes(LEV.get(r.id).contexto[0].slice(-25) + 'ô'), `${r.id}: aplicado na 1C2-07`);
        else assert.ok(t.includes(LEV.get(r.id).contexto[0].slice(-25) + r.antes), `${r.id}: mantido intacto`);
      }
      assert.ok(texto('v66').includes('ne l’avaient pas chassé. “ Vous'));
      assert.ok(texto('v76').includes(APLICADA_1C2_07() ? '(divine), ô qu’elle' : '(divine), oh !'), 'v76-b016 reservado à 1C2-07 (e aplicado nela)');
      // catálogo e @conferencia do tomo 4: «revisão pendente» até a 1C2-13; depois, «revisto pela edição de 1883»
      conferenciaDoTomo4(texto);
      assert.match(t5.estado, /^concluída/);
    }
  });

  test('1C2-06: 12 itens de estrutura e 21 epígrafes decididos, com evidência de 1883, e aplicados só como decidido', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t6 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-06');
    assert.ok(t6, 'andamento da 1C2-06');
    const LV = ler('revisao-1883/levantamento-tomo4.json');
    const ES = ler('revisao-1883/estrutura-tomo4.json');
    // os 10 itens de estrutura do levantamento (sem os 2 de ruído, V18) e os 2 da V17
    const est = LV.itens.filter((i) => i.categoria === 'estrutura' && i.triagem !== 'ruido').map((i) => i.id);
    assert.equal(est.length, 10);
    assert.deepEqual(ES.itens.map((i) => i.id).sort(), [...est, 'v64-007', 'v74-002'].sort());
    for (const i of ES.itens) {
      for (const k of ['id', 'sermao', 'localizacao', 'leitura_recebida', 'evidencia_1883', 'decisao', 'justificativa', 'recorte']) assert.ok(i[k], `${i.id}: ${k}`);
      assert.ok(i.evidencia_1883.pagina_1883_pdf && i.evidencia_1883.leitura, `${i.id}: evidência de 1883`);
    }
    const acao = Object.fromEntries(ES.itens.map((i) => [i.id, i.decisao.acao]));
    for (const id of ['v67-e002', 'v68-e001', 'v71-e001']) assert.equal(acao[id], 'S', id);
    for (const id of ['v64-e001', 'v67-e001', 'v72-e001']) assert.equal(acao[id], 'M', id);
    for (const id of ['v69-004', 'v75-005', 'v76-002', 'v79-003']) {
      assert.equal(acao[id], 'R', id);
      assert.match(ES.itens.find((i) => i.id === id).decisao.descricao, /1C2-11/);
    }
    assert.match(acao['v74-002'], /^S/);
    assert.equal(acao['v64-007'], 'pendência (V17)');
    // as trocas de estrutura: só S, para o comando manual
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4-c.tsv'), 'utf8').split('\n').filter((l) => l && !l.startsWith('#')).map((l) => l.split('\t'));
    assert.deepEqual(tsv.map((c) => c[0]), ['v67-e002', 'v68-e001', 'v71-e001', 'v74-c001', 'v74-c002']);
    for (const c of tsv) assert.equal(c[1], 'S', c[0]);
    // as epígrafes: 16 de 1883 (V15) e 5 dos inéditos (V19); v85 sem epígrafe
    const EP = ler('revisao-1883/epigrafes-tomo4.json');
    assert.deepEqual(EP.itens.map((i) => i.sermao), Array.from({ length: 21 }, (_, i) => `v${64 + i}`));
    assert.deepEqual(EP.sem_epigrafe.map((s) => s.sermao), ['v85']);
    const juntar = (ls) => ls.reduce((s, l) => s + (!s || s.endsWith('-') ? '' : ' ') + l, '');
    for (const it of EP.itens) {
      const n = Number(it.sermao.slice(1));
      assert.equal(!!it.evidencia_1883, n <= 79, `${it.sermao}: evidência de 1883 só nas de 1883`);
      assert.equal(it.decisao.depois.length, 3, it.sermao);
      // só mudam maiúsculas, linhas e os trechos registrados (nos inéditos, nenhum)
      let s = juntar(it.forma_recebida).toLowerCase();
      for (const m of it.mudancas_de_1883) {
        assert.equal(s.split(m.de.toLowerCase()).length, 2, `${it.sermao}: ${m.de}`);
        s = s.replace(m.de.toLowerCase(), m.para.toLowerCase());
      }
      assert.equal(s, juntar(it.decisao.depois).toLowerCase(), `${it.sermao}: diferença não registrada`);
      if (n > 79) assert.equal(it.mudancas_de_1883.length, 0, it.sermao);
      if (it.sermao !== 'v71') assert.ok(!/\b[ivxlc]+\b/.test(it.decisao.depois[2].replace(/\b(des|aux)\b/g, '')), `${it.sermao}: número romano em minúsculas`);
    }
    assert.equal(EP.itens.find((i) => i.sermao === 'v71').decisao.depois[2], '(LÉVIT., XIXX, 2.)', 'V12: a referência de v71 é da 1C2-07');
    // nada aplicado: textos, catálogo e notas como estavam
    if (!t6.aplicacao) {
      assert.match(t6.estado, /^fase de conferência e decisão concluída/);
      for (const it of EP.itens) {
        const cab = texto(it.sermao).match(/@cabecalho\n([\s\S]*?)\n\n/)[1].split('\n');
        assert.deepEqual(cab.slice(-it.forma_recebida.length), it.forma_recebida, `${it.sermao}: forma recebida`);
      }
      for (let n = 64; n <= 85; n++) assert.ok(!texto(`v${n}`).includes('\n@epigrafe\n'), `v${n}`);
      for (const c of tsv) assert.equal(texto(c[0].split('-')[0]).split(c[2].replace(/\\n/g, '\n')).length, 2, `${c[0]}: trecho ainda no texto, uma vez`);
      assert.ok(texto('v74').includes('\n@paragrafo 16\n') && !texto('v74').includes('\n@paragrafo 17\n'));
      assert.ok(texto('v64').includes('\n@paragrafo 16\n(Note du Saint.)\n'));
      assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'registro-tomo4-c.json')));
      assert.equal(CAT.find((s) => s.codigo === 'v74').paragrafos, 16);
    } else {
      // aplicação (14/12/2026): as 5 trocas de estrutura e as 21 epígrafes, e nada além
      assert.match(t6.estado, /^concluída/);
      for (const k of ['data', 'autorizacao', 'operacao', 'verificacao', 'resultado', 'arquivos', 'nao_feito']) assert.ok(t6.aplicacao[k], k);
      // epígrafes: bloco logo depois do @cabecalho, igual ao decidido; o @cabecalho perdeu as linhas da forma recebida
      for (const it of EP.itens) {
        const partes = texto(it.sermao).split('\n\n');
        const k = partes.findIndex((p) => p.startsWith('@cabecalho\n'));
        // a referência de v71 muda depois, na 1C2-07 (V12): só essa linha, e só ela
        // e o hífen de corte de linha do latim de v80 sai depois, na 3-04 (só essa palavra)
        const depois = it.sermao === 'v71' && APLICADA_1C2_07() ? [...it.decisao.depois.slice(0, 2), '(Lévit., xix, 2.)']
          : it.sermao === 'v80' && CAMADAS.some((c) => c.id === '3-04') ? [it.decisao.depois[0].replace('conse-quetur', 'consequetur'), ...it.decisao.depois.slice(1)]
          : it.decisao.depois;
        assert.deepEqual(partes[k + 1].split('\n'), ['@epigrafe', ...depois], `${it.sermao}: bloco @epigrafe`);
        assert.equal(partes.filter((p) => p.startsWith('@epigrafe\n')).length, 1, it.sermao);
        const cab = partes[k].split('\n').slice(1);
        assert.ok(cab.length >= 1, `${it.sermao}: cabeçalho vazio`);
        assert.notDeepEqual(cab.slice(-it.forma_recebida.length), it.forma_recebida, `${it.sermao}: cabeçalho ainda com a epígrafe`);
        assert.ok(partes[k + 2].startsWith('@paragrafo 1\n'), `${it.sermao}: @paragrafo 1 depois da epígrafe`);
      }
      assert.ok(!texto('v85').includes('\n@epigrafe\n'), 'v85 sem epígrafe');
      // as trocas de estrutura: um registro por linha do TSV, cada uma aplicada uma vez
      const RC = ler('revisao-1883/registro-tomo4-c.json').itens;
      assert.deepEqual(RC.map((r) => [r.id, r.acao, r.antes, r.depois]), tsv.map((c) => [c[0], 'S', c[2].replace(/\\n/g, '\n'), c[3].replace(/\\n/g, '\n')]));
      for (const r of RC) {
        const vezes = texto(r.codigo).split(r.depois).length - 1;
        if (vezes !== 1) assert.ok(APLICADA_1C2_09() && noTextoComRevisoes(r.codigo, r.depois), `${r.id}: troca aplicada uma vez (ou mudada depois só pela 1C2-09)`);
      }
      for (const c of ['v67', 'v68', 'v71']) assert.ok(!texto(c).includes('!°'), c);
      // v74: 14 parágrafos, a frase de 1883 contínua e a @nota 9 completa (o trecho voltou inteiro, sem mudança). A contagem é a
      // do texto antes da paragrafação da 1C3-03, que juntou dois parágrafos de v74 (P252): 13 agora, como no registro dela
      const t74 = texto('v74'), t74antes1C3_03 = antesDa1C3_03('v74');
      assert.ok(t74antes1C3_03.includes('\n@paragrafo 14\n') && !t74antes1C3_03.includes('\n@paragrafo 15\n'));
      if (t74antes1C3_03 !== t74) assert.equal((t74.match(/^@paragrafo \d+$/gm) || []).length, ler('revisao-1883/paragrafos-1c3.json').paragrafos.v74.depois);
      assert.ok(t74.includes('assure que leurs peines sont si grandes'));
      const n9 = t74.split(APLICADA_1C2_12() ? '\n@nota 9 1883\n' : '\n@nota 9\n')[1].split('\n\n')[0];
      const fim9 = 'soumettre son esprit aux vérités de foi enseignées par l’Église, il est aussi nécessaire de croire à l’existence du purgatoire que de croire an mystère de l’Incarnation. Le chrétien qui refuserait l’assentiment de sa raison dans l’un et l’autre cas commettrait un péché mortel d’infidélité, et sortirait de la voie du salut.';
      if (!APLICADA_1C2_09()) assert.ok(n9.endsWith(fim9));
      else {
        // a 1C2-09 deu à nota 9 (nota K) o texto de 1883; a forma deixada pela 1C2-06 ficou como variante de 1893
        const k = ler('revisao-1883/registro-notas-tomo4.json').alteracoes.find((a) => a.id === 'v74-1883-1');
        assert.ok(k.variante_1893.endsWith(fim9) && n9 === k.depois);
      }
      assert.equal(t74.split('sortirait de la voie du salut.').length, 2, 'v74: o trecho não ficou também no corpo');
      if (t74antes1C3_03 === t74) assert.equal(CAT.find((s) => s.codigo === 'v74').paragrafos, 14);
      else assert.deepEqual([ler('revisao-1883/paragrafos-1c3.json').paragrafos.v74.antes, CAT.find((s) => s.codigo === 'v74').paragrafos], [14, 13]);
      // o que não era desta aplicação continua como estava: v64-007 (V17), os algarismos soltos (1C2-11),
      // os números de seção mantidos (M) e a referência de v71 (V12, 1C2-07)
      assert.ok(antesDa1C3_03('v64').includes('\n@paragrafo 16\n(Note du Saint.)\n'));
      for (const i of ES.itens.filter((x) => ['R', 'M'].includes(acao[x.id]))) {
        const recebida = i.leitura_recebida.replace(/[⟦⟧]/g, '').trim();
        if (acao[i.id] === 'R' && AP11) {
          // remetido à 1C2-11 e resolvido nela: o algarismo solto virou a chamada da nota sem chamada
          const a11 = AP11.alteracoes.find((a) => a.sermao === i.sermao && recebida.includes(a.antes));
          assert.ok(a11, `${i.id}: resolvido na 1C2-11`);
          assert.equal(texto(i.sermao).split(a11.depois).length, 2, `${i.id}: ${a11.id} no texto`);
          continue;
        }
        // o trecho registrado na conferência, tal qual ou com as trocas de palavras da 1C2-04 e da 1C2-05 (v76: «là» → «la», v76-a001)
        assert.ok(noTextoComRevisoes(i.sermao, recebida), `${i.id}: como estava`);
      }
    }
  });

  test('1C2-07: as três divergências adiadas da V11 (v71, v76-b016, v77-s018) conferidas na imagem de 1883 e aplicadas, e só elas', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t7 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-07');
    assert.ok(t7, '1C2-07 registrada');
    assert.equal(t7.data, '2026-12-14');
    for (const k of ['autorizacao', 'conferencia', 'aplicacao']) assert.ok(t7[k], k);
    // a 1C2-06 foi aprovada antes (ponto de controle 37e72be)
    assert.match(C2.tarefas.andamento.find((a) => a.tarefa === '1C2-06').aprovacao.texto, /37e72be/);
    // as decisões: só os três itens do plano, só ações S, cada uma com a página de 1883 vista na imagem
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4-d.tsv'), 'utf8').split('\n').filter((l) => l && !l.startsWith('#')).map((l) => l.split('\t'));
    assert.deepEqual(tsv.map((c) => [c[0], c[1]]), [['v71-d001', 'S'], ['v76-b016', 'S'], ['v77-s018', 'S']]);
    assert.deepEqual(t7.conferencia.map((c) => c.id), tsv.map((c) => c[0]));
    for (const c of t7.conferencia) {
      assert.equal(c.imagem_confirma, true, c.id);
      for (const k of ['sermao', 'localizacao', 'leitura_recebida', 'leitura_1883', 'pagina_1883_pdf', 'pagina_1883_impressa', 'regra']) assert.ok(c[k], `${c.id}: ${k}`);
    }
    // o registro bate com as decisões, cada troca está no texto uma vez e o trecho antigo saiu
    const RD = ler('revisao-1883/registro-tomo4-d.json').itens;
    assert.deepEqual(RD.map((r) => [r.id, r.acao, r.antes, r.depois]), tsv.map((c) => [c[0], 'S', c[2], c[3]]));
    for (const r of RD) {
      assert.equal(texto(r.codigo).split(r.depois).length, 2, `${r.id}: aplicado uma vez`);
      assert.ok(!texto(r.codigo).includes(r.antes), `${r.id}: trecho antigo fora do texto`);
    }
    // v71: a referência da epígrafe é a de 1883 (V12), na terceira linha do bloco; o resto do bloco é o da 1C2-06
    const ep71 = texto('v71').split('\n@epigrafe\n')[1].split('\n\n')[0].split('\n');
    const EP71 = ler('revisao-1883/epigrafes-tomo4.json').itens.find((i) => i.sermao === 'v71');
    assert.deepEqual(ep71, [...EP71.decisao.depois.slice(0, 2), '(Lévit., xix, 2.)']);
    assert.equal(EP71.evidencia_1883.leitura[2], '(Lévit., xix, 2.)');
    assert.match(REG.decisoes.find((d) => d.id === 'V12').estado, /^aplicada na 1C2-07/);
    // v76-b016: reservado na 1C2-05 (R → 1C2-07) e aplicado aqui; v77-s018: fora da passada de pontuação (V13)
    assert.match(fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4-b.tsv'), 'utf8'), /^v76-b016\tR\t1C2-07/m);
    assert.match(REG.etapas.etapa_1.passada_de_pontuacao.nao_inclui, /^v77-s018/);
    assert.ok(texto('v76').includes('la parole (divine), ô qu’elle est belle'));
    assert.ok(texto('v77').includes('service d’un voisin, se prêtera à tout'));
  });

  test('1C2-08 (fase de revisão): as 165 alterações aplicadas de 1C2-04 a 1C2-07 triadas, as sinalizadas revistas na imagem; nada alterado', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t8 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-08');
    assert.ok(t8, '1C2-08 registrada');
    for (const k of ['autorizacao', 'abrangencia', 'triagem', 'revisao', 'resultado', 'limites', 'nao_feito']) assert.ok(t8[k], k);
    assert.match(C2.tarefas.andamento.find((a) => a.tarefa === '1C2-07').aprovacao.texto, /44b5c6c/);
    const RR = ler('revisao-1883/revisao-registros-tomo4.json');
    // abrangência: exatamente as alterações aplicadas (antes ≠ depois) dos quatro registros, com o mesmo antes e depois
    const aplicadas = ['registro-tomo4.json', 'registro-tomo4-b.json', 'registro-tomo4-c.json', 'registro-tomo4-d.json']
      .flatMap((f) => ler('revisao-1883/' + f).itens.filter((r) => r.antes !== r.depois).map((r) => [f, r.id, r.antes, r.depois]));
    assert.equal(aplicadas.length, 165);
    assert.deepEqual(RR.itens.map((i) => [i.registro, i.id, i.antes, i.depois]), aplicadas);
    assert.equal(RR.resumo.alteracoes_triadas, 165);
    assert.deepEqual(Object.keys(RR.criterios), ['A', 'B', 'C', 'D', 'E', 'F']);
    // sinalizado = algum critério acionado; cada sinalizado tem a revisão na imagem, com conclusão
    for (const i of RR.itens) {
      assert.equal(i.sinalizado, i.criterios.length > 0, i.id);
      for (const c of i.criterios) assert.ok(Object.keys(RR.criterios).includes(c[0]), `${i.id}: ${c}`);
      assert.equal(!!i.revisao, i.sinalizado, `${i.id}: revisão só dos sinalizados, e de todos eles`);
      if (i.revisao) {
        assert.ok(['Confirmado', 'Erro', 'Inconclusivo'].includes(i.revisao.conclusao), i.id);
        assert.equal(i.revisao.leitura_atual, i.depois, i.id);
        assert.ok(i.revisao.leitura_1883 && i.revisao.recorte.caixas_no_pdf.length, i.id);
        assert.deepEqual(i.revisao.pagina_1883_impressa, i.revisao.pagina_1883_pdf.map((p) => p - 8), i.id);
      }
    }
    const conta = (c) => RR.itens.filter((i) => i.revisao?.conclusao === c).length;
    assert.deepEqual(RR.resumo.conclusoes, { Confirmado: conta('Confirmado'), Erro: conta('Erro'), Inconclusivo: conta('Inconclusivo') });
    assert.equal(RR.resumo.sinalizadas, RR.itens.filter((i) => i.sinalizado).length);
    assert.equal(RR.resumo.sinalizadas + RR.resumo.nao_sinalizadas, 165);
    // fase de revisão: nada alterado; cada leitura aplicada continua no texto
    for (const i of RR.itens) assert.ok(noTextoComRevisoes(i.codigo, i.depois), `${i.id}: leitura aplicada no texto`);
    if (conta('Erro') === 0 && conta('Inconclusivo') === 0) assert.match(t8.resultado, /^Nenhuma leitura do OCR aplicada por engano/);
  });

  test('1C2-09: notas de 1883 do tomo 4 conferidas e decididas (V3, V20); depois da aplicação, o texto igual ao decidido', () => {
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    const t9 = C2.tarefas.andamento.find((a) => a.tarefa === '1C2-09');
    assert.ok(t9, '1C2-09 registrada');
    for (const k of ['autorizacao', 'abrangencia', 'resultado', 'casos_indicados', 'simulacao', 'arquivos', 'nao_feito']) assert.ok(t9[k], k);
    const N4 = ler('revisao-1883/notas-tomo4.json');
    assert.equal(N4.tomo, 4);
    assert.equal(N4.tarefa, '1C2-09');
    const ids = N4.notas_1883.map((i) => i.id);
    assert.equal(new Set(ids).size, ids.length);
    assert.equal(ids.length, N4.resumo.notas_1883_examinadas);
    const notasDoSermao = (c) => [...texto(c).matchAll(/^@nota(?: (\S+?)|-sem-chamada)(?: (?:1883|1893|projeto))?\n(.*)$/gm)].map((m) => [m[1] ?? 'sem chamada', m[2]]);
    for (const c of Array.from({ length: 16 }, (_, i) => `v${64 + i}`)) assert.equal(notasDoSermao(c).length, (texto(c).match(/^@nota/gm) || []).length, `${c}: cabeçalho de nota não lido`);
    const corpoDe = (c) => texto(c).split(/^@nota/m)[0];
    const sermoes = Array.from({ length: 16 }, (_, i) => `v${64 + i}`);
    const todas = sermoes.flatMap((c) => notasDoSermao(c).map(([n, t]) => [c, n, t]));
    const ord = (a) => a.map((x) => JSON.stringify(x)).sort();
    assert.equal(N4.notas_do_texto_nao_1883.length, N4.resumo.notas_do_texto_nao_1883);
    assert.equal(N4.resumo.notas_1883_examinadas + N4.resumo.notas_do_texto_nao_1883 - N4.resumo.sem_correspondente, N4.resumo.notas_do_texto_examinadas);
    for (const i of N4.notas_1883) {
      assert.ok(i.decisao_proposta && i.correspondencia.evidencia, i.id);
      assert.deepEqual(i.paginas_1883_pdf.map((p) => p - 8)[0], i.pagina_1883_impressa, i.id);
      if (!i.nota_no_texto) assert.ok(i.inclusao_proposta && i.inclusao_proposta.trecho_com_a_chamada.split('[^+]').length === 2, `${i.id}: inclusão proposta`);
      else if (i.decisao_proposta.startsWith('manter')) assert.equal(i.texto_1883, i.texto_atual, i.id);
      else assert.notEqual(i.texto_1883, i.texto_atual, i.id);
    }
    assert.equal(N4.notas_1883.filter((i) => !i.nota_no_texto).length, N4.resumo.sem_correspondente);
    for (const d of N4.duvidas) assert.ok(ids.includes(d.id) && d.opcoes.length >= 2, d.id);
    // V20: as duas dúvidas decididas
    const v20 = REG.decisoes.find((d) => d.id === 'V20');
    assert.ok(v20 && v20.principio, 'V20 registrada');
    assert.ok(t9.decisoes_do_responsavel?.decisao === 'V20');
    for (const d of N4.duvidas) assert.match(d.estado, /^resolvida \(V20/, d.id);
    assert.equal(N4.resumo.duvidas_resolvidas, N4.duvidas.length);
    const item = (id) => N4.notas_1883.find((i) => i.id === id);
    assert.equal(item('v72-1883-2').inclusao_proposta.texto_da_nota, item('v64-1883-5').texto_1883);
    assert.ok(item('v72-1883-3').texto_1883.endsWith('p. 88.'));
    const l2 = item('v75-1883-2');
    assert.equal(l2.nota_no_texto, null);
    assert.equal(l2.inclusao_proposta.trecho_com_a_chamada, 'voler vers vous[^3][^+]');
    assert.equal(l2.inclusao_proposta.texto_da_nota, l2.texto_1883);
    assert.equal(l2.correspondencia_provavel.nota_no_texto, '3');
    const n3 = N4.notas_do_texto_nao_1883.find((o) => o.sermao === 'v75' && o.nota_no_texto === '3');
    assert.ok(n3 && n3.texto === l2.correspondencia_provavel.texto && /provável/.test(n3.observacao));
    // V17: «(Note du Saint.)» é o §16 até a 1C3-02; a 1C3-03 dividiu o §5 de v64 (P236) e manteve a nota onde estava (V24, P237 e P238):
    // agora é o §17, ainda parágrafo próprio entre «Saint Jean» e «Chrysostome»
    const v64antes1C3_03 = antesDa1C3_03('v64');
    assert.ok(v64antes1C3_03.includes('\n@paragrafo 16\n(Note du Saint.)\n'), 'V17 de v64 sem mudança');
    assert.match(texto('v64'), /miracles\. Saint Jean\n\n@paragrafo \d+\n\(Note du Saint\.\)\n\n@paragrafo \d+\nChrysostome l’appelle/, 'V17 de v64 sem mudança');
    if (!APLICADA_1C2_09()) {
      // antes da aplicação: o texto de cada nota é o registrado em texto_atual; nada acrescentado
      assert.equal(v20.estado, 'decidida, não aplicada');
      assert.equal(todas.length, N4.resumo.notas_do_texto_examinadas);
      const listadas = [
        ...N4.notas_1883.filter((i) => i.nota_no_texto).map((i) => [i.sermao, i.nota_no_texto, i.texto_atual]),
        ...N4.notas_do_texto_nao_1883.map((o) => [o.sermao, o.nota_no_texto, o.texto]),
      ];
      assert.deepEqual(ord(listadas), ord(todas), 'texto atual de cada nota = o registrado; nenhuma nota a mais nem a menos');
      for (const i of N4.notas_1883) {
        assert.equal(corpoDe(i.sermao).split(i.trecho_no_texto).length - 1, 1, `${i.id}: trecho uma vez no corpo`);
        if (!i.nota_no_texto) assert.ok(!notasDoSermao(i.sermao).some(([, t]) => t === i.inclusao_proposta.texto_da_nota), `${i.id}: nada acrescentado`);
      }
      assert.ok(texto('v74').includes('croire an mystère'));
      assert.ok(texto('v77').includes('ses enfants…(sermon sur le martyr des Machabées).'));
      return;
    }
    // depois da aplicação: cada nota de v64–v79 é exatamente a decidida, no número novo
    assert.match(v20.estado, /^aplicada na 1C2-09/);
    const RN = ler('revisao-1883/registro-notas-tomo4.json');
    assert.equal(RN.tarefa, '1C2-09');
    const ren = (c, n) => ren11(c, n === 'sem chamada' ? n : RN.sermoes[c]?.renumeracao[n] ?? n);
    const esperadas = [
      ...N4.notas_1883.filter((i) => i.nota_no_texto).map((i) => [i.sermao, ren(i.sermao, i.nota_no_texto), i.texto_1883]),
      ...N4.notas_do_texto_nao_1883.map((o) => [o.sermao, ren(o.sermao, o.nota_no_texto), o.texto]),
      ...RN.alteracoes.filter((a) => a.tipo === 'inclusão').map((a) => [a.sermao, ren11(a.sermao, a.nota_depois), a.depois]),
    ];
    assert.deepEqual(ord(todas), ord(esperadas), 'notas de v64–v79 = as decididas; nenhuma nota de 1893 eliminada');
    assert.equal(todas.length, N4.resumo.notas_do_texto_examinadas + N4.resumo.sem_correspondente);
    // o registro: uma linha por mudança decidida, com a redação de 1893 como variante
    const mudadas = N4.notas_1883.filter((i) => !i.nota_no_texto || i.texto_1883 !== i.texto_atual);
    assert.deepEqual(RN.alteracoes.map((a) => a.id).sort(), mudadas.map((i) => i.id).sort());
    for (const a of RN.alteracoes) {
      const i = item(a.id);
      if (a.tipo === 'texto de 1883') assert.ok(a.variante_1893 === i.texto_atual && a.depois === i.texto_1883 && a.nota_antes === i.nota_no_texto, a.id);
      else {
        assert.ok(a.depois === i.inclusao_proposta.texto_da_nota && a.corpo_antes === i.trecho_no_texto, a.id);
        assert.equal(a.corpo_depois, i.inclusao_proposta.trecho_com_a_chamada.replace('[^+]', `[^${a.nota_depois}]`), a.id);
        assert.equal(corpoDe(a.sermao).split(a.corpo_depois).length - 1, 1, `${a.id}: chamada no lugar`);
      }
    }
    // os casos indicados e a V20
    assert.ok(!texto('v74').includes('croire an mystère') && texto('v74').includes('croire au mystère'));
    assert.ok(!texto('v77').includes('(sermon sur le martyr des Machabées)'));
    assert.equal(RN.alteracoes.find((a) => a.id === 'v77-1883-3').variante_1893, '(sermon sur le martyr des Machabées)');
    // a 1C3-03 abriu parágrafo depois da chamada (P253, linha recuada em 1883): o trecho é conferido no texto anterior, e agora com a quebra
    assert.ok(antesDa1C3_03('v75').split(/^@nota/m)[0].includes('pour voler vers vous[^3][^4]. Si nous lisons'));
    assert.match(corpoDe('v75'), /pour voler vers vous\[\^3\]\[\^4\]\.(?: |\n\n@paragrafo \d+\n)Si nous lisons/);
    assert.deepEqual(notasDoSermao('v75').filter(([n]) => n === '3' || n === '4').map(([, t]) => t), [n3.texto, l2.texto_1883]);
    assert.ok(notasDoSermao('v72').some(([n, t]) => n === '14' && t.endsWith('p. 88.')));
    assert.ok(notasDoSermao('v64').some(([n, t]) => n === ren11('v64', '6') && t.endsWith('(Note du Vénérable.)')));
  });

  test('1C2-10: cabeçalhos de 1883 (V4) nos 16 sermões de 1883 do tomo 4, conferidos na imagem; só o @cabecalho muda', () => {
    const t10 = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-10');
    assert.ok(t10, '1C2-10 registrada');
    for (const k of ['autorizacao', 'conferencia', 'resultado', 'convencoes', 'camada_1893', 'verificacao', 'arquivos', 'nao_feito']) assert.ok(t10[k], k);
    const CB = ler('revisao-1883/cabecalhos-tomo4.json');
    assert.deepEqual(CB.itens.map((i) => i.codigo), Array.from({ length: 16 }, (_, i) => `v${64 + i}`));
    const cabDe = (c) => texto(c).match(/^@cabecalho\n((?:.+\n)+?)\n/m)[1].trimEnd().split('\n');
    const chamadas = (ls) => ls.join('\n').match(/\[\^[^\]]+\]/g) || [];
    for (const i of CB.itens) {
      assert.equal(i.pagina_1883_impressa, i.pagina_1883_pdf - 8, i.codigo);
      assert.equal(i.pagina_1883_pdf, CAT.find((s) => s.codigo === i.codigo).paginas_1883_pdf[0], i.codigo);
      assert.ok(i.linhas_1883.length >= 1 && i.decisao.startsWith('V4'), i.codigo);
      assert.equal(JSON.stringify(i.cabecalho_antes) !== JSON.stringify(i.cabecalho_depois), i.mudancas.length > 0, `${i.codigo}: mudanças registradas`);
      assert.deepEqual(chamadas(i.cabecalho_depois), chamadas(i.cabecalho_antes), `${i.codigo}: chamadas do cabeçalho`);
      // a forma de 1893 continua preservada: no registro e no catálogo (campo cabecalho até a 1C2-13; depois, campo cabecalho_1893,
      // e o campo cabecalho passa à forma de 1883 do arquivo)
      const sc = CAT.find((s) => s.codigo === i.codigo);
      const cat = FEITA_1C2_13() ? sc.cabecalho_1893 : sc.cabecalho;
      assert.deepEqual(cat.slice(0, i.cabecalho_antes.length), i.cabecalho_antes.map((l) => l.replace(/\[\^[^\]]+\]/g, '')), `${i.codigo}: cabeçalho de 1893 no catálogo`);
      if (FEITA_1C2_13()) assert.deepEqual(sc.cabecalho, i.cabecalho_depois.map((l) => l.replace(/\[\^[^\]]+\]/g, '')), `${i.codigo}: cabeçalho de 1883 no catálogo`);
      // a forma decidida: sem ponto final e sem os acréscimos de 1893
      for (const l of i.cabecalho_depois) assert.ok(!/\.(\[\^[^\]]+\])?$/.test(l) && !/SERMON\)/.test(l) && !/ {2}/.test(l), `${i.codigo}: «${l}»`);
      assert.deepEqual(cabDe(i.codigo), i.cabecalho_depois, `${i.codigo}: cabeçalho aplicado`);
    }
    assert.deepEqual(CB.itens.filter((i) => i.mudancas.length).map((i) => i.codigo), ['v64', 'v66', 'v67', 'v68', 'v71', 'v73', 'v76', 'v77', 'v78']);
    assert.deepEqual(cabDe('v77'), ['SUR LA RELIGION']);
    assert.deepEqual(cabDe('v64').slice(-1), ['Sur la Croix']);
    assert.equal(CB.resumo.duvidas, 0);
  });

  test('1C2-11: chamadas de nota de v64–v79 conferidas e decididas; depois da aplicação, as seis decisões no texto e só elas; 1C2-09 e 1C2-10 aprovadas', () => {
    const A = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento;
    for (const [id, commit] of [['1C2-09', 'b9cf3ff'], ['1C2-10', '503b7f9']]) {
      const t = A.find((a) => a.tarefa === id);
      assert.equal(t.estado, `concluída e aprovada (2026-12-14; ponto de controle ${commit})`, id);
      assert.ok(t.aprovacao.texto.includes(commit) && t.historico_do_estado.length === 1, `${id}: aprovação registrada e estado anterior preservado`);
    }
    const t11 = A.find((a) => a.tarefa === '1C2-11');
    assert.ok(t11, '1C2-11 registrada');
    for (const k of ['autorizacao', 'conferencia', 'criterios', 'resultado', 'decisoes_propostas', 'simulacao', 'verificacao', 'arquivos', 'nao_feito']) assert.ok(t11[k], k);
    const CH = ler('revisao-1883/chamadas-tomo4.json');
    assert.equal(CH.tarefa, '1C2-11');
    assert.equal(CH.ponto_de_partida, '503b7f9');
    const sermoes = Array.from({ length: 16 }, (_, i) => `v${64 + i}`);
    // as 32 chamadas de 1883 (as dos 32 rodapés da 1C2-09), todas vistas na imagem, com página e decisão
    assert.equal(CH.chamadas_1883.length, 32);
    assert.equal(CH.resumo.chamadas_1883.vistas_na_imagem, 32);
    const porSit = {};
    for (const c of CH.chamadas_1883) {
      assert.ok(sermoes.includes(c.sermao) && c.sinal_1883 && c.trecho_1883 && c.decisao && c.evidencia && c.classificacao, c.id);
      assert.equal(c.pagina_1883_impressa, c.pagina_1883_pdf - 8, c.id);
      assert.equal(c.recorte.pagina_pdf, c.pagina_1883_pdf, c.id);
      porSit[c.situacao_curta] = (porSit[c.situacao_curta] || 0) + 1;
    }
    assert.deepEqual(porSit, CH.resumo.chamadas_1883.por_situacao);
    assert.deepEqual(porSit, { 'mesmo ponto': 29, 'ausente (vestígio)': 1, deslocada: 1, 'chamada única para duas partes': 1 });
    // contagens do texto de trabalho, tiradas dos arquivos (antes da aplicação da 1C2-11)
    const chamadas = sermoes.flatMap((c) => texto(c).split(/^@nota/m)[0].match(/\[\^[^\]]+\]/g) || []);
    const notas = sermoes.flatMap((c) => texto(c).match(/^@nota(?: \S+?|-sem-chamada)(?: (?:1883|1893|projeto))?$/gm) || []);
    assert.equal(notas.length, sermoes.reduce((n, c) => n + (texto(c).match(/^@nota/gm) || []).length, 0), 'cabeçalho de nota não lido');
    const semChamada = sermoes.filter((c) => /^@nota-sem-chamada/m.test(texto(c)));
    const aplicada = !!t11.aplicacao;
    if (!aplicada) {
      assert.equal(chamadas.length, CH.resumo.chamadas_do_texto_examinadas);
      assert.equal(notas.length, CH.resumo.notas_examinadas);
      assert.deepEqual(semChamada, ['v64', 'v69', 'v75', 'v76', 'v79']);
    }
    const R = CH.resumo;
    assert.equal(R.chamadas.corretas + R.chamadas.deslocadas, R.chamadas_do_texto_examinadas);
    assert.equal(R.chamadas.corretas + R.chamadas.deslocadas + R.chamadas.ausentes, R.notas_examinadas);
    assert.equal(R.correspondencias.inconclusivas, 0);
    // as notas sem chamada: todas com vestígio no ponto
    assert.deepEqual(CH.notas_sem_chamada.map((n) => n.sermao), ['v64', 'v69', 'v75', 'v76', 'v79']);
    // 9 decisões: 6 alteram o texto, 3 mantêm; cada troca fica dentro do seu sermão
    assert.deepEqual(CH.decisoes.map((d) => d.id), ['v64-k01', 'v64-k02', 'v69-k01', 'v75-k01', 'v76-k01', 'v79-k01', 'v64-m01', 'v75-m01', 'v75-m02']);
    for (const d of CH.decisoes) {
      assert.ok(d.justificativa && d.leitura_1883 && d.pagina_1883_impressa === d.pagina_1883_pdf - 8, d.id);
      if (d.tipo === 'manter') { assert.ok(!d.trocas, d.id); continue; }
      for (const [antes, depois] of d.trocas) {
        assert.equal(antes.replace(/\[\^[^\]]+\]|\s*\d(?=\s*[.;])/g, '').replace(/\s+/g, ''), depois.replace(/\[\^[^\]]+\]/g, '').replace(/\s+/g, ''), `${d.id}: só a chamada muda`);
        if (!aplicada) assert.equal(texto(d.sermao).split(/^@nota/m)[0].split(antes).length, 2, `${d.id}: «${antes}» uma vez no corpo atual`);
      }
    }
    assert.equal(CH.simulacao.erros, 0);
    // fase sem aplicação: o texto oficial continua como estava (V17 e V20 sem mudança)
    if (!aplicada) {
      assert.ok(texto('v64').includes('Dieu Tout-Puissant 3. Une personne') && texto('v64').includes('se mit à marcher[^10].'));
      for (const [c, v] of [['v69', 'personnes 1.'], ['v75', 'divin 2 ;'], ['v76', 'condamner 1 ;'], ['v79', 'terre 2.']]) assert.ok(texto(c).includes(v), `${c}: vestígio sem mudança`);
    }
    if (aplicada) {
      assert.equal(t11.aplicacao.ponto_de_partida, 'bbc82c5');
      const AP = ler('revisao-1883/registro-chamadas-tomo4.json');
      assert.equal(AP.tarefa, '1C2-11');
      // nenhuma nota sem chamada em v64–v79; cada chamada com a sua nota
      assert.deepEqual(semChamada, []);
      assert.equal(chamadas.length, CH.resumo.notas_examinadas);
      assert.equal(notas.length, CH.resumo.notas_examinadas);
      // as seis decisões e só elas: cada troca do registro é uma troca decidida, com o número final da chamada
      const decididas = CH.decisoes.filter((d) => d.trocas).flatMap((d) => d.trocas.map(([antes, depois]) => [d.id, antes, depois]));
      assert.equal(AP.alteracoes.length, decididas.length);
      AP.alteracoes.forEach((a, k) => {
        const [id, antes, depois] = decididas[k];
        assert.equal(a.id, id);
        assert.equal(a.antes, antes);
        assert.equal(a.depois.replace(/\[\^\d+\]/g, '[^#]'), depois.replace(/\[\^[^\]]+\]/g, '[^#]'), `${id}: depois`);
        const corpo = texto(a.sermao).split(/^@nota/m)[0];
        assert.equal(corpo.split(a.depois).length, 2, `${id}: «${a.depois}» uma vez no corpo`);
        assert.ok(!corpo.includes(antes), `${id}: «${antes}» saiu do corpo`);
      });
      // cada chamada nova ou movida aponta para a nota decidida
      const notaNoPonto = (c, ponto) => {
        const t = texto(c), corpo = t.split(/^@nota/m)[0];
        assert.equal(corpo.split(ponto).length, 2, `${c}: «${ponto}» uma vez no corpo`);
        const n = corpo.slice(corpo.indexOf(ponto) + ponto.length - 2).match(/^\[\^(\d+)\]/)[1];
        return t.match(new RegExp(`^@nota ${n}(?: (?:1883|1893|projeto))?\\n(.*)$`, 'm'))[1];
      };
      for (const d of CH.decisoes.filter((x) => x.nota_texto_inicio)) assert.ok(notaNoPonto(d.sermao, d.depois_no_texto).startsWith(d.nota_texto_inicio), `${d.id}: a chamada aponta para a nota decidida`);
      // v64: notas A nº 1, nº 2 e nº 3 na estrutura decidida (k01, m01, k02)
      const N4 = ler('revisao-1883/notas-tomo4.json');
      const t1883 = (id) => N4.notas_1883.find((i) => i.id === id).texto_1883;
      assert.equal(notaNoPonto('v64', 'colère d’un Dieu Tout-Puissant[^'), t1883('v64-1883-1'));
      assert.equal(notaNoPonto('v64', 'pour jamais dans les abîmes[^'), t1883('v64-1883-2'));
      assert.equal(notaNoPonto('v64', 'on apporta un mort[^'), t1883('v64-1883-5'));
      assert.ok(texto('v64').includes('le mort se leva et se mit à marcher. Cette croix'), 'v64: «marcher» sem chamada');
      // v75: notas L e L nº 2 distintas, cada uma com a sua chamada (m01, m02; V20)
      assert.equal(notaNoPonto('v75', 'bien des années à souffrir[^'), t1883('v75-1883-1'));
      assert.equal(notaNoPonto('v75', 'pour voler vers vous[^3][^'), t1883('v75-1883-2'));
      assert.notEqual(notaNoPonto('v75', 'pour voler vers vous[^'), t1883('v75-1883-2'));
    }
    assert.ok(texto('v64').includes('(Note du Saint.)'), 'V17 sem mudança');
    assert.ok(texto('v75').includes('pour voler vers vous[^3][^4].'), 'V20 sem mudança');
    assert.match(REG.etapas.etapa_1.subetapas['1C2'].estado, aplicada ? /aplicação da 1C2-11 concluída .*; aguarda a avaliação do responsável; 1C2-12 em diante não iniciadas$|aplicação da 1C2-11 concluída .*; aprovada \(ponto de controle 6954317\); 1C2-12: / : /aplicação da 1C2-11 e 1C2-12 em diante não iniciadas$/);
  });

  test('1C2-12: origem documental das 314 notas de v64–v85, com evidência; 1C2-11 aprovada; antes da aplicação nenhuma marca, depois cada nota com a marca decidida e só isso', () => {
    const A = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento;
    const t11 = A.find((a) => a.tarefa === '1C2-11');
    assert.equal(t11.estado, 'concluída e aprovada (2026-12-14; ponto de controle 6954317)');
    assert.ok(t11.aprovacao.texto.includes('6954317') && t11.historico_do_estado.length === 2, '1C2-11: aprovação registrada e estados anteriores preservados');
    const t12 = A.find((a) => a.tarefa === '1C2-12');
    assert.ok(t12, '1C2-12 registrada');
    for (const k of ['autorizacao', 'criterios', 'resultado', 'casos_de_atencao', 'simulacao', 'verificacao', 'fora_do_escopo', 'arquivos', 'nao_feito']) assert.ok(t12[k], k);
    const OR = ler('revisao-1883/origem-notas-tomo4.json');
    assert.equal(OR.tarefa, '1C2-12');
    assert.equal(OR.ponto_de_partida, '6954317');
    assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'origem-notas-tomo4.rascunho.json')), 'rascunho da pausa substituído pelo registro');
    const sermoes = Array.from({ length: 22 }, (_, i) => `v${64 + i}`);
    // todas as notas dos 22 sermões, na ordem dos arquivos, com o mesmo número e texto
    const notasDoArquivo = (c) => [...texto(c).matchAll(/^@nota(?: (\S+)|-sem-chamada)( (?:1883|1893|projeto))?\n(.*)$/gm)].map((m) => ({ nota: m[1] ?? 'sem chamada', marca: m[2], texto: m[3] }));
    const aplicada = Boolean(OR.aplicacao);
    assert.equal(aplicada, APLICADA_1C2_12(), 'aplicação registrada nos dois registros');
    // (a 1C3-05 muda, pela V22, uma nota de 1893 de v82: o texto do registro com essa troca, e só ela)
    let trocadas = 0;
    const comTroca = (c, t) => {
      const x = NOTAS_1893_TROCADAS.find(([c2, a]) => c2 === c && a === t);
      if (x) trocadas++;
      return x ? x[2] : t;
    };
    for (const c of sermoes) {
      const arq = notasDoArquivo(c);
      const reg = OR.notas.filter((e) => e.sermao === c);
      assert.deepEqual(arq.map((x) => [x.nota, x.texto]), reg.map((e) => [e.nota, comTroca(c, e.texto)]), `${c}: notas do registro`);
      if (!aplicada) assert.ok(arq.every((x) => !x.marca), `${c}: marca de origem antes da aplicação`);
      else assert.deepEqual(arq.map((x) => x.marca?.trim()), reg.map((e) => e.origem_proposta), `${c}: marca de origem decidida em cada nota`);
      assert.equal(arq.length, (texto(c).match(/^@nota/gm) || []).length, `${c}: cabeçalho de nota não lido`);
    }
    assert.equal(trocadas, NOTAS_1893_TROCADAS.length, 'cada troca registrada da 1C3-05 cai numa nota do registro');
    assert.ok(NOTAS_1893_TROCADAS.every(([c]) => c === 'v82'), 'só a nota da V22 em v82');
    assert.equal(OR.notas.length, 314);
    const por = { 1883: 0, 1893: 0, projeto: 0, inconclusiva: 0 };
    for (const e of OR.notas) por[e.origem_proposta]++;
    assert.deepEqual(por, { 1883: 34, 1893: 280, projeto: 0, inconclusiva: 0 });
    assert.deepEqual(OR.resumo.por_origem, por);
    // 1883: cada uma é uma nota do inventário da 1C2-09, com página de 1883; nenhuma nos inéditos
    const N4 = ler('revisao-1883/notas-tomo4.json').notas_1883;
    const ids = new Set();
    for (const e of OR.notas.filter((x) => x.origem_proposta === '1883')) {
      const n = N4.find((x) => x.id === e.evidencia.nota_1883);
      assert.ok(n && n.sermao === e.sermao && e.evidencia.pagina_1883_pdf === n.pagina_1883_pdf && e.evidencia.origem_1883 === n.origem_1883, `${e.sermao} nota ${e.nota}`);
      assert.ok(!CAT.find((s) => s.codigo === e.sermao).inedito, `${e.sermao}: inédito com nota de 1883`);
      ids.add(n.id);
    }
    assert.equal(ids.size, N4.length, 'cada nota de 1883 do inventário aparece uma vez');
    // 1893: prova positiva na transcrição (texto da importação e rodapé numerado nas páginas do sermão), não só a ausência em 1883
    for (const e of OR.notas.filter((x) => x.origem_proposta === '1893')) {
      const ev = e.evidencia;
      assert.ok(ev.ausencia_em_1883 && ev.texto_igual_ao_importado === true, `${e.sermao} nota ${e.nota}: ausência e texto da importação`);
      assert.ok(ev.rodapes_na_transcricao.length >= (ev.notas_do_sermao_com_o_mesmo_texto ?? 1), `${e.sermao} nota ${e.nota}: rodapé na transcrição`);
      assert.ok(ev.na_transcricao_de_1893.ocorrencias_nas_paginas_do_sermao >= 1 && ev.na_transcricao_de_1893.modo === 'texto inteiro', `${e.sermao} nota ${e.nota}: texto na transcrição`);
      for (const [pg] of ev.rodapes_na_transcricao) assert.ok(pg >= ev.paginas_do_sermao_na_transcricao[0] && pg <= ev.paginas_do_sermao_na_transcricao[1] + 1, `${e.sermao} nota ${e.nota}: rodapé fora das páginas do sermão`);
      const santo = /\b(?:[Ll]e|du) Saint\b(?![-\u2011]| [A-ZÉ][a-zé])/.test(e.texto);
      assert.equal(Boolean(ev.ressalva_de_redacao), santo, `${e.sermao} nota ${e.nota}: ressalva de redação`);
    }
    assert.equal(OR.notas.filter((x) => x.evidencia.ressalva_de_redacao).length, 20);
    assert.equal(OR.redacao_da_transcricao.prova_nas_notas_de_1883.length, 13);
    assert.equal(OR.notas.filter((x) => x.origem_proposta === '1893' && x.sermao >= 'v80').length, 96);
    // casos de atenção: V17, nota K, V20, v77
    const nota = (c, n) => OR.notas.find((e) => e.sermao === c && e.nota === n);
    assert.equal(nota('v64', '7').origem_proposta, '1883');
    assert.match(nota('v64', '7').texto, /\(Note du Vénérable\.\)$/);
    assert.match(nota('v64', '7').evidencia.observacao, /V17/);
    assert.ok(texto('v64').includes('(Note du Saint.)'), 'V17 sem mudança');
    assert.equal(nota('v74', '9').origem_proposta, '1883');
    assert.match(nota('v74', '9').evidencia.origem_1883, /K/);
    assert.equal(nota('v75', '3').origem_proposta, '1893');
    assert.equal(nota('v75', '4').origem_proposta, '1883');
    assert.notEqual(nota('v75', '3').texto, nota('v75', '4').texto);
    assert.equal(nota('v77', '6').origem_proposta, '1883');
    assert.ok(OR.variantes_1893.some((v) => v.id === 'v77-1883-3' && v.onde_estava === 'no corpo do sermão' && v.variante_1893), 'v77: variante de 1893 registrada');
    // comentários alheios à obra (plano): cada nota achada lida, nenhuma retirada
    assert.ok(OR.comentarios_alheios_a_obra.notas_achadas.length >= 1 && OR.comentarios_alheios_a_obra.notas_achadas.every((a) => a.leitura !== 'SEM LEITURA'));
    // simulação das marcas: só as linhas @nota, uma marca por nota
    assert.equal(OR.simulacao.erros, 0);
    assert.equal(OR.simulacao.linhas_marcadas, 314);
    assert.deepEqual(OR.simulacao.por_marca, { 1893: 280, 1883: 34 });
    assert.match(REG.etapas.etapa_1.subetapas['1C2'].estado, aplicada ? (FEITA_1C2_14() ? /aplicação da 1C2-12 concluída em 2026-12-15 .*; aprovada \(ponto de controle 65b6cbd\); 1C2-13 \(catálogo e medida final\) concluída em 2026-12-15 .*; aprovada \(ponto de controle 235ed4d\); 1C2-14 \(testes e diffs\) concluída em 2026-12-15 .*$/ : FEITA_1C2_13() ? /aplicação da 1C2-12 concluída em 2026-12-15 .*; aprovada \(ponto de controle 65b6cbd\); 1C2-13 \(catálogo e medida final\) concluída em 2026-12-15 .*; aguarda a avaliação do responsável; 1C2-14 em diante não iniciadas$/ : /aplicação da 1C2-12 concluída em 2026-12-15 .*; aguarda a avaliação do responsável; 1C2-13 em diante não iniciadas$/) : /1C2-12: fase de levantamento, conferência e decisão .* sem aplicação; aguarda a avaliação do responsável; aplicação da 1C2-12 e 1C2-13 em diante não iniciadas$/);
    if (aplicada) {
      const t12 = A.find((a) => a.tarefa === '1C2-12');
      assert.equal(OR.aplicacao.ponto_de_partida, '58e94de');
      assert.equal(t12.aplicacao.ponto_de_partida, '58e94de');
      assert.ok(t12.aprovacao_da_conferencia.texto.includes('Autorizo a aplicação'), '1C2-12: aprovação da conferência registrada');
      if (t12.aprovacao) {
        // aprovação da 1C2-12 registrada no início da 1C2-13; os estados anteriores continuam no histórico
        assert.equal(t12.estado, 'concluída e aprovada (2026-12-15; ponto de controle 65b6cbd)');
        assert.ok(t12.aprovacao.texto.includes('«Aprovo a 1C2-12»') && t12.aprovacao.registrada_em === '1C2-13');
        assert.equal(t12.historico_do_estado.length, 2);
        assert.match(t12.historico_do_estado[1].estado, /aplicação; aguarda a avaliação do responsável$/);
      } else assert.equal(t12.historico_do_estado.length, 1, '1C2-12: estado anterior preservado');
      assert.equal(OR.aplicacao.linhas_marcadas, 314);
      assert.deepEqual(OR.aplicacao.por_marca, OR.simulacao.por_marca);
      // nenhuma nota de v64–v85 sem marca; os outros tomos e o catálogo não entram nesta tarefa
      for (const c of sermoes) assert.ok(!/^@nota(?: \d+|-sem-chamada)$/m.test(texto(c)), `${c}: nota sem marca`);
    }
  });

  test('1C2-13: medida final do tomo 4 (cada diferença restante explicada, vistas e não vistas separadas pela V18) e catálogo e @conferencia de v64–v85 iguais aos arquivos', () => {
    const A = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento;
    const t13 = A.find((a) => a.tarefa === '1C2-13');
    if (!FEITA_1C2_13()) {
      assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'medida-tomo4.json')), 'medida antes da 1C2-13');
      return;
    }
    for (const k of ['autorizacao', 'medida_final', 'catalogo', 'conferencia_nos_arquivos', 'verificacao', 'fora_do_escopo', 'arquivos', 'nao_feito']) assert.ok(t13[k], k);
    if (t13.aprovacao) assert.equal(t13.estado, 'concluída e aprovada (2026-12-15; ponto de controle 235ed4d)');
    else assert.match(t13.estado, /^concluída \(2026-12-15\): catálogo e medida final/);
    assert.match(t13.ponto_de_partida, /^65b6cbd /);
    assert.ok(t13.autorizacao.texto.includes('«Autorizo a 1C2-13»'));
    const M = ler('revisao-1883/medida-tomo4.json');
    const LEV = ler('revisao-1883/levantamento-tomo4.json');
    // antes: o levantamento da 1C2-02; depois: cada diferença com explicação e base
    assert.equal(M.antes.diferencas, LEV.itens.length);
    assert.equal(M.antes.diferencas, 1114);
    assert.equal(M.depois.diferencas, M.itens.length);
    assert.equal(M.depois.sem_explicacao, 0);
    const idsAntes = new Set(LEV.itens.map((i) => i.id));
    const pareados = M.itens.filter((x) => x.item_antes).map((x) => x.item_antes);
    assert.equal(new Set(pareados).size, pareados.length, 'item de antes pareado duas vezes');
    assert.ok(pareados.every((id) => idsAntes.has(id)));
    assert.equal(M.depois.pareadas_com_antes + M.depois.novas, M.itens.length);
    assert.equal(M.depois.pareadas_com_antes + M.resolvidas.total, M.antes.diferencas, 'cada diferença de antes continua ou foi resolvida');
    assert.equal(Object.values(M.resolvidas.por_decisao).reduce((a, b) => a + b, 0), M.resolvidas.total);
    // V18: vistas na imagem (com a tarefa) separadas das não vistas; não vista só por regra (V13, V11) ou ruído do OCR (V18)
    const vistas = M.itens.filter((x) => x.vista_na_imagem);
    for (const x of M.itens) {
      assert.ok(x.explicacao && x.base, `${x.id}: sem explicação`);
      assert.equal(x.vista_na_imagem, !!x.vista_em, `${x.id}: vista_em`);
      if (!x.vista_na_imagem) {
        const regra = { pontuacao: 'V13', ortografia: 'V11', hifens: 'V11/V14' }[x.categoria];
        assert.ok(x.base === regra || (x.triagem === 'ruido' && x.base === 'V18'), `${x.id}: não vista fora das regras (${x.base})`);
        assert.match(x.explicacao, /^não vista na imagem: /, x.id);
      } else assert.ok(['1C2-03', '1C2-05', '1C2-06', '1C2-09', '1C2-13'].includes(x.vista_em), `${x.id}: ${x.vista_em}`);
    }
    assert.equal(vistas.length, M.depois.vistas_na_imagem);
    assert.equal(M.itens.length - vistas.length, M.depois.nao_vistas);
    assert.equal(Object.values(M.depois.nao_vistas_por_base).reduce((a, b) => a + b, 0), M.depois.nao_vistas);
    // a correção dos 8 algarismos no lugar de letras (autorizada na 1C2-15) refez a medida: 982 -> 980, uma diferença V13 e uma V18
    // deixam de ser acusadas (a pontuação junto do «0» que o OCR 1 lia), e só elas
    if (M.refeita) {
      assert.equal(M.refeita.diferencas_antes_da_correcao, 982);
      assert.equal(M.depois.diferencas, 980);
      assert.match(M.refeita.tarefa, /^1C2-15 .*«Corrigir os 8 casos»/);
      assert.deepEqual(Object.entries(M.resolvidas.por_decisao).filter(([k]) => k.startsWith('1C2-15')).map(([, n]) => n), [2]);
      assert.deepEqual(M.depois.nao_vistas_por_base, { V11: 150, 'V11/V14': 85, V13: 421, V18: 221 });
    } else assert.deepEqual(M.depois.nao_vistas_por_base, { V11: 150, 'V11/V14': 85, V13: 422, V18: 222 });
    assert.equal(M.itens.filter((x) => x.vista_em === '1C2-13').length, 5);
    // uma troca decidida que a diferença ainda acusa só pode ser resto do OCR, explicado
    const aplicadas = new Set(['registro-tomo4.json', 'registro-tomo4-b.json', 'registro-tomo4-c.json', 'registro-tomo4-d.json']
      .flatMap((f) => ler(`revisao-1883/${f}`).itens).filter((r) => r.antes !== r.depois && r.acao !== 'R').map((r) => r.id));
    for (const x of M.itens.filter((y) => aplicadas.has(y.item_antes))) assert.match(x.explicacao, /^troca aplicada na 1C2-0\d .*a diferença que resta é do OCR/, x.id);
    // v64 «(Note du Saint.)»: continua pendência V17
    assert.ok(M.itens.some((x) => x.sermao === 'v64' && /^pendência V17, sem decisão/.test(x.explicacao)));
    // quinta classe da V18: o que o levantamento não conta; cada mudança de contador explicada
    assert.deepEqual(M.fora_da_contagem.antes, LEV.fora_da_contagem);
    const chaves = new Set([...Object.keys(M.fora_da_contagem.antes), ...Object.keys(M.fora_da_contagem.depois)]);
    for (const k of chaves) {
      const a = M.fora_da_contagem.antes[k] ?? 0, d = M.fora_da_contagem.depois[k] ?? 0;
      if (a === d) assert.ok(!M.fora_da_contagem.mudancas[k], k);
      else assert.ok(M.fora_da_contagem.mudancas[k]?.explicacao && M.fora_da_contagem.mudancas[k].antes === a && M.fora_da_contagem.mudancas[k].depois === d, `${k}: mudança sem explicação`);
    }
    // os parênteses da V11 continuam no texto (5 trechos mudados por decisões posteriores, com o trecho de agora);
    // a medida é do texto revisto pela 1C2: sem as trocas da V13 (pontuação de fora dos parênteses, que a V11 deixou para ela)
    const P = ler('revisao-1883/parenteses-tomo4.json').itens.filter((i) => ['A', 'P'].includes(i.acao) && i.depois);
    assert.equal(M.parenteses_V11.registrados, P.length);
    const mudados = new Map(M.parenteses_V11.trecho_mudado_por_decisao_posterior.map((m) => [m.id, m]));
    for (const i of P) {
      const t1c2 = textoAntesDaV13(i.sermao) ?? '';
      if (t1c2.includes(i.depois)) assert.ok(!mudados.has(i.id), i.id);
      else assert.ok(mudados.get(i.id) && t1c2.includes(mudados.get(i.id).agora) && /[()]/.test(mudados.get(i.id).agora), `${i.id}: parêntese da V11 fora do texto`);
    }
    assert.equal(M.parenteses_V11.trecho_igual + mudados.size, P.length);
    // por sermão
    for (let n = 64; n <= 79; n++) {
      const c = `v${n}`, ps = M.por_sermao[c];
      assert.equal(ps.depois, M.itens.filter((x) => x.sermao === c).length, c);
      assert.equal(ps.vistas_na_imagem + ps.nao_vistas, ps.depois, c);
    }
    // catálogo de v64–v85: igual aos arquivos
    // (com a correção dos 8 algarismos autorizada na 1C2-15, registro-tomo4-e.json, quando existe: as suas trocas contam no catálogo)
    const regs = ['registro-tomo4.json', 'registro-tomo4-b.json', 'registro-tomo4-c.json', 'registro-tomo4-d.json', 'registro-tomo4-e.json']
      .filter((f) => fs.existsSync(path.join(V, 'revisao-1883', f))).flatMap((f) => ler(`revisao-1883/${f}`).itens);
    for (let n = 64; n <= 85; n++) {
      const c = `v${n}`, t = texto(c), s = CAT.find((x) => x.codigo === c);
      assert.equal(s.paragrafos, (t.match(/^@paragrafo \d+$/gm) || []).length, `${c}: parágrafos`);
      assert.equal(s.notas, (t.match(/^@nota \d+ (1883|1893|projeto)$/gm) || []).length, `${c}: notas`);
      const orig = {};
      for (const m of t.matchAll(/^@nota(?: \d+|-sem-chamada) (1883|1893|projeto)$/gm)) orig[m[1]] = (orig[m[1]] || 0) + 1;
      assert.deepEqual(s.notas_por_origem, orig, `${c}: notas_por_origem`);
      const cab = t.match(/^@cabecalho\n((?:.+\n)+?)\n/m)[1].trimEnd().split('\n').map((l) => l.replace(/\[\^[^\]]+\]/g, ''));
      assert.deepEqual(s.cabecalho, cab, `${c}: cabeçalho`);
      assert.ok(cab.includes(s.titulo) && cab.includes(s.ocasiao) && !s.titulo.startsWith('('), `${c}: título e ocasião do cabeçalho`);
      const pars = [...t.matchAll(/^@paragrafo \d+\n(.*)$/gm)].map((m) => m[1]);
      assert.equal(s.palavras, (pars.join(' ').match(/[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+/g) || []).length, `${c}: palavras`);
      if (n <= 79) {
        const keys = Object.keys(s);
        assert.equal(keys[keys.indexOf('cabecalho') + 1], 'cabecalho_1893', `${c}: cabecalho_1893 depois de cabecalho`);
        assert.notDeepEqual(s.cabecalho_1893, s.cabecalho, c);
        const r = s.revisao_1883, meus = regs.filter((x) => x.codigo === c);
        assert.equal(r.estado, 'aplicada');
        assert.equal(r.medida_final, 'revisao-1883/medida-tomo4.json');
        for (const f of [...r.registros, ...r.outros_registros]) assert.ok(fs.existsSync(path.join(V, f)), f);
        assert.equal(r.diferencas_conferidas, meus.length, c);
        assert.equal(r.trocadas, meus.filter((x) => ['A', 'T', 'S'].includes(x.acao)).length, c);
        assert.equal(r.hifens_tirados, meus.filter((x) => x.acao === 'H').length, c);
        assert.equal(r.mantidas_ruido_do_ocr, meus.filter((x) => x.acao === 'M').length, c);
        assert.equal(r.remetidas, meus.filter((x) => x.acao === 'R').length, c);
        assert.equal(r.agrupadas + r.em_duvida, 0, c);
      } else {
        assert.ok(!s.cabecalho_1893 && !s.revisao_1883, `${c}: inédito`);
        assert.match(t, /^@conferencia só com transcrição \(decisão V1\)$/m, c);
      }
    }
    // os títulos que eram a referência da epígrafe passam ao título do sermão
    assert.equal(CAT.find((x) => x.codigo === 'v65').titulo, 'FÊTE DE SAINT JEAN-BAPTISTE');
    assert.equal(CAT.find((x) => x.codigo === 'v64').cabecalho_1893.at(-1), '(S. PAUL AUX COLOSS., I, 20.)');
    conferenciaDoTomo4(texto);
  });

  test('1C2-14: cada mudança do tomo 4 desde b1b5139 é exatamente a registrada (auditoria dos diffs), a camada de 1893 guardada, e as regras dos tomos 1–3 valem para o tomo 4', () => {
    const A = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento;
    const t14 = A.find((a) => a.tarefa === '1C2-14');
    if (!FEITA_1C2_14()) {
      assert.ok(!fs.existsSync(path.join(V, 'revisao-1883', 'auditoria-tomo4.json')), 'auditoria antes da 1C2-14');
      return;
    }
    for (const k of ['autorizacao', 'auditoria_dos_diffs', 'ferramenta_corrigida', 'conferencia_das_ferramentas', 'testes', 'arquivos', 'nao_feito']) assert.ok(t14[k], k);
    assert.ok(t14.autorizacao.texto.includes('«Sim pode fazer elas juntas»'));
    assert.match(t14.ponto_de_partida, /^235ed4d /);
    // a aprovação da 1C2-13 foi registrada no início da 1C2-14; o estado anterior continua no histórico
    const t13 = A.find((a) => a.tarefa === '1C2-13');
    assert.equal(t13.estado, 'concluída e aprovada (2026-12-15; ponto de controle 235ed4d)');
    assert.ok(t13.aprovacao.texto.includes('«Aprovo a 1C2-13»') && t13.aprovacao.registrada_em === '1C2-14');
    assert.match(t13.historico_do_estado[0].estado, /^concluída \(2026-12-15\): catálogo e medida final; aguarda a avaliação do responsável$/);
    // auditoria: 9 commits × 22 sermões, cada arquivo refeito a partir do anterior só com o registro da tarefa do commit
    const AU = ler('revisao-1883/auditoria-tomo4.json');
    assert.equal(AU.base, 'b1b5139');
    assert.equal(AU.final, '235ed4d');
    // correções autorizadas depois da auditoria (a dos 8 algarismos, na 1C2-15): no resumo, cada uma com as trocas e os sermões
    const CP = AU.correcoes_posteriores ?? [];
    const resumo = { commits: 9, sermoes_comparados_por_commit: 22, comparacoes: 198, sermoes_mudados: 121, todos_iguais_ao_registro: true, camada_1893_conferida: 61, camada_1893_igual: 61, erros: 0 };
    if (AU.correcoes_posteriores) resumo.correcoes_posteriores = CP.map((x) => ({ tarefa: x.tarefa, trocas: x.trocas, sermoes_mudados: x.sermoes_mudados.length, todos_iguais_ao_registro: true }));
    assert.deepEqual(AU.resumo, resumo);
    // (a ordem das chaves não vale em JS: «6954317» é chave numérica; a ordem dos commits está conferida pela ferramenta no git log)
    assert.deepEqual(Object.fromEntries(Object.entries(AU.commits).map(([c, x]) => [c, x.tarefa])), { e390afa: '1C2-04', b51436d: '1C2-05', '37e72be': '1C2-06', '44b5c6c': '1C2-07', b9cf3ff: '1C2-09', '503b7f9': '1C2-10', 6954317: '1C2-11', '65b6cbd': '1C2-12', '235ed4d': '1C2-13' });
    const T4 = Array.from({ length: 22 }, (_, i) => `v${64 + i}`);
    let mudados = 0;
    for (const [c, x] of Object.entries(AU.commits)) {
      assert.deepEqual(Object.keys(x.sermoes), T4, `${c}: os 22 sermões comparados`);
      for (const [s, y] of Object.entries(x.sermoes)) {
        assert.equal(y.igual_ao_registro, true, `${c} ${s}: mudança diferente da registrada`);
        assert.equal(x.sermoes_mudados.includes(s), y.mudou, `${c} ${s}`);
        if (y.mudou) assert.ok(y.operacoes_registradas > 0, `${c} ${s}: mudou sem operação registrada`);
      }
      mudados += x.sermoes_mudados.length;
    }
    assert.equal(mudados, AU.resumo.sermoes_mudados);
    // camada de 1893: cada forma que saiu do texto está guardada e era igual ao texto que estava no arquivo
    assert.equal(AU.camada_1893.length, 61);
    for (const x of AU.camada_1893) assert.ok(x.igual_ao_arquivo && x.registrada_em, `${x.tarefa} ${x.sermao}: ${x.o_que}`);
    const porTipo = {};
    for (const x of AU.camada_1893) porTipo[x.tarefa] = (porTipo[x.tarefa] || 0) + 1;
    assert.deepEqual(porTipo, { '1C2-06': 21, '1C2-09': 24, '1C2-10': 16 });
    // contagens: cada mudança atribuída a uma tarefa; a soma das mudanças dá o depois; o depois é o que está nos arquivos
    const partes = (t) => t.split('\n\n');
    const conta = (t) => {
      const corpo = partes(t).filter((p) => /^@(paragrafo|epigrafe|cabecalho)/.test(p)).join('\n\n');
      const notas = partes(t).filter((p) => p.startsWith('@nota')).join('\n\n');
      const n = (x, re) => (x.match(re) || []).length;
      return { parenteses_abertos: n(corpo, /\(/g), parenteses_fechados: n(corpo, /\)/g), parenteses_nas_notas: n(notas, /[()]/g), chamadas: n(corpo, /\[\^\d+\]/g), notas: n(t, /^@nota/gm), paragrafos: n(t, /^@paragrafo \d+$/gm) };
    };
    // o «depois» da auditoria é o do commit auditado; das correções e camadas posteriores, só a paragrafação da 1C3-03 muda uma
    // contagem (parágrafos), e exatamente como no registro dela
    const R1C3_03 = antesDa1C3_03('v64') !== texto('v64') ? ler('revisao-1883/paragrafos-1c3.json') : null;
    for (const s of T4) {
      const C = AU.contagens[s];
      const agora = conta(textoDepoisDaV13(s));
      const deAgora = conta(texto(s));
      for (const k of Object.keys(agora)) {
        if (k === 'paragrafos' && R1C3_03?.paragrafos[s]) assert.deepEqual([agora[k], deAgora[k]], [R1C3_03.paragrafos[s].antes, R1C3_03.paragrafos[s].depois], `${s}: parágrafos da 1C3-03`);
        else assert.equal(deAgora[k], agora[k], `${s}: ${k} mudou depois da V13`);
      }
      for (const [k, v] of Object.entries(agora)) {
        assert.equal(C[k][1], v, `${s}: ${k} nos arquivos`);
        let delta = 0;
        for (const [tarefa, m] of Object.entries(C.mudancas_por_tarefa || {})) {
          assert.ok(Object.values(AU.commits).some((x) => x.tarefa === tarefa && x.sermoes_mudados.includes(s)), `${s}: ${tarefa} não mudou o sermão`);
          if (m[k]) delta += m[k][1] - m[k][0];
        }
        assert.equal(C[k][0] + delta, C[k][1], `${s}: ${k} — mudança sem tarefa`);
      }
    }
    // os arquivos de hoje são os auditados: os do commit 235ed4d, ou, depois de uma correção posterior registrada, os desse commit com
    // só as trocas do registro da correção (sha256_atual); nenhum outro sermão muda
    for (const x of CP) {
      // as trocas do tomo 4 (a documentação da V13 tem também as linhas dos tomos 1 a 3, fora desta auditoria)
      const r = ler(x.registro).itens.filter((i) => T4.includes(i.codigo));
      assert.deepEqual(Object.keys(x.sermoes), T4, `${x.tarefa}: os 22 sermões comparados`);
      assert.equal(x.trocas, r.length, x.tarefa);
      assert.deepEqual(x.sermoes_mudados, [...new Set(r.map((i) => i.codigo))].sort(), x.tarefa);
      for (const [c, y] of Object.entries(x.sermoes)) {
        assert.equal(y.igual_ao_registro, true, `${x.tarefa} ${c}`);
        assert.equal(y.trocas_registradas, r.filter((i) => i.codigo === c).length, `${x.tarefa} ${c}`);
        assert.equal(y.mudou, y.trocas_registradas > 0, `${x.tarefa} ${c}`);
      }
    }
    const atual = AU.sha256_atual ?? AU.sha256_final, mudadosDepois = new Set(CP.flatMap((x) => x.sermoes_mudados));
    for (const s of T4) {
      assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(V, 'frances', s + '.txt'))).digest('hex'), atual[s], `${s}: arquivo diferente do auditado`);
      assert.equal(atual[s] !== AU.sha256_final[s], mudadosDepois.has(s), `${s}: só a correção registrada muda o arquivo depois de 235ed4d`);
    }
    // regras dos tomos 1–3 estendidas ao tomo 4 —
    // decisões: cada uma com registro, nenhuma repetida, nenhuma em dúvida; as remetidas resolvidas na tarefa indicada (ou pendência V17)
    const RD = path.join(V, 'revisao-1883');
    const registro = [];
    for (const f of fs.readdirSync(RD).filter((n) => /^registro-tomo4(-[a-z])?\.json$/.test(n))) registro.push(...ler(path.join('revisao-1883', f)).itens);
    // (um item remetido, «R», volta com o mesmo identificador na decisão da tarefa para a qual foi remetido)
    const decisoes = [];
    for (const f of fs.readdirSync(RD).filter((n) => /^decisoes-tomo4(-[a-z])?\.tsv$/.test(n))) {
      for (const l of fs.readFileSync(path.join(RD, f), 'utf8').split('\n')) {
        if (!l.trim() || l.startsWith('#')) continue;
        const [id, acao, para] = l.split('\t');
        assert.ok(['A', 'T', 'S', 'M', 'H', 'R'].includes(acao), `${f}: ação ${acao} em ${id}`);
        decisoes.push({ f, id, acao, para });
      }
    }
    const chave = (x) => `${x.id} ${x.acao}`;
    assert.deepEqual(registro.map(chave).sort(), decisoes.map(chave).sort(), 'cada decisão do tomo 4 tem um registro, e só ela');
    for (const r of registro) assert.ok(r.paginas_1883_pdf.length > 0 && 'antes' in r && 'depois' in r, `${r.id}: registro incompleto`);
    const remetidas = Object.fromEntries(decisoes.filter((d) => d.acao === 'R').map((d) => [d.id, d.para]));
    assert.deepEqual(remetidas, { 'v64-007': '1C2-06', 'v74-002': '1C2-06', 'v76-b016': '1C2-07' });
    for (const d of decisoes) {
      const mesmas = decisoes.filter((x) => x.id === d.id);
      if (mesmas.length > 1) assert.deepEqual(mesmas.map((x) => x.acao).sort(), ['R', 'S'], `${d.id}: decisão repetida`);
    }
    // a remetida à 1C2-07 resolvida nela (mesmo identificador); v74-002 resolvida pela estrutura da 1C2-06 (v74-c001, v74-c002)
    assert.equal(decisoes.find((d) => d.id === 'v76-b016' && d.acao === 'S').f, 'decisoes-tomo4-d.tsv');
    assert.ok(registro.some((r) => r.id === 'v74-c001') && registro.some((r) => r.id === 'v74-c002'), 'v74-002 resolvida na 1C2-06');
    assert.ok(texto('v64').includes('(Note du Saint.)'), 'v64-007: pendência V17, texto sem mudança');
    // V3 e V4 no tomo 4: notas de 1883 sem «le Saint»; cabeçalho de 1883, sem acréscimo de 1893, igual ao do catálogo
    for (const a of ler('revisao-1883/registro-notas-tomo4.json').alteracoes) assert.ok(a.depois && !/\b(le|du) Saint\b(?![-])/.test(a.depois), `${a.id}: «Saint» em nota de 1883`);
    // V10 no tomo 4: cada nota com a origem, e o catálogo com as mesmas contagens
    for (const s of CAT.filter((x) => x.tomo === 4)) {
      const t = texto(s.codigo);
      assert.ok(!/SERMON\)/.test(t.split('\n\n@epigrafe')[0]), `${s.codigo}: cabeçalho com acréscimo de 1893`);
      assert.deepEqual(s.cabecalho, t.match(/@cabecalho\n([\s\S]*?)\n\n/)[1].split('\n').map((l) => l.replace(/\[\^[^\]]+\]/g, '')), `${s.codigo}: catálogo e cabeçalho`);
      const origens = [...t.matchAll(/^@nota \d+ (1883|1893|projeto)$/gm)].map((m) => m[1]);
      assert.equal(origens.length, (t.match(/^@nota/gm) || []).length, `${s.codigo}: nota sem origem`);
      const cont = {};
      for (const o of origens) cont[o] = (cont[o] || 0) + 1;
      assert.deepEqual(s.notas_por_origem, cont, `${s.codigo}: notas_por_origem`);
      if (s.inedito) assert.ok(!cont['1883'] && !s.revisao_1883, `${s.codigo}: inédito com 1883`);
      else assert.equal(s.revisao_1883?.estado, 'aplicada', `${s.codigo}: revisão não aplicada`);
    }
  });

  test('1C2-15: os 8 algarismos no lugar de letras do tomo 4, conferidos na imagem de 1883, corrigidos só com autorização («Corrigir os 8 casos») e registrados', () => {
    const t15 = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-15');
    const E = path.join(V, 'revisao-1883', 'registro-tomo4-e.json');
    // algarismo 0 ou 1 dentro de uma palavra, ou «0»/«1» solto antes de uma palavra, no corpo de v64–v79 (o «1» de «moi 1 ”», v74, é da V13)
    const L = 'A-Za-zÀ-ÖØ-öø-ÿŒœÆæ';
    const ALG = new RegExp(`(?<![${L}0-9])(?:[${L}]+[01][${L}]*|[01][${L}]+)(?![${L}0-9])|(?<![${L}0-9.,])[01](?= [${L}])`, 'gu');
    const achados = [];
    for (let n = 64; n <= 79; n++) for (const m of texto(`v${n}`).matchAll(/^@paragrafo \d+\n(.*)$/gm)) for (const x of m[1].matchAll(ALG)) achados.push(`v${n}: ${m[1].slice(Math.max(0, x.index - 12), x.index + 12)}`);
    if (!t15?.correcao) {
      assert.ok(!fs.existsSync(E), 'correção sem autorização registrada');
      return;
    }
    const C = t15.correcao;
    assert.ok(C.autorizacao.texto.includes('«Corrigir os 8 casos»'));
    // as 8 trocas: cada uma é uma ocorrência do achado, decisão S com página de 1883, e só troca o algarismo pela letra
    const R = ler('revisao-1883/registro-tomo4-e.json').itens;
    assert.equal(R.length, 8);
    assert.deepEqual(R.map((r) => r.id), ['v64-f001', 'v64-f002', 'v64-f003', 'v65-f001', 'v69-f001', 'v73-f001', 'v73-f002', 'v75-f001']);
    const oc = t15.achado.ocorrencias;
    assert.equal(oc.length, 8);
    for (const r of R) {
      assert.equal(r.acao, 'S', r.id);
      assert.ok(r.paginas_1883_pdf.length && /imprime/.test(r.motivo), r.id);
      assert.equal(r.antes.length, r.depois.length, r.id);
      const pos = [...r.antes].map((ch, i) => i).filter((i) => r.antes[i] !== r.depois[i]);
      assert.equal(pos.length, 1, `${r.id}: uma só letra muda`);
      assert.ok(/[01]/.test(r.antes[pos[0]]) && /[Oli]/.test(r.depois[pos[0]]), `${r.id}: algarismo trocado pela letra`);
      const nucleo = r.antes.slice(pos[0] - (/\p{L}/u.test(r.antes[pos[0] - 1] ?? '') ? 1 : 0), pos[0] + 8); // o algarismo e o que vem depois
      assert.ok(oc.some((o) => o.sermao === r.codigo && o.texto.includes(nucleo)), `${r.id}: ocorrência do achado`);
      assert.ok(texto(r.codigo).includes(r.depois) && !texto(r.codigo).includes(r.antes), `${r.id}: aplicada`);
    }
    // as decisões (decisoes-tomo4-e.tsv) são as do registro
    const dec = fs.readFileSync(path.join(V, 'revisao-1883', 'decisoes-tomo4-e.tsv'), 'utf8').split('\n').filter((l) => l.trim() && !l.startsWith('#')).map((l) => l.split('\t'));
    assert.deepEqual(dec.map((d) => [d[0], d[1], d[2], d[3]]), R.map((r) => [r.id, 'S', r.antes, r.depois]));
    // nenhum algarismo no lugar de letra continua no corpo de v64–v79
    assert.deepEqual(achados, []);
    // medida refeita (982 -> 980), catálogo e auditoria com a correção; a linha @conferencia não mudou
    assert.equal(ler('revisao-1883/medida-tomo4.json').refeita.diferencas_antes_da_correcao, 982);
    // as camadas posteriores à V13 entram na auditoria em ordem, cada uma com as suas trocas no tomo 4 (V13-doc: 16 linhas
    // @conferencia; 1C3-02: nenhuma, só v19 e v36); a auditoria do tomo 4 tem de estar refeita depois de cada camada
    const T4 = Array.from({ length: 22 }, (_, i) => `v${64 + i}`);
    const doTomo4 = (c) => c.itens.filter((x) => T4.includes(x.codigo)).length;
    assert.equal(doTomo4(CAMADAS.find((c) => c.id === 'V13-doc')), 16);
    if (CAMADAS.some((c) => c.id === '1C3-02')) assert.equal(doTomo4(CAMADAS.find((c) => c.id === '1C3-02')), 0);
    assert.deepEqual(ler('revisao-1883/auditoria-tomo4.json').correcoes_posteriores.map((x) => [x.tarefa, x.registro, x.trocas]),
      [['1C2-15', 'revisao-1883/registro-tomo4-e.json', 8], ['1C2-16', 'revisao-1883/linha-conferencia-tomo4.json', 16], ['V13', 'revisao-1883/pontuacao-aplicacao-tomo4.json', 395],
        ...CAMADAS.map((c) => [c.id, c.registro, doTomo4(c)])]);
    for (let n = 64; n <= 79; n++) assert.ok(CAT.find((x) => x.codigo === `v${n}`).revisao_1883.registros.includes('revisao-1883/registro-tomo4-e.json'), `v${n}`);
    for (let n = 64; n <= 79; n++) assert.match(texto(`v${n}`), /^@conferencia revisto pela edição de 1883 \(tarefas 1C2-03 a 1C2-12; algarismos no lugar de letras corrigidos na 1C2-15\)/m, `v${n}`);
  });

  test('1C2-15: relatório do tomo 4 com os números dos registros, a situação de cada tarefa e as pendências; parada para a 1C2-16', () => {
    const t15 = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((a) => a.tarefa === '1C2-15');
    const F = path.join(V, 'revisao-1883', 'RELATORIO-TOMO4.md');
    if (!t15?.relatorio) {
      assert.ok(!fs.existsSync(F), 'relatório antes da 1C2-15');
      return;
    }
    assert.match(t15.estado, /aguarda a avaliação do responsável \(1C2-16\)$|^concluída e aprovada \(2026-12-15, na 1C2-16, com as ressalvas dela; ponto de controle bff5e5d\)$/);
    const md = fs.readFileSync(F, 'utf8');
    // os números do relatório são os dos registros
    const regs = ['registro-tomo4.json', 'registro-tomo4-b.json', 'registro-tomo4-c.json', 'registro-tomo4-d.json', 'registro-tomo4-e.json'].flatMap((f) => ler(`revisao-1883/${f}`).itens);
    const M = ler('revisao-1883/medida-tomo4.json');
    assert.equal(regs.length, 227);
    assert.equal(regs.filter((r) => ['A', 'T', 'S'].includes(r.acao)).length, 122);
    assert.equal(regs.filter((r) => r.acao === 'H').length, 51);
    assert.equal(regs.filter((r) => r.acao === 'M').length, 51);
    assert.equal(regs.filter((r) => r.acao === 'R').length, 3);
    assert.equal(regs.filter((r) => r.antes !== r.depois && r.acao !== 'R').length, 173);
    assert.equal(M.antes.diferencas, 1114);
    assert.equal(M.depois.diferencas, 980);
    for (const n of ['| 227 |', '| 122 |', '| 51 |', '| 173 |', '| 1114 |', '980, todas explicadas', '| 103 |', '| 421 |', '| 221 |', '| 150 |', '| 85 |']) assert.ok(md.includes(n), n);
    // a tabela por sermão é a do catálogo e da medida
    for (let n = 64; n <= 79; n++) {
      const c = `v${n}`, s = CAT.find((x) => x.codigo === c), r = s.revisao_1883, ps = M.por_sermao[c];
      const linha = `| ${c} | ${s.titulo} | ${r.diferencas_conferidas} | ${r.trocadas} | ${r.hifens_tirados} | ${r.mantidas_ruido_do_ocr} | ${r.remetidas} | ${ps.antes} | ${ps.depois} | ${ps.vistas_na_imagem} |`;
      assert.ok(md.includes(linha), linha);
    }
    // as 8 correções, a situação das aprovações (sem afirmar o que não houve) e as pendências
    for (const r of ler('revisao-1883/registro-tomo4-e.json').itens) assert.ok(md.includes(`| ${r.id} |`), r.id);
    assert.ok(md.includes('Para as tarefas 1C2-01, 02, 03, 05 e 08 não há aprovação expressa registrada'));
    for (const t of ['04', '06', '07', '09', '10', '11', '12', '13']) {
      const a = REG.etapas.etapa_1.subetapas['1C2'].tarefas.andamento.find((x) => x.tarefa === `1C2-${t}`);
      assert.ok(a.aprovacao, `1C2-${t}: aprovação registrada`);
    }
    for (const k of ['V17', 'V13', 'V18', '1C3', 'V1', 'linha_conferencia']) assert.ok(t15.relatorio.pendencias[k], k);
    assert.ok(md.includes('«(Note du Saint.)»') && md.includes('continua **pendência**'));
  });

  test('1C2-16: a linha @conferencia de v64–v79 cita a correção dos 8 algarismos (ressalva da aprovação), só a linha de metadados muda', () => {
    const L = ler('revisao-1883/linha-conferencia-tomo4.json');
    assert.equal(L.itens.length, 16);
    const depois = new Set(L.itens.map((i) => i.depois));
    assert.equal(depois.size, 1);
    const [nova] = depois;
    assert.match(nova, /^@conferencia revisto pela edição de 1883 \(tarefas 1C2-03 a 1C2-12; algarismos no lugar de letras corrigidos na 1C2-15\): .*registro-tomo4-e\.json/);
    for (let n = 64; n <= 79; n++) {
      const c = `v${n}`;
      const it = L.itens.find((i) => i.codigo === c);
      assert.ok(it, c);
      assert.equal(it.bloco, '@conferencia');
      assert.match(it.antes, /^@conferencia revisto pela edição de 1883 \(tarefas 1C2-03 a 1C2-12\): /, c);
      // a linha da 1C2-16 é a do texto aplicado da V13; a documentação da V13 trocou-a depois (camada V13-doc)
      assert.equal(textoDepoisDaV13(c).split('\n').filter((l) => l.startsWith('@conferencia ')).join('\n'), nova, c);
      assert.ok(!texto(c).includes(it.antes), c);
    }
    const cp = ler('revisao-1883/auditoria-tomo4.json').correcoes_posteriores.find((x) => x.tarefa === '1C2-16');
    assert.ok(cp && cp.todos_iguais_ao_registro && cp.sermoes_mudados.length === 16);
  });

  test('registro: Etapa 0 concluída, Etapa 1 em andamento (ou concluída, depois da 1C3-08) e nada publicado', () => {
    assert.equal(REG.etapas.etapa_0.estado, 'concluída');
    // até a 1C3-07, «em andamento»; depois da aprovação do responsável e da 1C3-08, «concluída», sempre com «nada publicado»
    if (CAMADAS.some((c) => c.id === '1C3-08')) {
      assert.match(REG.etapas.etapa_1.estado, /^concluída: .*nada publicado$/);
      assert.match(REG.etapas.etapa_1.historico_do_estado.at(-1), /^em andamento/);
    } else assert.match(REG.etapas.etapa_1.estado, /em andamento/);
    // etapas seguintes decididas em 21/12/2026: tradução (2) antes da distribuição (3), esta pela ocasião e nunca só pelo assunto;
    // nenhuma iniciada
    const E2 = REG.etapas.etapa_2, E3 = REG.etapas.etapa_3;
    if (E2 || E3) {
      assert.equal(E2.nome, 'Tradução portuguesa');
      assert.equal(E3.nome, 'Distribuição no calendário');
      assert.match(E2.decisao, /traduzir e depois estudarmos a distribuição/);
      assert.match(E3.criterio, /pregado em dia de Santo Estevão, então vai para Santo Estevão/);
      assert.match(E3.criterio, /fala de Pecado, então vamos colocar aqui \.\. não faremos/);
      if (!E2.iniciada_em) assert.match(E2.estado, /^planejada: não iniciada/);
    }
    assert.match(REG.etapas.etapa_1.subetapas['1A'].estado, /aprovada/);
    assert.match(REG.etapas.etapa_1.subetapas['1B'].estado, /aprovada/);
    for (const k of ['1C1', '1C2', '1C3']) assert.ok(REG.etapas.etapa_1.subetapas[k], k);
    assert.match(REG.etapas.etapa_1.subetapas['1C1'].estado, /^aprovada/);
    assert.match(REG.etapas.etapa_1.subetapas['1C1'].aprovacao.limite, /não substituem a verificação filológica/);
    // 1C2 iniciada em 12/12/2026 (1C2-01), segundo a sequência numerada registrada no mesmo dia
    const C2 = REG.etapas.etapa_1.subetapas['1C2'];
    // depois da 1C2-16 (avaliação do responsável), «aprovada com ressalvas»; antes, «em andamento»
    assert.match(C2.estado, /^(em andamento|aprovada com ressalvas \(2026-12-15, 1C2-16\)): iniciada em 2026-12-12/);
    if (T2_16()) assert.ok(C2.aprovacao?.texto.includes('«Aprovo a revisão do tomo 4 (Etapa 1C2), com ressalvas.»') && C2.aprovacao.ressalvas.length === 5);
    assert.equal(C2.inicio.data, '2026-12-12');
    assert.match(C2.inicio.plano, /16 tarefas em quatro blocos/);
    assert.match(C2.inicio.decisoes_ja_tomadas, /V12/);
    const T2 = C2.tarefas;
    assert.deepEqual(T2.blocos.map((b) => b.bloco), ['Abertura', 'Conferência do texto (cada diferença vista na imagem)', 'Notas e cabeçalhos', 'Fechamento']);
    assert.deepEqual(T2.blocos.flatMap((b) => b.tarefas.map((t) => t.id)), Array.from({ length: 16 }, (_, i) => `1C2-${String(i + 1).padStart(2, '0')}`));
    assert.match(T2.situacao, /^Iniciada em 2026-12-12/);
    assert.equal(T2.andamento[0].tarefa, '1C2-01');
    assert.equal(T2.andamento[0].estado, 'concluída');
    // nenhuma tarefa além das autorizadas (1C2-01 a 1C2-15; a 1C2-14 e a 1C2-15 numa só autorização) foi iniciada
    assert.deepEqual(T2.andamento.map((a) => a.tarefa), ['1C2-01', '1C2-02', '1C2-03', '1C2-04', '1C2-05', '1C2-06', '1C2-07', '1C2-08', '1C2-09', '1C2-10', '1C2-11', '1C2-12', '1C2-13', ...(FEITA_1C2_14() ? ['1C2-14'] : []), ...(T2.andamento.some((a) => a.tarefa === '1C2-15') ? ['1C2-15'] : []), ...(T2_16() ? ['1C2-16'] : [])]);
    assert.equal(T2.andamento[1].estado, 'concluída');
    // V12: decidida para a 1C2-07 e aplicada nela (antes, v71 continuava como no texto de trabalho)
    const v12 = REG.decisoes.find((d) => d.id === 'V12');
    assert.match(v12.decisao, /«\(Lévit\., xix, 2\.\)»/);
    if (APLICADA_1C2_07()) assert.match(v12.estado, /^aplicada na 1C2-07/);
    else assert.equal(v12.estado, 'decidida, não aplicada');
    assert.deepEqual(T2.decisoes_registradas.map((d) => [d.tarefa, d.decisao]), [['1C2-07', 'V12'], ['1C2-03', 'V13'], ['1C2-03', 'V14'], ['1C2-06', 'V15'], ['1C2-06', 'V17'], ['1C2-13', 'V18'], ['1C2-06', 'V19'], ['1C2-09', 'V20']]);
    for (const id of ['V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V8', 'V9', 'V10', 'V11', 'V12', 'V13', 'V14', 'V15', 'V16', 'V17', 'V18', 'V19', 'V20']) assert.ok(REG.decisoes.some((d) => d.id === id), id);
    const indice = JSON.parse(fs.readFileSync(path.join(RAIZ, 'dados', 'homilias', 'indice.json'), 'utf8'));
    // a Etapa 1 (texto francês) não publica nada; a tradução entra no índice na 3-03 (prévia e,
    // depois da autorização expressa do responsável, publicação, em 23/12/2026), nunca o francês
    const via = indice.homilias.filter((h) => /vianney/i.test(h.obra || '') || /vianney/i.test(h.id));
    assert.ok(via.every((h) => /^homilias\/vianney\/portugues\/v\d\d$/.test(h.arquivo)), 'só a tradução portuguesa no índice do site');
    if (via.some((h) => h.estado === 'publicada')) assert.equal(REG.etapas.etapa_3.tarefas.find((t) => t.id === '3-03').publicacao.data, '2026-12-23');
  });

  test('V13 (levantamento e conferência): os quatro tomos vistos na imagem, decisões válidas', () => {
    const DEC = ['1883', 'texto', 'outra', 'erro1883', 'ilegivel', 'fora'];
    const PP = REG.etapas.etapa_1.passada_de_pontuacao;
    let reais = 0;
    for (const t of [1, 2, 3, 4]) {
      const R = ler(`revisao-1883/pontuacao-tomo${t}.json`);
      const conta = Object.fromEntries(DEC.map((d) => [d, 0]));
      for (const i of R.itens) {
        assert.ok(DEC.includes(i.decisao), `${i.id}: sem decisão válida`);
        assert.ok(i.folha && i.vista_em, `${i.id}: decisão sem a folha em que foi vista`);
        if (i.decisao === '1883') assert.equal(i.leitura_1883, i.sinal.ocr1, i.id);
        if (i.decisao === 'texto') assert.equal(i.leitura_1883, i.sinal.texto, i.id);
        if (['outra', 'erro1883'].includes(i.decisao)) assert.ok(i.leitura_1883, i.id);
        if (['fora', 'erro1883', 'ilegivel'].includes(i.decisao)) assert.ok(i.nota, i.id);
        conta[i.decisao]++;
      }
      // sem aplicação neste tomo, os sermões são os do levantamento (com aplicação: o teste seguinte)
      if (!fs.existsSync(path.join(V, 'revisao-1883', `pontuacao-aplicacao-tomo${t}.json`))) {
        for (const [cod, h] of Object.entries(R.sha256_texto)) assert.equal(crypto.createHash('sha256').update(texto(cod)).digest('hex'), h, `${cod}: mudou depois do levantamento`);
      }
      const esperado = PP.levantamento_e_conferencia.por_tomo[String(t)];
      assert.equal(R.itens.length, esperado.itens, `tomo ${t}`);
      for (const d of DEC) assert.equal(conta[d], esperado[d], `tomo ${t} ${d}`);
      reais += conta['1883'] + conta.outra;
    }
    assert.equal(reais, PP.levantamento_e_conferencia.diferencas_reais_a_aplicar_se_autorizado);
    // o v77-s018 reservado da 1C2 não entra na V13 (o id da V13 com o mesmo nome é outro trecho)
    assert.ok(!ler('revisao-1883/pontuacao-tomo4.json').itens.some((i) => i.texto_de_trabalho.includes('voisin')));
    const CX = ler('revisao-1883/pontuacao-caixa.json');
    assert.equal(CX.itens.length, 229);
    for (const i of CX.itens) assert.ok(['1883', 'outra'].includes(i.decisao) && i.caixa_no_texto !== i.caixa_no_ocr1, i.id);
  });

  test('V13 (aplicação): só as trocas registradas, só pontuação; «texto», ilegíveis, «fora», V5, chamadas, palavras e estrutura intactos', () => {
    const PP = REG.etapas.etapa_1.passada_de_pontuacao;
    const tsv = (f) => new Map(fs.readFileSync(path.join(V, 'revisao-1883', f), 'utf8').split('\n')
      .filter((l) => l.trim() && !l.startsWith('#')).map((l) => { const c = l.split('\t'); return [c[0], c.slice(1)]; }));
    const CXC = tsv('pontuacao-caixa-conferencia.tsv'), RC = tsv('pontuacao-reconferencia.tsv');
    // decisões do responsável (16/12/2026) sobre os itens que a reconferência não confirmou: «errado» → «texto» ou
    // «outra» (com a leitura vista), «duvida» → «ilegivel»; valem na aplicação no lugar da decisão da folha
    const RESP = tsv('pontuacao-decisoes-responsavel.tsv');
    for (const [id, [dec, leit, nota]] of RESP) {
      const r = RC.get(id)?.[0];
      assert.ok((r === 'errado' && ['texto', 'outra'].includes(dec)) || (r === 'duvida' && dec === 'ilegivel'), `${id}: decisão do responsável fora da reconferência`);
      assert.ok(nota && (dec === 'outra') === Boolean(leit && dec !== 'texto'), id);
    }
    assert.deepEqual([...RC].filter(([, [r]]) => r !== 'confirma').map(([id]) => id).sort(), [...RESP.keys()].sort());
    const fin = (i) => (RESP.has(i.id) ? RESP.get(i.id)[0] : i.decisao);
    let intactosResp = 0;
    // a conferência da caixa cobre os 229 itens; a reconferência só tem decisões «1883» do padrão da folha
    assert.deepEqual([...CXC.keys()].sort(), ler('revisao-1883/pontuacao-caixa.json').itens.map((i) => i.id).sort());
    for (const [id, [res, , letra, nota]] of CXC) assert.ok(['confirmada', 'nao_aplicada'].includes(res) && [...letra].length === 1 && nota, id);
    for (const [id, [res, visto, nota]] of RC) assert.ok(['confirma', 'errado', 'duvida'].includes(res) && visto && nota, id);
    const LETRAS = /[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+|\d+/g;
    const tira = (x) => x.replace(/[,;:.!?…–—\-\s]/g, '');
    const sha = (x) => crypto.createHash('sha256').update(x).digest('hex');
    const semAcento = (x) => x.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
    let aplicados = 0, nao = 0, aplicadosTomos = 0;
    for (const t of [1, 2, 3, 4]) {
      const f = path.join(V, 'revisao-1883', `pontuacao-aplicacao-tomo${t}.json`);
      if (!fs.existsSync(f)) continue;
      aplicadosTomos++;
      const R = ler(`revisao-1883/pontuacao-tomo${t}.json`), A = ler(`revisao-1883/pontuacao-aplicacao-tomo${t}.json`);
      const por = new Map(R.itens.map((i) => [i.id, i]));
      assert.deepEqual(A.sha256_antes, R.sha256_texto, `tomo ${t}: o texto de antes é o do levantamento`);
      // cada item «1883»/«outra» está aplicado ou na lista de não aplicados; V5 e os intactos, cada um na sua lista
      const ids = (d) => R.itens.filter((i) => d.includes(fin(i))).map((i) => i.id).sort();
      assert.deepEqual([...A.itens.map((x) => x.id), ...A.nao_aplicados.map((x) => x.id)].sort(), ids(['1883', 'outra']), `tomo ${t}`);
      assert.deepEqual(A.mantidos_v5.map((x) => x.id).sort(), ids(['erro1883']), `tomo ${t}: V5`);
      for (const d of ['texto', 'ilegivel', 'fora']) assert.deepEqual([...A.intactos[d]].sort(), ids([d]), `tomo ${t}: ${d}`);
      for (const x of A.mantidos_v5) {
        const i = por.get(x.id);
        assert.ok(x.impresso_em_1883 === i.leitura_1883 && x.sinal_mantido_no_texto === i.sinal.texto && /^V5: erro evidente de 1883/.test(x.motivo) && x.pagina_1883_pdf.length, x.id);
      }
      // não aplicados: caixa não aplicável na conferência, ou decisão que a reconferência não confirmou
      for (const x of A.nao_aplicados) {
        assert.ok(CXC.get(x.id)?.[0] === 'nao_aplicada' || (['errado', 'duvida'].includes(RC.get(x.id)?.[0]) && !RESP.has(x.id)), `${x.id}: não aplicado sem motivo registrado`);
        assert.ok(x.motivo && x.leitura_atual === por.get(x.id).texto_de_trabalho, x.id);
      }
      for (const x of A.itens) {
        const i = por.get(x.id);
        assert.ok((!['errado', 'duvida'].includes(RC.get(x.id)?.[0]) || RESP.get(x.id)?.[0] === 'outra') && CXC.get(x.id)?.[0] !== 'nao_aplicada', `${x.id}: aplicado contra a conferência`);
        if (RESP.has(x.id)) assert.ok(x.decisao === 'outra' && x.leitura_1883 === RESP.get(x.id)[1] && /decisão do responsável/.test(x.reconferencia), `${x.id}: decisão do responsável`);
        // o «antes» é o trecho do levantamento (com a letra nova, quando a palavra é dividida com o item anterior)
        assert.equal(x.primeira_letra ? x.primeira_letra.letra_no_texto + x.antes.slice(1) : x.antes, i.texto_de_trabalho, x.id);
        // só pontuação: sem sinais, travessões e espaços, «antes» e «depois» são iguais, salvo a letra conferida da caixa
        let a = tira(x.antes), d = tira(x.depois);
        if (x.caixa) {
          assert.ok(CXC.get(x.id)?.[0] === 'confirmada' && CXC.get(x.id)[2] === x.caixa.letra_em_1883, `${x.id}: letra conferida`);
          assert.equal(semAcento(x.caixa.letra_em_1883)[0], semAcento(x.caixa.letra_no_texto)[0], x.id);
          const ws = [...x.antes.replace(/\[\^[^\]]+\]/g, (m) => ' '.repeat(m.length)).matchAll(LETRAS)];
          const k = tira(x.antes.slice(0, ws[ws.length - 1].index)).length;
          a = a.slice(0, k) + x.caixa.letra_em_1883 + a.slice(k + 1);
        } else assert.ok(!CXC.has(x.id), `${x.id}: item de caixa sem a conferência`);
        assert.equal(d, a, `${x.id}: a troca mexe em algo além da pontuação`);
        // reticências na forma do texto: três pontos (ou «…»), nunca dois ou quatro e mais
        assert.ok(!/(^|[^.])\.\.(?!\.)|\.{4,}/.test(x.depois.replace(/F\.\.|etc\.\./g, '')), `${x.id}: reticências fora do critério`);
      }
      for (const cod of Object.keys(R.sha256_texto)) {
        // o texto aplicado da V13: o de agora sem as camadas posteriores (documentação da V13, 1C3)
        const agora = textoDepoisDaV13(cod) ?? '', its = A.itens.filter((x) => x.codigo === cod);
        assert.equal(sha(agora), A.sha256_depois[cod], `${cod}: o arquivo mudou depois da aplicação`);
        const antes = desfazerV13(agora, its);
        assert.ok(antes !== null && sha(antes) === R.sha256_texto[cod], `${cod}: desfeitas as trocas, não volta o texto do levantamento`);
        // limites: chamadas de nota, linhas de estrutura (@) e a sequência de palavras (sem caixa e acento) iguais
        assert.deepEqual(agora.match(/\[\^[^\]]+\]/g), antes.match(/\[\^[^\]]+\]/g), `${cod}: chamadas`);
        assert.deepEqual(agora.split('\n').filter((l) => l.startsWith('@')), antes.split('\n').filter((l) => l.startsWith('@')), `${cod}: estrutura`);
        assert.equal(agora.split('\n\n').length, antes.split('\n\n').length, `${cod}: blocos`);
        const pal = (x) => (x.match(LETRAS) || []);
        const pa = pal(antes), pd = pal(agora);
        assert.deepEqual(pd.map(semAcento), pa.map(semAcento), `${cod}: palavras`);
        const mudadas = pd.filter((w, k) => w !== pa[k]).length;
        assert.equal(mudadas, its.filter((x) => x.caixa && x.caixa.muda).length, `${cod}: só as letras da caixa mudam`);
        // os itens não aplicados, V5, «texto», ilegíveis e «fora» continuam no texto como estavam (no lugar do levantamento)
        const ant = antes.replace(/\n/g, ' '), ago = agora.replace(/\n/g, ' ');
        for (const i of R.itens.filter((i) => i.sermao === cod && !A.itens.some((x) => x.id === i.id))) {
          const alvo = i.contexto[0] + i.texto_de_trabalho.replace(/\n/g, ' ') + i.contexto[1];
          const p = ant.indexOf(alvo) + i.contexto[0].length;
          assert.ok(ant.indexOf(alvo) >= 0, `${i.id}: fora do levantamento`);
          const desloc = its.filter((x) => x.posicao_antes < p).reduce((s, x) => s + x.depois.length - x.antes.length, 0);
          assert.equal(ago.slice(p + desloc, p + desloc + i.texto_de_trabalho.length), i.texto_de_trabalho.replace(/\n/g, ' '), `${i.id}: ${i.decisao} mudou`);
        }
      }
      // cada decisão do responsável do tomo está registrada, com o efeito: «outra» aplicada; «texto» e «ilegivel» intactos
      assert.deepEqual(A.decisoes_do_responsavel.map((d) => d.id).sort(), R.itens.filter((i) => RESP.has(i.id)).map((i) => i.id).sort());
      for (const d of A.decisoes_do_responsavel) {
        const [dec] = RESP.get(d.id), i = por.get(d.id);
        assert.ok(d.decisao_final === dec && d.decisao_da_conferencia === i.decisao && d.reconferencia?.resultado === RC.get(d.id)[0], d.id);
        if (dec === 'outra') assert.ok(d.efeito === 'aplicado' && A.itens.some((x) => x.id === d.id), d.id);
        else assert.ok(d.efeito === 'intacto' && A.intactos[dec].includes(d.id), d.id);
        if (d.efeito === 'intacto') intactosResp++;
      }
      aplicados += A.itens.length;
      nao += A.nao_aplicados.length;
    }
    if (aplicadosTomos === 4) {
      // as 4435 diferenças da conferência: aplicadas, não aplicadas (registradas) ou intactas por decisão do responsável
      assert.equal(aplicados + nao + intactosResp, PP.levantamento_e_conferencia.diferencas_reais_a_aplicar_se_autorizado);
      assert.equal(aplicados, PP.aplicacao.aplicados);
      assert.equal(nao, PP.aplicacao.nao_aplicados);
      assert.equal(RESP.size, PP.aplicacao.decisoes_do_responsavel.total);
      assert.equal(intactosResp, PP.aplicacao.decisoes_do_responsavel.intactas);
      assert.match(PP.estado, /aplicação concluída/);
      assert.match(REG.decisoes.find((d) => d.id === 'V13').estado, /^decidida; aplicada/);
    } else {
      assert.match(PP.estado, /aplicação não autorizada$|aplicação em curso/);
    }
  });

  test('V13 aprovada: documentação (linha @conferencia dos 77 sermões de 1883 e catálogo), primeira camada posterior; só a linha de metadados muda', () => {
    const DOC = ler('revisao-1883/linha-conferencia-v13.json');
    assert.equal(CAMADAS[0]?.id, 'V13-doc');
    assert.equal(CAMADAS[0].registro, 'revisao-1883/linha-conferencia-v13.json');
    const sufixo = (t) => `pontuação de 1883 conferida na imagem e aplicada (V13, aprovada; revisao-1883/pontuacao-aplicacao-tomo${t}.json)`;
    const cods = [];
    for (const t of [1, 2, 3, 4]) {
      for (const c of Object.keys(ler(`revisao-1883/pontuacao-tomo${t}.json`).sha256_texto)) {
        cods.push(c);
        const its = DOC.itens.filter((x) => x.codigo === c);
        assert.equal(its.length, 1, c);
        const x = its[0], v13 = textoDepoisDaV13(c), depoisDoc = textoDepoisDe(c, 'V13-doc');
        assert.ok(v13 !== null && depoisDoc !== null, `${c}: camadas`);
        // a linha de antes é a do texto aplicado da V13; a nova cita a V13 aprovada e não fala de pendência
        assert.equal(v13.split('\n').find((l) => l.startsWith('@conferencia ')), x.antes, c);
        assert.equal(depoisDoc.split('\n').find((l) => l.startsWith('@conferencia ')), x.depois, c);
        if (t === 4) assert.equal(x.depois, x.antes.replace('pontuação pendente (V13)', sufixo(4)), c);
        else assert.equal(x.depois, `${x.antes}; ${sufixo(t)}`, c);
        assert.ok(!texto(c).includes('pendente (V13)') && !texto(c).includes('pontuação pendente'), c);
        // só a linha muda: sem ela, o texto da camada é o aplicado da V13
        assert.equal(depoisDoc.replace(x.depois, x.antes), v13, c);
        assert.equal(depoisDoc.split('\n').length, v13.split('\n').length, c);
        assert.ok(CAT.find((s) => s.codigo === c).revisao_1883.registros.includes(`revisao-1883/pontuacao-aplicacao-tomo${t}.json`), `${c}: catálogo`);
      }
    }
    assert.equal(cods.length, 77);
    assert.deepEqual(DOC.itens.map((x) => x.codigo).sort(), cods.sort());
    // os inéditos continuam só com a transcrição, sem a V13
    for (const s of CAT.filter((x) => x.inedito)) {
      assert.match(texto(s.codigo), /^@conferencia só com transcrição \(decisão V1\)$/m, s.codigo);
      assert.ok(!DOC.itens.some((x) => x.codigo === s.codigo) && !s.revisao_1883, s.codigo);
    }
    const V13 = REG.decisoes.find((d) => d.id === 'V13');
    assert.match(V13.estado, /^decidida; aplicada .*aprovada pelo responsável em 2026-12-16 e encerrada/);
    assert.match(REG.etapas.etapa_1.passada_de_pontuacao.estado, /aprovada e encerrada em 2026-12-16/);
    assert.equal(REG.etapas.etapa_1.passada_de_pontuacao.documentacao.registro, 'revisao-1883/linha-conferencia-v13.json');
  });

  test('1C3-01: inventário das notas exclusivas de 1893 (tipo de cada nota, ressalva «le Saint», v21 pela V10), sem mudança nos sermões', () => {
    const INV = ler('revisao-1883/inventario-notas-1893.json');
    const TIPOS = ['fonte', 'glosa', 'informacao', 'comentario', 'texto_atribuido'];
    assert.deepEqual(Object.keys(INV.tipos), TIPOS);
    // as notas do inventário são exatamente as notas «1893» dos 85 sermões (sermão e texto), nem mais nem menos
    const chave = (c, t) => `${c}\u0000${t}`;
    const nosSermoes = [];
    for (const s of CAT) {
      for (const m of texto(s.codigo).matchAll(/^@nota(?: \d+|-sem-chamada) 1893\n([^\n]*(?:\n(?!\n)[^\n]*)*)/gm)) nosSermoes.push(chave(s.codigo, m[1].replace(/\n+$/, "")));
    }
    // (a 1C3-05 muda, pela V22, uma nota de 1893 de v82: o inventário com essa troca, e só ela)
    const comTroca = (c, t) => (NOTAS_1893_TROCADAS.find(([c2, a]) => c2 === c && a === t) || [c, t, t])[2];
    for (const [c, a] of NOTAS_1893_TROCADAS) assert.equal(INV.notas.filter((n) => n.sermao === c && n.texto === a).length, 1, `${c}: nota trocada no inventário`);
    assert.deepEqual(INV.notas.map((n) => chave(n.sermao, comTroca(n.sermao, n.texto))).sort(), nosSermoes.sort());
    assert.equal(INV.notas.length, 1103);
    assert.equal(INV.resumo.notas, 1103);
    assert.equal(CAT.reduce((a, s) => a + ((s.notas_por_origem || {})['1893'] || 0), 0), 1103);
    // cada nota tem um tipo conhecido; as contagens batem; nenhuma nota de 1883 ou do projeto entra
    const por = Object.fromEntries(TIPOS.map((t) => [t, INV.notas.filter((n) => n.tipo === t).length]));
    assert.deepEqual(INV.resumo.por_tipo, por);
    assert.ok(INV.notas.every((n) => TIPOS.includes(n.tipo) && n.decisoes[0].startsWith('V10')), 'tipo e V10');
    for (const t of ['1', '2', '3', '4']) assert.equal(INV.resumo.por_tomo[t].total, INV.notas.filter((n) => String(n.tomo) === t).length, t);
    // as notas «(Note du Saint)» são de texto atribuído ao autor; nenhuma é dada como de 1883
    const nds = INV.notas.filter((n) => /Note du Saint/.test(n.texto));
    assert.equal(nds.length, 11);
    assert.ok(nds.every((n) => n.tipo === 'texto_atribuido' && n.marcas.includes('note_du_saint')));
    assert.equal(INV.notas.filter((n) => n.tipo === 'texto_atribuido').length, 12);
    // ressalva «le Saint»: 16 nos tomos 1 a 3; as 20 de v64–v85 são as da 1C2-12
    const LS = INV.ressalva_le_saint;
    assert.equal(LS.tomos_1_a_3.length, 16);
    for (const id of LS.tomos_1_a_3) {
      const n = INV.notas.find((x) => x.id === id);
      assert.ok(n && n.tomo <= 3 && /\b(?:le|du|Le) Saint\b/.test(n.texto), id);
    }
    const O4 = ler('revisao-1883/origem-notas-tomo4.json').redacao_da_transcricao.notas_1893_com_esse_termo;
    assert.deepEqual(LS.tomo_4_e_v80_v85.sort(), O4.map((x) => `${x.sermao}-${x.nota}`).sort());
    // comentários alheios à obra: toda nota achada pela busca foi lida
    assert.ok(INV.comentarios_alheios_a_obra.notas_achadas.length > 0);
    assert.ok(INV.comentarios_alheios_a_obra.notas_achadas.every((a) => a.leitura && a.leitura !== 'SEM LEITURA'));
    // v21 (V10): a nota fica só com a frase que identifica o milagre; o trecho retirado está guardado com o motivo
    const v21 = INV.notas.find((n) => n.id === 'v21-9');
    assert.equal(v21.texto, 'Ce célèbre prodige est connu sous le nom de Miracle des Billettes.');
    assert.ok(!texto('v21').includes('repentances') && !texto('v21').includes('arrogants'));
    const ret = ler('revisao-1883/notas-tomo1.json').alteracoes.find((a) => a.sermao === 'v21' && a.decisao === 'V10');
    assert.ok(ret && ret.trecho_retirado.includes('repentances') && ret.antes.startsWith(v21.texto));
    // nenhuma nota retirada por ausência em 1883: as 3 sem chamada continuam, para a 1C3-02
    assert.deepEqual(INV.resumo.sem_chamada, ['v19-sem-chamada', 'v36-sem-chamada', 'v52-sem-chamada']);
    // a tarefa não muda sermões: nenhuma camada posterior é da 1C3-01, e o registro diz 0 sermões alterados
    assert.ok(!CAMADAS.some((c) => /1C3-01/.test(`${c.id} ${c.tarefa || ''}`)));
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-01');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.resultado.sermoes_alterados, 0);
    assert.equal(and.registro, 'revisao-1883/inventario-notas-1893.json');
  });

  test('1C3-02: notas sem chamada e chamadas sem nota (v19 e v36 com a chamada no lugar impresso em 1893; v52 preservada sem chamada)', () => {
    const R = ler('revisao-1883/chamadas-tomos1a3.json');
    const ids = CAMADAS.map((c) => c.id);
    assert.ok(ids.indexOf('1C3-02') > ids.indexOf('V13-doc'), 'camada 1C3-02 depois da V13-doc');
    // o inventário de partida é a lista de COLACAO.md, e cada um dos 14 sermões tem a situação e o registro
    const colacao = [...fs.readFileSync(path.join(V, 'COLACAO.md'), 'utf8').matchAll(/^- (v\d\d): \d nota\(s\) sem chamada, \d chamada\(s\) sem nota$/gm)].map((m) => m[1]);
    assert.deepEqual(R.historico.map((h) => h.sermao), colacao);
    assert.equal(colacao.length, 14);
    assert.ok(R.historico.every((h) => h.situacao && (h.registro || /nesta tarefa/.test(h.situacao))));
    const notas = (t) => [...t.matchAll(/^@nota(?: (\d+)|-sem-chamada) (1883|1893|projeto)\n(.*)$/gm)].map((m) => ({ num: m[1] ?? null, origem: m[2], texto: m[3] }));
    const multiset = (t) => notas(t).map((n) => `${n.origem}|${n.texto}`).sort();
    for (const [c, trecho, nota, seguinte] of [
      ['v19', 'dans le moment où il est le plus endormi[^4] ; de même', 'Matth. xxiv, 43.', 'Ibid. 27.'],
      ['v36', 'vous n’en avez point[^4]. ” Hélas', 'Vie des Pères du désert, t.II, p.417.', 'III REG. XIV.'],
    ]) {
      // o texto logo depois da 1C3-02 (a 1C3-03 mudou depois a paragrafação de v19 e v36, sem mudar chamadas e notas)
      const agora = textoDepoisDe(c, '1C3-02'), antes = textoDepoisDe(c, 'V13-doc');
      assert.ok(antes !== null && agora !== null, `${c}: a camada se desfaz`);
      assert.deepEqual(notas(texto(c)), notas(agora), `${c}: notas de agora iguais às da 1C3-02`);
      // a chamada está no lugar impresso na transcrição de 1893, e a nota é a 4 (de 1893), seguida da nota que vinha depois dela
      assert.ok(agora.includes(trecho), c);
      const n = notas(agora);
      assert.deepEqual(n.find((x) => x.num === '4'), { num: '4', origem: '1893', texto: nota }, c);
      assert.equal(n.find((x) => x.num === '5').texto, seguinte, c);
      assert.ok(!agora.includes('@nota-sem-chamada'), `${c}: sem nota sem chamada`);
      // antes da camada, a nota estava sem chamada; nenhuma nota ganha, perde, muda de texto ou de origem
      assert.ok(antes.includes(`@nota-sem-chamada 1893\n${nota}\n`), c);
      assert.deepEqual(multiset(agora), multiset(antes), c);
      // o corpo só muda na chamada (e no «3» solto de v19, que era ela)
      const corpo = (t) => t.split('\n\n@nota')[0].replace(/\[\^\d+\]/g, '');
      assert.equal(corpo(agora), corpo(antes).replace('le plus endormi 3 ;', 'le plus endormi ;'), c);
      assert.equal(CAT.find((s) => s.codigo === c).notas, n.filter((x) => x.num).length, `${c}: catálogo`);
      assert.ok(CAT.find((s) => s.codigo === c).revisao_1883.registros.includes('revisao-1883/chamadas-tomos1a3.json'), c);
    }
    // v52: o lugar da chamada não está impresso; a nota continua sem chamada e o sermão não muda nesta camada
    assert.match(texto('v52'), /^@nota-sem-chamada 1893\nMATTH\. XV, 25\.$/m);
    assert.equal(R.decisoes.find((d) => d.id === 'v52-sc').decisao, 'preservar');
    assert.ok(!R.itens.some((x) => x.codigo === 'v52'));
    assert.equal(textoDepoisDe('v52', 'V13-doc'), textoDepoisDe('v52', '1C3-02'));
    // só v19 e v36 mudam nesta camada
    assert.deepEqual([...new Set(R.itens.map((x) => x.codigo))].sort(), ['v19', 'v36']);
    // nos 85 sermões: a única nota sem chamada é a de v52; toda chamada tem a sua nota e toda nota numerada a sua chamada
    for (const s of CAT) {
      const t = texto(s.codigo);
      const corpo = t.split('\n\n@nota')[0];
      const chamadas = [...corpo.matchAll(/\[\^([^\]]+)\]/g)].map((m) => m[1]);
      const nums = notas(t).filter((x) => x.num).map((x) => x.num);
      assert.deepEqual([...new Set(chamadas)].sort(), [...nums].sort(), s.codigo);
      assert.equal(new Set(chamadas).size, chamadas.length, `${s.codigo}: chamada repetida`);
      assert.equal(/^@nota-sem-chamada/m.test(t), s.codigo === 'v52', `${s.codigo}: nota sem chamada`);
    }
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-02');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.registro, 'revisao-1883/chamadas-tomos1a3.json');
  });

  test('1C3-03: paragrafação conferida com 1883 (cada candidato visto na imagem e decidido; só espaços e cabeçalhos de parágrafo mudam)', () => {
    const R = ler('revisao-1883/paragrafos-1c3.json');
    const ids = CAMADAS.map((c) => c.id);
    assert.equal(ids.indexOf('1C3-03'), ids.indexOf('1C3-02') + 1, 'camada 1C3-03 logo depois da 1C3-02');
    // as decisões do TSV são as do registro: 263 candidatos, cada um com sinal, evidência e (fora os não alinhados) a página de 1883
    const campos = ['id', 'sermao', 'tomo', 'paragrafo', 'sinal', 'pagina_1883_pdf', 'linha_1883', 'decisao', 'fim', 'inicio', 'evidencia'];
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'paragrafos-1c3.tsv'), 'utf8').split('\n')
      .filter((l) => l && !l.startsWith('#') && !l.startsWith('id\t')).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [campos[i], v])));
    assert.deepEqual(R.decisoes.map((d) => [d.id, d.sermao, d.decisao, d.fim, d.inicio, d.evidencia]), tsv.map((d) => [d.id, d.sermao, d.decisao, d.fim, d.inicio, d.evidencia]));
    assert.deepEqual(R.decisoes.map((d) => d.id), Array.from({ length: 263 }, (_, i) => `P${String(i + 1).padStart(3, '0')}`));
    const k = {};
    for (const d of R.decisoes) k[d.decisao] = (k[d.decisao] || 0) + 1;
    assert.deepEqual(k, { separar: 40, juntar: 143, manter_v24: 4, ok: 72, mover_numero: 3, separar_num: 1 });
    assert.deepEqual(R.resumo.por_decisao, { juntar: 143, separar: 40, separar_num: 1, mover_numero: 3, ok: 72, manter_v24: 4 });
    for (const d of R.decisoes) {
      assert.ok(d.evidencia.length > 10 && d.fim && d.inicio, `${d.id}: sem evidência ou âncora`);
      assert.ok(d.pagina_1883_pdf || d.sinal === 'nao_alinhado', `${d.id}: sem página de 1883`);
      assert.ok(!CAT.find((s) => s.codigo === d.sermao).inedito, `${d.id}: inédito`);
    }
    // nos 77 sermões de 1883: o conteúdo (sem espaços e sem cabeçalhos de parágrafo) e as notas são os da 1C3-02; os inéditos não mudam
    const conteudo = (t) => t.replace(/^@paragrafo \d+$/gm, '').replace(/\s+/g, '');
    const nPar = (t) => (t.match(/^@paragrafo \d+$/gm) || []).length;
    const porSermao = {};
    for (const d of R.decisoes) (porSermao[d.sermao] ||= []).push(d);
    let antesT = 0, depoisT = 0;
    for (const s of CAT) {
      const agora = depoisDa1C3_03(s.codigo), antes = textoDepoisDe(s.codigo, '1C3-02');
      assert.ok(antes !== null && agora !== null, `${s.codigo}: a camada se desfaz`);
      assert.equal(conteudo(agora), conteudo(antes), `${s.codigo}: conteúdo mudou`);
      assert.equal(agora.split('\n\n@nota').slice(1).join('\n\n@nota'), antes.split('\n\n@nota').slice(1).join('\n\n@nota'), `${s.codigo}: notas mudaram`);
      assert.equal(agora.split('\n@paragrafo 1\n')[0], antes.split('\n@paragrafo 1\n')[0], `${s.codigo}: cabeçalho mudou`);
      assert.deepEqual((agora.match(/^@paragrafo (\d+)$/gm) || []), Array.from({ length: nPar(agora) }, (_, i) => `@paragrafo ${i + 1}`), `${s.codigo}: numeração`);
      assert.equal(s.paragrafos, nPar(agora), `${s.codigo}: catálogo`);
      const ds = porSermao[s.codigo] || [];
      const n = (x) => ds.filter((d) => d.decisao === x).length;
      assert.equal(nPar(agora), nPar(antes) - n('juntar') + n('separar') + n('separar_num'), `${s.codigo}: parágrafos`);
      const muda = ds.some((d) => ['juntar', 'separar', 'separar_num', 'mover_numero'].includes(d.decisao));
      assert.equal(agora !== antes, muda, `${s.codigo}: mudou sem decisão, ou decisão sem mudança`);
      assert.equal(R.itens.some((x) => x.codigo === s.codigo), muda, s.codigo);
      assert.equal(s.revisao_1883?.registros?.includes('revisao-1883/paragrafos-1c3.json') ?? false, muda, `${s.codigo}: registro no catálogo`);
      if (muda) {
        assert.deepEqual(R.paragrafos[s.codigo], { antes: nPar(antes), depois: nPar(agora) }, s.codigo);
        antesT += nPar(antes);
        depoisT += nPar(agora);
      }
      // cada decisão no texto de agora: juntado é um parágrafo só; separado são dois; ok e V24 ficam como estavam
      for (const d of ds) {
        const junto = agora.includes(`${d.fim} ${d.inicio}`);
        const quebra = new RegExp(`${esc(d.fim)}\\n\\n@paragrafo \\d+\\n${esc(d.inicio)}`).test(agora);
        const eraQuebra = antes.includes(`${d.fim}\n\n@paragrafo ${d.paragrafo}\n${d.inicio}`);
        if (d.decisao === 'juntar') assert.ok(junto && !quebra && eraQuebra, `${d.id}: juntar`);
        else if (d.decisao === 'separar' || d.decisao === 'separar_num') assert.ok(quebra && !junto && !eraQuebra, `${d.id}: separar`);
        else if (d.decisao === 'mover_numero') {
          const num = d.fim.match(/ ?[IVX]+\. –$/)[0];
          assert.ok(new RegExp(`${esc(d.fim.slice(0, -num.length))}\\n\\n@paragrafo \\d+\\n${esc(num.trim())} ${esc(d.inicio)}`).test(agora), `${d.id}: enumeração`);
        } else assert.ok(quebra === eraQuebra && junto === !eraQuebra, `${d.id}: «${d.decisao}» mudou`);
      }
    }
    assert.deepEqual([antesT, depoisT, Object.keys(R.paragrafos).length], [1305, 1203, 58]);
    // as trocas da camada: só cabeçalho retirado (junção), cabeçalho posto (separação), número de parágrafo e enumeração deslocada
    for (const x of R.itens) {
      const ok = (/^\n\n@paragrafo \d+\n$/.test(x.antes) && x.depois === ' ') || (x.antes === ' ' && /^\n\n@paragrafo \d+\n$/.test(x.depois))
        || (/^\d+$/.test(x.antes) && /^\d+$/.test(x.depois) && x.decisao === 'numeração')
        || (/^ ?[IVX]+\. –$/.test(x.antes) && x.depois === '') || (x.antes === '' && /^[IVX]+\. – $/.test(x.depois));
      assert.ok(ok, `${x.id}: troca fora do escopo ${JSON.stringify([x.antes, x.depois])}`);
    }
    // V24, v05: o «I. –» do fim do 2º parágrafo abre o 3º; «III. –» e «IV. –» também passam ao começo do seu parágrafo
    const v05 = texto('v05');
    assert.match(v05, /reconnaissance !\n\n@paragrafo 3\nI\. – Je dis donc, M\.F\./);
    assert.match(v05, /la sensualité\.\n\n@paragrafo \d+\nIII\. – Cette passion/);
    assert.match(v05, /leur endurcissement\.\n\n@paragrafo \d+\nIV\. – D’abord/);
    assert.ok(!/reconnaissance ! I\. –|sensualité\.III\.|endurcissement\.IV\./.test(v05));
    // V24: os itens de caixa v02-s020 e v10-s085 e «(Note du Saint.)» de v64 ficam como estão, com as suas quebras
    assert.match(texto('v02'), /ce n’est plus de même :\n\n@paragrafo \d+\nLa brièveté de la vie/);
    assert.match(texto('v10'), /ce chrétien menteur\.\n\n@paragrafo \d+\nVoyons sa foi/);
    assert.match(texto('v64'), /Saint Jean\n\n@paragrafo \d+\n\(Note du Saint\.\)\n\n@paragrafo \d+\nChrysostome/);
    // exceções: nas junções P007, P050 e P252 a maiúscula fica como está (1883 tem minúscula); registradas para o relatório final
    for (const [c, trecho] of [['v02', 'plaisirs ; Il fait'], ['v06', 'le Sauveur : “ Voulez-vous'], ['v74', 'déchirants ? Hélas ! M.F., non']]) assert.ok(texto(c).includes(trecho), c);
    assert.deepEqual(R.excecoes.map((e) => e.id), ['P007', 'P050', 'P252', 'P006', 'P071', 'P237 e P238']);
    assert.deepEqual(R.observacoes.map((o) => o.sermao), ['v28', 'v29', 'v64']);
    assert.ok(depoisDa1C3_03('v28').includes('En troisième lieu, dans ce monde') && depoisDa1C3_03('v29').includes('Oh ! que ce jour est consolant') && /^1\. – Avant que la croix/m.test(depoisDa1C3_03('v64')), 'observações sem mudança no texto da 1C3-03 (v64 «1.» foi remetido à 1C3-05)');
    // o complemento: 4 linhas recuadas não alinhadas vistas na imagem, uma separação (P263)
    assert.equal(R.metodo.complemento_visto.length, 4);
    assert.equal(R.decisoes.find((d) => d.id === 'P263').sinal, 'recuo_nao_alinhado');
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-03');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.registro, 'revisao-1883/paragrafos-1c3.json');
  });

  test('1C3-04: hífens no meio da palavra (V16) e V24 (cada caso dos tomos 1 a 3 visto na imagem; só saem hífens)', () => {
    const R = ler('revisao-1883/hifens-1c3.json');
    const ids = CAMADAS.map((c) => c.id);
    assert.equal(ids.indexOf('1C3-04'), ids.indexOf('1C3-03') + 1, 'camada 1C3-04 logo depois da 1C3-03');
    const campos = ['id', 'sermao', 'tomo', 'grupo', 'antes', 'texto', 'depois', 'novo', 'decisao', 'pagina_1883_pdf', 'leitura_1883', 'evidencia'];
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'hifens-1c3.tsv'), 'utf8').split('\n')
      .filter((l) => l && !l.startsWith('#') && !l.startsWith('id\t')).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [campos[i], v])));
    assert.deepEqual(R.decisoes.map((d) => campos.map((c) => String(d[c]))), tsv.map((d) => campos.map((c) => d[c])));
    assert.deepEqual(R.decisoes.map((d) => d.id), Array.from({ length: 121 }, (_, i) => `H${String(i + 1).padStart(3, '0')}`));
    const k = {};
    for (const d of R.decisoes) k[d.decisao] = (k[d.decisao] || 0) + 1;
    assert.deepEqual(k, { tirar_hifen: 77, indeterminada: 1, v24: 2, registrar: 17, registrar_inedito: 24 });
    assert.deepEqual(R.resumo.hifens_tirados_por_tomo, { 1: 3, 2: 72, 3: 2 });
    assert.deepEqual(R.metodo.levantamento.contagem, { hifen: 78, inedito: 24, espacado: 4, entre_palavras: 84 });
    // cada candidato do levantamento tem a sua decisão (hífen, inédito, espaço junto ao hífen)
    const chave = (c, t, a) => `${c}|${t}|${a.slice(-8)}`;
    const cand = ['hifen', 'inedito', 'espacado'].flatMap((g) => R.metodo.levantamento.candidatos[g].map((x) => chave(x.sermao, x.texto, x.antes))).sort();
    const comDecisao = R.decisoes.filter((d) => ['hifen', 'inedito'].includes(d.grupo) || (/ -|- /.test(d.texto) && !d.texto.includes(':')))
      .map((d) => chave(d.sermao, d.texto, d.antes)).sort();
    assert.deepEqual(cand, comDecisao);
    const MUDAM = ['tirar_hifen', 'v24'];
    for (const d of R.decisoes) {
      const s = CAT.find((x) => x.codigo === d.sermao);
      assert.ok(d.evidencia.length > 20, `${d.id}: sem evidência`);
      if (s.inedito) assert.ok(['registrar_inedito', 'registrar'].includes(d.decisao) && !d.pagina_1883_pdf, `${d.id}: inédito com decisão de 1883`);
      else assert.ok(d.pagina_1883_pdf && d.leitura_1883 && [1, 2, 3].includes(s.tomo), `${d.id}: sem página ou leitura de 1883`);
      if (d.decisao === 'tirar_hifen') assert.ok([...d.texto].some((ch, i) => ch === '-' && d.texto.slice(0, i) + d.texto.slice(i + 1) === d.novo), `${d.id}: tira mais que um hífen`);
      else if (d.decisao === 'v24') assert.ok((d.sermao === 'v13' && d.texto === 'lui : même' && d.novo === 'lui-même') || (d.sermao === 'v38' && d.texto === 'coupez -le' && d.novo === 'coupez-le'), d.id);
      else assert.equal(d.novo, d.texto, `${d.id}: decisão sem mudança com forma nova`);
      if (d.decisao === 'tirar_hifen') assert.equal(d.leitura_1883.replace('-|', '').replace('|', ''), d.novo, `${d.id}: a leitura de 1883 não é a forma nova`);
      // no texto da 1C3-03 o caso está uma vez; no de agora, a forma nova está no lugar e a antiga, nas que mudam, saiu
      const antes = textoDepoisDe(d.sermao, '1C3-03'), agora = depoisDa1C3_04(d.sermao);
      const conta = (t, x) => t.split(x).length - 1;
      assert.equal(conta(antes, d.antes + d.texto + d.depois), 1, `${d.id}: caso no texto da 1C3-03`);
      assert.equal(conta(agora, d.antes + d.novo + d.depois), 1, `${d.id}: forma no texto de agora`);
      if (MUDAM.includes(d.decisao)) assert.equal(conta(agora, d.antes + d.texto + d.depois), 0, `${d.id}: forma antiga ficou`);
    }
    // nos 85 sermões, no texto logo depois da camada: letras, notas, chamadas e parágrafos iguais aos da 1C3-03; só saem
    // hífens; os inéditos não mudam
    const letras = (t) => t.replace(/[\W_]/gu, '');
    const porSermao = {};
    for (const d of R.decisoes) (porSermao[d.sermao] ||= []).push(d);
    let mudados = 0;
    for (const s of CAT) {
      const antes = textoDepoisDe(s.codigo, '1C3-03'), agora = depoisDa1C3_04(s.codigo);
      assert.ok(antes !== null, `${s.codigo}: a camada se desfaz`);
      assert.equal(letras(agora), letras(antes), `${s.codigo}: letras mudaram`);
      assert.equal(agora.split('\n\n@nota').slice(1).join('\n\n@nota'), antes.split('\n\n@nota').slice(1).join('\n\n@nota'), `${s.codigo}: notas mudaram`);
      assert.deepEqual(agora.match(/\[\^[^\]]+\]/g), antes.match(/\[\^[^\]]+\]/g), `${s.codigo}: chamadas mudaram`);
      assert.deepEqual(agora.match(/^@.*$/gm), antes.match(/^@.*$/gm), `${s.codigo}: cabeçalhos e parágrafos mudaram`);
      const ds = (porSermao[s.codigo] || []).filter((d) => MUDAM.includes(d.decisao));
      const hifens = (t) => (t.match(/-/g) || []).length;
      const n = ds.filter((d) => d.decisao === 'tirar_hifen').length - ds.filter((d) => d.texto === 'lui : même').length;
      assert.equal(hifens(agora), hifens(antes) - n, `${s.codigo}: hífens`);
      assert.equal(agora !== antes, ds.length > 0, `${s.codigo}: mudou sem decisão, ou decisão sem mudança`);
      assert.equal(s.revisao_1883?.registros?.includes('revisao-1883/hifens-1c3.json') ?? false, ds.length > 0, `${s.codigo}: registro no catálogo`);
      if (s.inedito) assert.equal(agora, antes, `${s.codigo}: inédito mudou`);
      if (ds.length) mudados++;
    }
    assert.equal(mudados, 26);
    // as trocas: um hífen tirado, ou as duas da V24
    assert.equal(R.itens.length, 79);
    for (const x of R.itens) {
      const ok = (x.antes === '-' && x.depois === '') || (x.codigo === 'v13' && x.antes === ' : ' && x.depois === '-') || (x.codigo === 'v38' && x.antes === ' ' && x.depois === '');
      assert.ok(ok, `${x.id}: troca fora do escopo ${JSON.stringify([x.antes, x.depois])}`);
    }
    // no texto logo depois da camada: as formas novas; o indeterminado, as observações e os inéditos como estavam; a V21 é da 1C3-06
    assert.ok(depoisDa1C3_04('v11').includes('pas le bonheur de le connaître') && !depoisDa1C3_04('v11').includes('bon-heur'));
    assert.ok(depoisDa1C3_04('v23').includes('ne cherchera-t-il pas') && depoisDa1C3_04('v30').includes('elle nous représente la corde'));
    assert.ok(depoisDa1C3_04('v13').includes('le bon Dieu lui-même qui a commencé') && depoisDa1C3_04('v38').includes('coupez-le et jetez-le dans le feu'));
    assert.ok(depoisDa1C3_04('v12').includes('ce vieux mal-embouché qui'), 'v12: indeterminado, sem mudança');
    for (const [c, t] of [['v10', 'mettez-vous- entre'], ['v22', 'vivons nous- même'], ['v16', 'de la-sainte Vierge'], ['v60', 'croyez-peut-être'], ['v83', 'Jésus- Christ'], ['v84', 'seriez-damné']]) assert.ok(depoisDa1C3_04(c).includes(t), `${c}: observação sem mudança`);
    for (const [c, t] of [['v82', 'Sei-gneur'], ['v80', 'conse-quetur'], ['v85', 'Saint-Sacre-ment'], ['v14', 'de-mander']]) assert.ok(depoisDa1C3_04(c).includes(t), `${c}: inédito sem mudança`);
    for (const [c, t] of [['v21', '(non seulement) comme Dieu'], ['v28', '(non) seulement il ne m’en'], ['v42', 'croyez (vous que) Joseph']]) assert.ok(depoisDa1C3_04(c).includes(t), `${c}: V21 fica para a 1C3-06`);
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-04');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.registro, 'revisao-1883/hifens-1c3.json');
  });
  test('1C3-05: algarismos no lugar de letras (cada caso de 1883 visto na imagem; só algarismos trocados por letras) e V22 nos inéditos', () => {
    const R = ler('revisao-1883/algarismos-1c3.json');
    const ids = CAMADAS.map((c) => c.id);
    assert.equal(ids.indexOf('1C3-05'), ids.indexOf('1C3-04') + 1, 'camada 1C3-05 logo depois da 1C3-04');
    const campos = ['id', 'sermao', 'tomo', 'grupo', 'onde', 'antes', 'texto', 'depois', 'novo', 'decisao', 'pagina_1883_pdf', 'leitura_1883', 'evidencia'];
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'algarismos-1c3.tsv'), 'utf8').split('\n')
      .filter((l) => l && !l.startsWith('#') && !l.startsWith('id\t')).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [campos[i], v])));
    assert.deepEqual(R.decisoes.map((d) => campos.map((c) => String(d[c]))), tsv.map((d) => campos.map((c) => d[c])));
    assert.deepEqual(R.decisoes.map((d) => d.id), Array.from({ length: 36 }, (_, i) => `A${String(i + 1).padStart(3, '0')}`));
    const k = {};
    for (const d of R.decisoes) k[d.decisao] = (k[d.decisao] || 0) + 1;
    assert.deepEqual(k, { letra_1883: 13, ordinal: 16, sem_prova: 3, registrar: 1, v22: 3 });
    assert.deepEqual(R.metodo.levantamento.contagem, { misto: 34, secao: 1, solto: 1 });
    assert.deepEqual(R.resumo.trocas_por_tomo, { 1: 2, 2: 8, 3: 2, 4: 1 });
    // cada candidato do levantamento tem a sua decisão, e vice-versa
    const chave = (g, x) => [g, x.sermao, x.onde, x.antes, x.texto, x.depois].join('|');
    const cand = Object.entries(R.metodo.levantamento.candidatos).flatMap(([g, v]) => v.map((x) => chave(g, x))).sort();
    assert.deepEqual(cand, R.decisoes.map((d) => chave(d.grupo, d)).sort());
    const MUDAM = ['letra_1883', 'v22'];
    const V22 = ['v82', 'v84', 'v85'];
    const conta = (t, x) => t.split(x).length - 1;
    const algarismoPorLetra = (a, b) => a.length === b.length && a !== b && [...a].every((ch, i) => ch === b[i] || (/\d/.test(ch) && /[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]/.test(b[i])));
    for (const d of R.decisoes) {
      const s = CAT.find((x) => x.codigo === d.sermao);
      assert.ok(d.evidencia.length > 20, `${d.id}: sem evidência`);
      if (d.decisao === 'letra_1883') {
        assert.ok(!s.inedito && d.pagina_1883_pdf && d.leitura_1883 && !V22.includes(d.sermao), `${d.id}: sem página ou leitura de 1883`);
        assert.ok(algarismoPorLetra(d.texto, d.novo) && !/\d/.test(d.novo), `${d.id}: troca que não é só algarismo por letra`);
        assert.ok(d.leitura_1883.replace(/\|/g, ' ').includes(d.novo), `${d.id}: a leitura de 1883 não tem a forma nova`);
      } else if (d.decisao === 'v22') {
        assert.ok(s.inedito && V22.includes(d.sermao) && d.texto === 'I1' && d.novo === 'Il' && !d.pagina_1883_pdf, `${d.id}: fora da V22`);
      } else assert.equal(d.novo, d.texto, `${d.id}: decisão sem mudança com forma nova`);
      if (d.decisao === 'sem_prova') assert.ok(d.onde === 'nota 1893' && !d.pagina_1883_pdf, `${d.id}: sem prova fora das notas de 1893`);
      if (d.decisao === 'ordinal') assert.match(d.texto, /^\d+(?:er|e|ème|a)$/, d.id);
      if (d.decisao === 'registrar') assert.ok(d.grupo === 'solto' && d.sermao === 'v74' && d.leitura_1883.includes('moi ! »'), d.id);
      // no texto da 1C3-04 o caso está uma vez; no da 1C3-05, a forma nova está no lugar e a antiga, nas que mudam, saiu
      const antes = textoDepoisDe(d.sermao, '1C3-04'), agora = depoisDa1C3_05(d.sermao);
      assert.equal(conta(antes, d.antes + d.texto + d.depois), 1, `${d.id}: caso no texto da 1C3-04`);
      assert.equal(conta(agora, d.antes + d.novo + d.depois), 1, `${d.id}: forma no texto da 1C3-05`);
      if (MUDAM.includes(d.decisao)) assert.equal(conta(agora, d.antes + d.texto + d.depois), 0, `${d.id}: forma antiga ficou`);
    }
    assert.deepEqual(R.decisoes.filter((d) => d.decisao === 'v22').map((d) => d.sermao), V22);
    // nos 85 sermões: só algarismos trocados por letras, nas posições decididas; chamadas, metadados e parágrafos iguais;
    // notas iguais, fora a troca registrada da V22 na nota 6 de v82
    const porSermao = {};
    for (const d of R.decisoes) if (MUDAM.includes(d.decisao)) (porSermao[d.sermao] ||= []).push(d);
    const notas = (t) => t.split('\n\n@nota').slice(1).join('\n\n@nota');
    let mudados = 0, trocas = 0;
    for (const s of CAT) {
      const c = s.codigo, antes = textoDepoisDe(c, '1C3-04'), agora = depoisDa1C3_05(c);
      assert.equal(agora.length, antes.length, `${c}: tamanho`);
      const dif = [...antes].map((ch, i) => [ch, agora[i]]).filter(([a, b]) => a !== b);
      assert.ok(dif.every(([a, b]) => /\d/.test(a) && /[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]/.test(b)), `${c}: mudou algo que não é algarismo por letra`);
      const ds = porSermao[c] || [];
      assert.equal(dif.length, ds.reduce((n, d) => n + [...d.texto].filter((ch, i) => ch !== d.novo[i]).length, 0), `${c}: trocas fora das decisões`);
      trocas += dif.length;
      assert.deepEqual(agora.match(/\[\^[^\]]+\]/g), antes.match(/\[\^[^\]]+\]/g), `${c}: chamadas mudaram`);
      assert.deepEqual(agora.match(/^@.*$/gm), antes.match(/^@.*$/gm), `${c}: metadados e parágrafos mudaram`);
      if (c === 'v82') assert.equal(notas(agora), notas(antes).replace('dans la guerre. I1 leur fit', 'dans la guerre. Il leur fit'), 'v82: só a nota da V22');
      else assert.equal(notas(agora), notas(antes), `${c}: notas mudaram`);
      assert.equal(agora !== antes, ds.length > 0, `${c}: mudou sem decisão, ou decisão sem mudança`);
      const noCat = s.revisao_1883?.registros?.includes('revisao-1883/algarismos-1c3.json') ?? false;
      assert.equal(noCat, ds.length > 0 && !s.inedito, `${c}: registro no catálogo`);
      if (s.inedito) assert.ok(!s.revisao_1883 && (agora === antes || V22.includes(c)), `${c}: inédito fora da V22`);
      // «palavras» do catálogo igual à contagem do texto de agora (a 1C3-04 deixou 25 desatualizados; corrigidos aqui)
      const pars = [...texto(c).matchAll(/^@paragrafo \d+\n(.*)$/gm)].map((m) => m[1]);
      assert.equal(s.palavras, (pars.join(' ').match(/[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+/g) || []).length, `${c}: palavras`);
      // nenhum «I1», «i1» ou «1’on» sobra
      assert.ok(!/(?<![\w])(?:[Ii]1|1’on)(?![\w])/.test(agora), `${c}: algarismo no lugar de letra restante`);
      if (ds.length) mudados++;
    }
    assert.equal(mudados, 15);
    assert.equal(trocas, 16);
    assert.equal(R.itens.length, 16);
    assert.ok(R.itens.every((x) => /^\d$/.test(x.antes) && /^[A-Za-z]$/.test(x.depois)), 'cada troca é um algarismo por uma letra');
    assert.deepEqual(R.notas_1893_trocadas.map((x) => [x.sermao, x.depois === x.antes.replace('I1 leur fit', 'Il leur fit') && x.antes !== x.depois]), [['v82', true]]);
    // no texto da 1C3-05: as formas novas; os casos sem prova, o v74 e os ordinais como estavam
    assert.match(depoisDa1C3_05('v64'), /^I\. – Avant que la croix/m);
    for (const [c, t] of [['v10', 'montrer que la prière'], ['v43', 'une personne que l’on sait'], ['v53', 'ne nous donne-t-il pas'], ['v45', 'du corps, il leur dit'], ['v82', 'Il leur fit servir'], ['v84', 'Il le ramena'], ['v85', 'Il n’y a que les papes']]) assert.ok(depoisDa1C3_05(c).includes(t), `${c}: forma nova`);
    for (const [c, t] of [['v47', 'ROM. XIII, 9-1O.'], ['v49', 'PS. LXXXIII, 1l.'], ['v51', 'au 3O septembre'], ['v74', 'malheur à moi 1 ” Le pape'], ['v15', 'Epist. 22a ad Eustochium.'], ['v52', 'Hom. 1a super Missus est']]) assert.ok(depoisDa1C3_05(c).includes(t), `${c}: sem mudança`);
    const D = Object.fromEntries(REG.decisoes.map((d) => [d.id, d]));
    assert.match(D.V22.estado, /^aplicada na 1C3-05 \(2026-12-17\)/);
    assert.deepEqual(D.V22.historico_do_estado, ['decidida, não aplicada']);
    const A = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento;
    const and = A.find((a) => a.tarefa === '1C3-05');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.registro, 'revisao-1883/algarismos-1c3.json');
    assert.equal(and.excecoes_para_o_relatorio.length, 2);
    assert.match(A.find((a) => a.tarefa === '1C3-04').correcao_posterior, /palavras/);
  });

  test('1C3-06: divergências adiadas da V11 e decisões específicas (V21, V23, V24; cada caso visto na imagem de 1883, só os nomeados)', () => {
    const R = ler('revisao-1883/divergencias-1c3.json');
    const ids = CAMADAS.map((c) => c.id);
    assert.equal(ids.indexOf('1C3-06'), ids.indexOf('1C3-05') + 1, 'camada 1C3-06 logo depois da 1C3-05');
    const campos = ['id', 'sermao', 'tomo', 'decisao', 'antes', 'texto', 'depois', 'novo', 'pagina_1883_pdf', 'leitura_1883', 'evidencia'];
    const tsv = fs.readFileSync(path.join(V, 'revisao-1883', 'divergencias-1c3.tsv'), 'utf8').split('\n')
      .filter((l) => l && !l.startsWith('#') && !l.startsWith('id\t')).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [campos[i], v])));
    assert.deepEqual(R.decisoes.map((d) => campos.map((c) => String(d[c]))), tsv.map((d) => campos.map((c) => d[c])));
    // só os casos que as decisões nomeiam, com a forma que elas autorizam
    const AUTORIZADAS = [
      ['D01', 'v01', 'V24', 'I – Nous lisons', 'I. – Nous lisons', /^I\. — Nous lisons/],
      ['D02', 'v01', 'V24', '(serez) les victimes de ma colère', '(serez) la victime de ma colère', /\(serez\) la victime de ma/],
      ['D03', 'v04', 'V23', 'par l’aumône [^4]). ” Il y a', 'par l’aumône [^4]. ” (Dan. IV, 24). Il y a', /l’aumône\. » \(Dan\.\| iv, 24\)\. Il y a/],
      ['D04', 'v19', 'V24', 'cette nuit. ” ” Allez, mon ami', 'cette nuit. ” “ Allez, mon ami', /cette nuit\. Allez,\| mon ami, lui dit le Père/],
      ['D05', 'v21', 'V21', '(non seulement) comme Dieu', '(non-seulement) comme Dieu', /\(non-seulement\) comme Dieu/],
      ['D06', 'v28', 'V21', '(non) seulement il ne m’en', '(non-)seulement il ne m’en', /\(non-\)seulement il ne m’en/],
      ['D07', 'v42', 'V21', 'croyez (vous que) Joseph', 'croyez-(vous que) Joseph', /croyez-\(vous que\) Joseph/],
      ['D08', 'v66', 'V24', 'I – Si nous ouvrons', 'I. – Si nous ouvrons', /^I\. Si nous ouvrons/],
      ['D09', 'v78', 'V24', 'ô mon Dieu’ ! comment', 'ô mon Dieu ! comment', /ô mon Dieu! comment/],
    ];
    assert.deepEqual(R.decisoes.map((d) => [d.id, d.sermao, d.decisao, d.texto, d.novo]), AUTORIZADAS.map((a) => a.slice(0, 5)));
    const conta = (t, x) => t.split(x).length - 1;
    for (const [id, , , , , rx] of AUTORIZADAS) {
      const d = R.decisoes.find((x) => x.id === id);
      const s = CAT.find((x) => x.codigo === d.sermao);
      assert.ok(!s.inedito && s.tomo === d.tomo && /^\d+$/.test(d.pagina_1883_pdf) && d.evidencia.length > 40, `${id}: tomo, página ou evidência`);
      assert.match(d.leitura_1883, rx, `${id}: leitura de 1883`);
      const antes = textoDepoisDe(d.sermao, '1C3-05'), agora = textoDepoisDe(d.sermao, '1C3-06');
      assert.equal(conta(antes, d.antes + d.texto + d.depois), 1, `${id}: caso no texto da 1C3-05`);
      assert.equal(conta(agora, d.antes + d.novo + d.depois), 1, `${id}: forma nova no texto da 1C3-06`);
      assert.equal(conta(agora, d.antes + d.texto + d.depois), 0, `${id}: forma antiga ficou`);
    }
    // v19: 1883 não imprime aspas no trecho; só a direção de uma aspa muda
    assert.ok(!/[“”«»]/.test(R.decisoes.find((d) => d.id === 'D04').leitura_1883));
    // nos 85 sermões: o texto da 1C3-06 é exatamente o da 1C3-05 com as trocas decididas, e nada mais; notas, chamadas,
    // metadados e parágrafos iguais; registro no catálogo só nos alterados; «palavras» igual ao texto
    const notas = (t) => t.split('\n\n@nota').slice(1).join('\n\n@nota');
    const porSermao = {};
    for (const d of R.decisoes) (porSermao[d.sermao] ||= []).push(d);
    let mudados = 0;
    for (const s of CAT) {
      const c = s.codigo, antes = textoDepoisDe(c, '1C3-05'), agora = textoDepoisDe(c, '1C3-06');
      const ds = porSermao[c] || [];
      let esperado = antes;
      for (const d of ds) esperado = esperado.replace(d.antes + d.texto + d.depois, d.antes + d.novo + d.depois);
      assert.equal(agora, esperado, `${c}: mudou algo fora das decisões da 1C3-06`);
      assert.equal(agora !== antes, ds.length > 0, `${c}: mudou sem decisão, ou decisão sem mudança`);
      assert.deepEqual(agora.match(/\[\^[^\]]+\]/g), antes.match(/\[\^[^\]]+\]/g), `${c}: chamadas mudaram`);
      assert.deepEqual(agora.match(/^@.*$/gm), antes.match(/^@.*$/gm), `${c}: metadados e parágrafos mudaram`);
      assert.equal(notas(agora), notas(antes), `${c}: notas mudaram`);
      const noCat = s.revisao_1883?.registros?.includes('revisao-1883/divergencias-1c3.json') ?? false;
      assert.equal(noCat, ds.length > 0, `${c}: registro no catálogo`);
      const pars = [...texto(c).matchAll(/^@paragrafo \d+\n(.*)$/gm)].map((m) => m[1]);
      assert.equal(s.palavras, (pars.join(' ').match(/[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+/g) || []).length, `${c}: palavras`);
      if (ds.length) mudados++;
    }
    assert.equal(mudados, 8);
    assert.deepEqual(R.resumo, { casos: 9, vistos_na_imagem: 9, por_decisao: { V24: 5, V23: 1, V21: 3 }, sermoes_alterados: 8, trocas: 9 });
    assert.equal(R.itens.length, 9);
    // V23: a nota 4 de 1893 de v04 e a sua chamada ficam (variante); a referência de 1883 fica no corpo, depois das aspas
    const v04 = textoDepoisDe('v04', '1C3-06');
    assert.match(v04, /\n@nota 4 1893\nDan\. IV, 24\.\n/);
    assert.equal(conta(v04, '[^4]'), 1);
    assert.equal(conta(v04, '(Dan. IV, 24).'), 1);
    // V21 sem extensão: os outros «non seulement» do corpus ficam como estavam
    const nonSeul = (f) => CAT.filter((s) => s.codigo !== 'v21' && s.codigo !== 'v28').reduce((n, s) => n + conta(f(s.codigo), 'non seulement'), 0);
    assert.equal(nonSeul((c) => textoDepoisDe(c, '1C3-06')), nonSeul((c) => textoDepoisDe(c, '1C3-05')));
    // números de seção: «I. – » como «II. – » e «III. – » dos mesmos sermões
    for (const c of ['v01', 'v66']) {
      const t = textoDepoisDe(c, '1C3-06');
      assert.match(t, /^I\. – /m, `${c}: I. –`);
      assert.ok(!/^I – /m.test(t), `${c}: I – sem ponto`);
    }
    // registro editorial: decisões aplicadas, com o estado anterior guardado
    const D = Object.fromEntries(REG.decisoes.map((d) => [d.id, d]));
    assert.match(D.V21.estado, /^aplicada na 1C3-06 \(2026-12-17\)/);
    assert.match(D.V23.estado, /^aplicada na 1C3-06 \(2026-12-17\)/);
    assert.deepEqual(D.V21.historico_do_estado, ['decidida, não aplicada']);
    assert.deepEqual(D.V23.historico_do_estado, ['decidida, não aplicada']);
    // o estado que a 1C3-06 gravou: o atual ou, depois da 1C3-07 (que o atualiza), o último do histórico
    const fez07 = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.some((a) => a.tarefa === '1C3-07');
    const est06 = fez07 ? D.V24.historico_do_estado[1] : D.V24.estado;
    assert.match(est06, /na 1C3-06 \(2026-12-17\), números de seção de v01 e v66/);
    assert.match(est06, /v64, v65, os itens de caixa e o prefácio no relatório da 1C3-07$/);
    assert.equal(D.V24.historico_do_estado.length, fez07 ? 2 : 1);
    assert.match(D.V24.historico_do_estado[0], /^aplicada em parte: v05 na 1C3-03/);
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-06');
    assert.match(and.estado, /^concluída/);
    assert.equal(and.registro, 'revisao-1883/divergencias-1c3.json');
    assert.deepEqual(and.excecoes_para_o_relatorio, []);
    assert.equal(and.ponto_de_partida, 'e0834c6');
  });

  test('1C3-07: medida do tomo 4 refeita depois da V13, relatório consolidado da Etapa 1 e nenhum sermão mudado', () => {
    const F = ler('revisao-1883/medida-tomo4-final.json');
    const M0 = ler('revisao-1883/medida-tomo4.json');
    const P4 = ler('revisao-1883/pontuacao-tomo4.json');
    const conta = (xs, f) => xs.reduce((o, x) => ((o[f(x)] = (o[f(x)] || 0) + 1), o), {});
    // medida: cada diferença de agora tem par numa das 980 da 1C2-13, sem repetição, com explicação e classe
    const antes = new Map(M0.itens.map((i) => [i.id, i]));
    assert.equal(antes.size, 980);
    assert.equal(F.antes.diferencas, 980);
    const usados = F.itens.map((i) => i.item_antes);
    assert.equal(new Set(usados).size, usados.length, 'item de antes pareado duas vezes');
    for (const i of F.itens) {
      const b = antes.get(i.item_antes);
      assert.ok(b && b.sermao === i.sermao && b.categoria === i.categoria, `${i.id}: par com a medida da 1C2-13`);
      assert.ok(i.explicacao && i.classe in F.classes, `${i.id}: explicação e classe`);
      if (i.texto_de_trabalho && i.categoria !== 'rodape_no_corpo') assert.ok(texto(i.sermao).includes(i.texto_de_trabalho), `${i.id}: no texto`);
      // pontuação que restou: nenhuma que a V13 mandou trocar pela leitura de 1883
      if (i.categoria === 'pontuacao') assert.notEqual(P4.itens.find((v) => v.id === i.item_antes)?.decisao, '1883', i.id);
    }
    assert.equal(F.itens.length, 580);
    assert.equal(F.agora.diferencas, 580);
    assert.deepEqual(conta(F.itens, (i) => i.classe), { conferida_na_imagem: 170, por_regra_sem_imagem: 393, preservada: 12, sem_solucao_documental: 5 });
    assert.deepEqual(F.agora.por_classe, conta(F.itens, (i) => i.classe));
    assert.deepEqual(F.agora.por_categoria, conta(F.itens, (i) => i.categoria));
    assert.equal(F.agora.vistas_na_imagem, F.itens.filter((i) => i.vista_na_imagem).length);
    assert.equal(F.agora.vistas_na_imagem, 187);
    assert.equal(F.agora.novas, 0);
    assert.equal(F.agora.sem_explicacao, 0);
    // o que sumiu: as 393 trocas «1883» da V13 e as 7 registradas (6 de caixa da V13, v66 na 1C3-06), e nada mais
    const sumiram = [...antes.keys()].filter((k) => !usados.includes(k)).sort();
    const v13 = P4.itens.filter((i) => i.decisao === '1883').map((i) => i.id);
    const fora = F.resolvidas.fora_da_v13_pontuacao.map((x) => x.id);
    assert.equal(v13.length, 393);
    assert.deepEqual(fora.sort(), ['v64-o009', 'v66-s002', 'v67-o005', 'v71-o008', 'v72-o011', 'v77-o004', 'v79-o004']);
    assert.deepEqual(sumiram, [...v13, ...fora].sort());
    assert.equal(F.resolvidas.total, 400);
    // v64-007: a explicação é a da decisão posterior (V17, V24); a da 1C2-13 fica como histórico, só nele
    const v64i = F.itens.find((i) => i.item_antes === 'v64-007');
    assert.equal(v64i.classe, 'preservada');
    assert.match(v64i.explicacao, /^preservado por decisão do responsável \(V17, decisao_v64, 2026-12-15; V24\)/);
    assert.equal(v64i.explicacao_na_1C2_13, antes.get('v64-007').explicacao);
    // depois da 1C3-08, também v70-001 (correção de v70), com a explicação antiga guardada do mesmo modo (o teste da 1C3-08 a confere)
    const FEZ08 = CAMADAS.some((c) => c.id === '1C3-08');
    assert.deepEqual(F.itens.filter((i) => 'explicacao_na_1C2_13' in i).map((i) => i.item_antes), FEZ08 ? ['v64-007', 'v70-001'] : ['v64-007']);
    // decisões de preservação (V17, V24): v64 «(Note du Saint.)» exatamente onde estava; v65 «chaos»
    assert.match(textoDepoisDe('v64', '1C3-06'), /Saint Jean\n\n@paragrafo 17\n\(Note du Saint\.\)\n\n@paragrafo 18\nChrysostome/);
    assert.ok(textoDepoisDe('v65', '1C3-06').includes('c’est un chaos[^8]'));
    assert.ok(!texto('v65').includes('cahos'));
    // nenhum sermão muda nesta tarefa: não há camada da 1C3-07, e o texto do fechamento (logo depois da 1C3-06) é o registrado
    // (depois da 1C3-08, a impressão digital da 1C3-07 fica em «sermoes_na_1C3_07»)
    const C = ler('revisao-1883/etapa1-consolidado.json');
    const F07 = C.sermoes_na_1C3_07 ?? C.sermoes_no_fechamento;
    assert.ok(!CAMADAS.some((c) => c.id === '1C3-07'));
    assert.equal(F07.camada, '1C3-06');
    assert.deepEqual(Object.keys(F07.sha256).sort(), CAT.map((s) => s.codigo).sort());
    for (const s of CAT) {
      const h = crypto.createHash('sha256').update(textoDepoisDe(s.codigo, '1C3-06'), 'utf8').digest('hex');
      assert.equal(h, F07.sha256[s.codigo], `${s.codigo}: texto do fechamento`);
    }
    // consolidado: números recontados do catálogo, dos sermões e dos registros
    assert.equal(C.corpus.sermoes, CAT.length);
    assert.deepEqual(C.corpus.ineditos, INEDITOS);
    assert.equal(C.corpus.de_1883, CAT.filter((s) => !s.inedito).length);
    for (const t of [1, 2, 3, 4]) assert.equal(C.corpus.de_1883_por_tomo[t], CAT.filter((s) => s.tomo === t && !s.inedito).length);
    assert.deepEqual(C.prefacio_1925.sermoes_nos_volumes_de_1883, C.corpus.de_1883_por_tomo);
    assert.equal(Object.values(C.prefacio_1925.entradas_nas_tabelas_de_1883).reduce((a, b) => a + b, 0), 76);
    assert.equal(C.corpus.de_1883, 77);
    assert.equal(C.corpus.paragrafos, CAT.reduce((n, s) => n + s.paragrafos, 0));
    // depois do encerramento, a correção 2-19 (v04) muda «palavras» do catálogo; o consolidado guarda as do encerramento
    const POS = fs.existsSync(path.join(V, 'revisao-1883', 'correcao-pos-etapa1.json')) ? ler('revisao-1883/correcao-pos-etapa1.json').palavras : {};
    const DEPOIS = Object.values(POS).reduce((n, x) => n + x.depois - x.antes, 0);
    assert.equal(C.corpus.palavras, CAT.reduce((n, s) => n + s.palavras, 0) - DEPOIS);
    const cabs = CAT.flatMap((s) => texto(s.codigo).split('\n').filter((l) => l.startsWith('@nota')));
    const origens = conta(cabs, (l) => l.match(/ (1883|1893|projeto)$/)?.[1] ?? 'sem origem');
    assert.deepEqual(origens, C.corpus.notas_por_origem);
    assert.deepEqual(C.corpus.notas_por_origem, { 1883: 144, 1893: 1103, projeto: 5 });
    assert.equal(C.corpus.notas, cabs.length);
    assert.equal(C.corpus.notas_sem_chamada, cabs.filter((l) => l.startsWith('@nota-sem-chamada')).length);
    const campos = Object.keys(C.revisao_das_palavras.total);
    for (const t of [1, 2, 3, 4]) {
      for (const k of campos) {
        const soma = CAT.filter((s) => s.tomo === t && !s.inedito).reduce((n, s) => n + (s.revisao_1883?.[k] ?? 0), 0);
        assert.equal(C.revisao_das_palavras[t][k], soma, `tomo ${t}: ${k}`);
      }
    }
    assert.equal(C.revisao_das_palavras.total.diferencas_conferidas, 2304);
    assert.equal(C.revisao_das_palavras.total.em_duvida, 0);
    let repostos = 0;
    for (const t of [1, 2, 3, 4]) repostos += ler(`revisao-1883/parenteses-tomo${t}.json`).itens.filter((i) => i.acao === 'A' || i.acao === 'T').length;
    assert.equal(C.parenteses_V11.total.repostos, repostos);
    assert.equal(repostos, 1287);
    const ap = [1, 2, 3, 4].map((t) => ler(`revisao-1883/pontuacao-aplicacao-tomo${t}.json`));
    assert.equal(C.pontuacao_V13.total.aplicados, ap.reduce((n, a) => n + a.resumo.aplicados, 0));
    assert.equal(C.pontuacao_V13.total.aplicados, 4420);
    assert.deepEqual(ap.flatMap((a) => a.nao_aplicados.map((x) => x.id)), ['v01-s084', 'v02-s020', 'v10-s085', 'v31-s001', 'v32-s004']);
    assert.equal(C.pontuacao_V13.total.intactos_ilegivel, 10);
    assert.equal(C.medida_tomo4.agora_1C3_07, F.agora.diferencas);
    assert.deepEqual(C.medida_tomo4.agora_por_classe, F.agora.por_classe);
    // as camadas até o encerramento (a 1C3-08, quando existe); as posteriores a ele, como a 2-19, não entram no consolidado
    const ATE08 = CAMADAS.findIndex((c) => c.id === '1C3-08');
    const NO_FECHO = ATE08 < 0 ? CAMADAS : CAMADAS.slice(0, ATE08 + 1);
    assert.deepEqual(C.camadas_posteriores_a_V13.map((c) => [c.id, c.trocas]), NO_FECHO.map((c) => [c.id, c.itens.length]));
    // divergências que nenhuma decisão cobre: continuam no texto, não alteradas; «M F.» só em v70
    for (const x of C.divergencias_nao_cobertas.casos) assert.ok(texto(x.sermao).includes(x.texto), `${x.sermao}: «${x.texto}»`);
    // no texto da 1C3-07 (logo depois da 1C3-06), «M F.» só em v70 (corrigido depois, na 1C3-08)
    assert.deepEqual(CAT.filter((s) => / M F\./.test(textoDepoisDe(s.codigo, '1C3-06'))).map((s) => s.codigo), ['v70']);
    assert.ok(texto('v74').includes('malheur à moi 1 ” Le pape'));
    // relatório: as partes que a tarefa pede
    const rel = fs.readFileSync(path.join(V, 'revisao-1883', 'RELATORIO-ETAPA1.md'), 'utf8');
    for (const s of ['## 2. Método e critérios', '## 3. Decisões V1 a V24', '## 4. Revisão das palavras', '## 5. Parênteses de 1883 (V11)',
      '## 6. Pontuação de 1883 (V13)', '## 7. Fechamento (1C3)', '## 8. Medida do tomo 4 refeita depois da V13', '## 9. Notas e variantes',
      '### 10.1 Conferido na imagem de 1883', '### 10.2 Decidido por regra', '### 10.3 Corrigido mecanicamente', '### 10.4 Preservado por decisão',
      '### 10.5 Sem solução documental', '## 11. Divergências que nenhuma decisão cobre', '## 12. Prefácio de 1925', '## 13. Contagens finais']) {
      assert.ok(rel.includes(s), s);
    }
    for (let i = 1; i <= 24; i++) assert.ok(rel.includes(`| V${i} |`), `V${i} no quadro das decisões`);
    assert.ok(rel.includes('«Cette première édition se composait de 80 sermons.»'));
    assert.ok(rel.includes('**Nada foi publicado; o `main` não foi alterado.**'));
    assert.ok(rel.includes('O site precisa de revisão humana'));
    assert.ok(!/recursos/.test(rel));
    // registro editorial: tarefa concluída sem mudança no texto; estados anteriores guardados; pendências antigas mantidas
    const and = REG.etapas.etapa_1.subetapas['1C3'].tarefas.andamento.find((a) => a.tarefa === '1C3-07');
    assert.match(and.estado, /^concluída: .*aguarda a avaliação do responsável \(2026-12-17\)$/);
    assert.equal(and.ponto_de_partida, '00f5415');
    assert.equal(and.resultado.sermoes_alterados, 0);
    assert.equal(and.relatorio, 'revisao-1883/RELATORIO-ETAPA1.md');
    assert.equal(and.excecoes_para_o_relatorio.length, 1);
    assert.match(and.excecoes_para_o_relatorio[0], /^v70 «Quelle bonté, M F\., quelle»/);
    // o estado que a 1C3-07 gravou: o atual ou, depois da 1C3-08, o guardado no histórico
    const C3 = REG.etapas.etapa_1.subetapas['1C3'];
    assert.equal(C3.historico_do_estado?.length ?? 0, FEZ08 ? 1 : 0);
    assert.match(FEZ08 ? C3.historico_do_estado[0].estado : C3.estado, /1C3-07 \(relatório consolidado, revisao-1883\/RELATORIO-ETAPA1\.md\) concluída em 2026-12-17; aguarda a avaliação do responsável$/);
    const D = Object.fromEntries(REG.decisoes.map((d) => [d.id, d]));
    assert.match(D.V24.estado, /^aplicada: v05 na 1C3-03 .*na 1C3-07 \(2026-12-17\), v64 «\(Note du Saint\.\)» preservado, v65 «chaos»/);
    const E1 = REG.etapas.etapa_1;
    // estado e pendência que a 1C3-07 gravou: os atuais ou, depois da 1C3-08, os últimos do histórico
    assert.equal(E1.historico_do_estado.length, FEZ08 ? 2 : 1);
    assert.match(FEZ08 ? E1.historico_do_estado[1] : E1.estado, /^em andamento: .*fechamento \(1C3-01 a 1C3-07\) concluído em 2026-12-17.*aguarda a avaliação do responsável$/);
    assert.match(E1.historico_do_estado[0], /fechamento \(1C3\) pendente$/);
    assert.equal(E1.historico_do_pendente.length, FEZ08 ? 2 : 1);
    assert.match(FEZ08 ? E1.historico_do_pendente[1] : E1.pendente, /^Avaliação do responsável sobre o relatório consolidado/);
    assert.equal(REG.pendencias.length, 3);
    assert.deepEqual(REG.pendencias_situacao.itens.map((x) => x.pendencia), REG.pendencias);
    assert.match(REG.pendencias_situacao.itens[1].situacao, /não foi verificada e não é adotada$/);
  });

  test('1C3-08: correção final de v70 («M F.» → «M. F.», leitura de 1883), forma anterior preservada como variante e nenhum outro sermão mudado', () => {
    const ids = CAMADAS.map((c) => c.id);
    if (!ids.includes('1C3-08')) return;
    assert.equal(ids.indexOf('1C3-08'), ids.indexOf('1C3-06') + 1, 'camada 1C3-08 logo depois da 1C3-06 (a 1C3-07 não mudou o texto)');
    const R = ler('revisao-1883/correcao-final-1c3.json');
    assert.equal(R.tarefa, '1C3-08');
    assert.equal(R.ponto_de_partida, '6095ebe');
    assert.deepEqual(R.resumo, { casos: 1, vistos_na_imagem: 1, sermoes_alterados: 1, trocas: 1 });
    // a decisão: sermão e lugar, forma anterior e adotada, leitura de 1883 com a página, motivo de ter ficado fora da V13
    assert.equal(R.decisoes.length, 1);
    const d = R.decisoes[0];
    assert.deepEqual([d.id, d.sermao, d.tomo, d.bloco, d.forma_anterior, d.forma_adotada, d.pagina_1883_pdf], ['C01', 'v70', 4, '@paragrafo 1', 'M F.', 'M. F.', '123']);
    assert.match(d.decisao, /correção pontual identificada no fechamento da Etapa 1/);
    assert.deepEqual([d.texto, d.novo], ['Quelle bonté, M F., quelle', 'Quelle bonté, M. F., quelle']);
    assert.match(d.leitura_1883, /UELLE bonté, M\. F\., quelle tendresse de la/);
    assert.match(d.motivo_fora_da_v13, /OCR 1 .*não lê a linha da capitular/);
    // a forma anterior fica como variante de 1893 (sem afirmar que a edição de 1893 imprima assim: V1)
    assert.deepEqual(R.variantes_1893.map((v) => [v.sermao, v.bloco, v.forma_recebida, v.forma_adotada, v.decisao]),
      [['v70', '@paragrafo 1', 'Quelle bonté, M F., quelle', 'Quelle bonté, M. F., quelle', 'C01']]);
    assert.match(R.variantes_1893[0].origem_da_forma_recebida, /não se afirma que ela imprima assim/);
    // a troca: um ponto, no lugar registrado, no começo do § 1 de v70; o texto de agora é o da 1C3-06 com só esse ponto
    assert.equal(R.itens.length, 1);
    const it = R.itens[0];
    assert.deepEqual([it.id, it.codigo, it.decisao, it.antes, it.depois, it.posicao_antes, it.posicao_depois], ['v70-c001', 'v70', 'C01', '', '.', 1113, 1113]);
    const antes = textoDepoisDe('v70', '1C3-06'), agora = texto('v70');
    assert.equal(agora, antes.slice(0, 1113) + '.' + antes.slice(1113));
    assert.equal(agora.slice(1113 - 'Quelle bonté, M'.length, 1113 + '. F.,'.length), 'Quelle bonté, M. F.,');
    assert.match(agora, /^@paragrafo 1\nQuelle bonté, M\. F\., quelle tendresse de la part de notre Dieu/m);
    assert.match(antes, /^@paragrafo 1\nQuelle bonté, M F\., quelle tendresse de la part de notre Dieu/m);
    for (const rx of [/^@paragrafo \d+$/gm, /^@.*$/gm, /\[\^\d+\]/g, /[()]/g]) assert.deepEqual(agora.match(rx), antes.match(rx), `v70: ${rx}`);
    // nenhum outro sermão muda; «M F.» não fica em nenhum
    for (const s of CAT) if (s.codigo !== 'v70') assert.equal(textoDepoisDe(s.codigo, '1C3-08'), textoDepoisDe(s.codigo, '1C3-06'), `${s.codigo}: mudou na 1C3-08`);
    assert.deepEqual(CAT.filter((s) => / M F\./.test(texto(s.codigo))).map((s) => s.codigo), []);
    // catálogo: v70 cita o registro da correção
    assert.ok(CAT.find((s) => s.codigo === 'v70').revisao_1883.registros.includes('revisao-1883/correcao-final-1c3.json'));
    // consolidado: v70 passa às corrigidas no fechamento; as outras divergências não cobertas ficam, no texto, como estavam
    const C = ler('revisao-1883/etapa1-consolidado.json');
    const DN = C.divergencias_nao_cobertas;
    assert.deepEqual(DN.casos.map((x) => [x.sermao, x.texto]), [['v74', 'malheur à moi 1 ” Le pape'], ['v02', 'plaisirs ; Il fait'], ['v06', 'le Sauveur : “ Voulez-vous'], ['v74', 'déchirants ? Hélas !']]);
    for (const x of DN.casos) assert.ok(texto(x.sermao).includes(x.texto) && textoDepoisDe(x.sermao, '1C3-06').includes(x.texto), `${x.sermao}: «${x.texto}»`);
    assert.deepEqual(DN.corrigidas_no_fechamento.map((x) => [x.sermao, x.forma_anterior, x.texto, x.tarefa, x.registro]),
      [['v70', 'Quelle bonté, M F., quelle', 'Quelle bonté, M. F., quelle', '1C3-08', 'revisao-1883/correcao-final-1c3.json']]);
    assert.ok(!DN.casos.some((x) => x.sermao === 'v70'));
    assert.deepEqual(DN.listas.map((x) => x.tarefa), ['1C3-04', '1C3-03']);
    // impressões digitais: a do fechamento é a do texto logo depois da 1C3-08 (o dos arquivos, desfeitas as correções
    // posteriores ao encerramento, como a 2-19); da 1C3-07 para cá, só v70 mudou
    const sha = (x) => crypto.createHash('sha256').update(x, 'utf8').digest('hex');
    assert.equal(C.sermoes_no_fechamento.camada, '1C3-08');
    assert.equal(C.sermoes_na_1C3_07.camada, '1C3-06');
    for (const s of CAT) assert.equal(sha(textoDepoisDe(s.codigo, '1C3-08')), C.sermoes_no_fechamento.sha256[s.codigo], `${s.codigo}: texto do fechamento`);
    assert.deepEqual(CAT.map((s) => s.codigo).filter((c) => C.sermoes_no_fechamento.sha256[c] !== C.sermoes_na_1C3_07.sha256[c]), ['v70']);
    assert.deepEqual(C.tarefas_1C3['1C3-08'].registro, 'revisao-1883/correcao-final-1c3.json');
    assert.deepEqual(C.atualizacoes.map((a) => a.tarefa), ['1C3-08']);
    // números que a correção não muda
    assert.equal(C.corpus.palavras, 547554);
    assert.equal(C.corpus.paragrafos, 1813);
    assert.equal(C.corpus.notas, 1252);
    // medida do tomo 4: contagens iguais; v70-001 com o texto corrigido e a explicação nova, a da 1C2-13 guardada no item
    const F = ler('revisao-1883/medida-tomo4-final.json');
    const M0 = ler('revisao-1883/medida-tomo4.json');
    assert.equal(F.agora.diferencas, 580);
    const v70i = F.itens.find((i) => i.item_antes === 'v70-001');
    assert.equal(v70i.texto_de_trabalho, 'Quelle bonté, M. F., quelle tendresse de la');
    assert.equal(v70i.classe, 'conferida_na_imagem');
    assert.match(v70i.explicacao, /corrigido para «M\. F\.» na 1C3-08 \(correcao-final-1c3\.json, C01\)/);
    assert.equal(v70i.explicacao_na_1C2_13, M0.itens.find((i) => i.id === 'v70-001').explicacao);
    assert.match(v70i.explicacao_na_1C2_13, /o texto tem «M F\.» onde 1883 imprime «M\. F\.»/);
    assert.deepEqual(F.atualizacoes.map((a) => a.tarefa), ['1C3-08']);
    // relatório: v70 fora da tabela das não cobertas, numa subseção própria (corrigida no fechamento), com a forma anterior
    const rel = fs.readFileSync(path.join(V, 'revisao-1883', 'RELATORIO-ETAPA1.md'), 'utf8');
    const s11 = rel.slice(rel.indexOf('## 11. Divergências que nenhuma decisão cobre'), rel.indexOf('## 12.'));
    const [naoCobertas, corrigida] = s11.split('### Divergência identificada e corrigida no fechamento (v70)');
    assert.ok(corrigida, 'subseção da correção de v70');
    assert.ok(!/v70|M F\./.test(naoCobertas), 'v70 fora das divergências não cobertas');
    for (const x of DN.casos) assert.ok(naoCobertas.includes(`«${x.texto}»`), `${x.sermao}: «${x.texto}» continua na seção 11`);
    assert.ok(corrigida.includes('| «Quelle bonté, M F., quelle» | «Quelle bonté, M. F., quelle» |'));
    assert.ok(corrigida.includes('p. 123 do PDF do tomo 4') && corrigida.includes('`revisao-1883/correcao-final-1c3.json` («variantes_1893»)'));
    assert.ok(rel.includes('| 1C3-08 |') && rel.includes('**Nada foi publicado; o `main` não foi alterado.**'));
    // registro editorial: tarefa e andamento da 1C3-08; Etapa 1 aprovada e concluída; estados anteriores guardados; nada publicado
    const C3 = REG.etapas.etapa_1.subetapas['1C3'];
    assert.deepEqual(C3.tarefas.tarefas.map((x) => x.id), Array.from({ length: 8 }, (_, i) => `1C3-0${i + 1}`));
    const and = C3.tarefas.andamento.find((a) => a.tarefa === '1C3-08');
    assert.equal(and.ponto_de_partida, '6095ebe');
    assert.equal(and.registro, 'revisao-1883/correcao-final-1c3.json');
    assert.deepEqual([and.decisao.sermao, and.decisao.forma_anterior, and.decisao.forma_adotada, and.decisao.pagina_1883_pdf], ['v70', 'Quelle bonté, M F., quelle', 'Quelle bonté, M. F., quelle', '123 (tomo 4)']);
    assert.match(and.decisao.motivo_fora_da_v13, /não leu a linha da capitular/);
    assert.equal(and.resultado.sermoes_alterados, 1);
    // a exceção que a 1C3-07 registrou fica como foi escrita
    assert.match(C3.tarefas.andamento.find((a) => a.tarefa === '1C3-07').excecoes_para_o_relatorio[0], /^v70 «Quelle bonté, M F\., quelle»/);
    assert.match(C3.estado, /^concluída: .*1C3-08 \(correção de v70\) concluída em 2026-12-19$/);
    const E1 = REG.etapas.etapa_1;
    assert.equal(E1.aprovacao.data, '2026-12-19');
    assert.match(E1.aprovacao.condicao_cumprida_em, /^1C3-08/);
    assert.match(E1.aprovacao.publicacao, /não autoriza merge em main, publicação, deploy/);
    assert.match(E1.estado, /^concluída: .*aprovada pelo responsável em 2026-12-19.*1C3-08.*; nada publicado$/);
    assert.match(E1.pendente, /^Nenhuma intervenção pendente na Etapa 1\. .*merge em main, publicação e revisão humana do site/);
    // a decisão da 1C3-08 no histórico (a última entrada de 19/12/2026; entradas posteriores podem vir depois)
    const H = REG.historico.filter((h) => h.data === '2026-12-19').at(-1);
    assert.ok(H, 'decisão de 19/12/2026 no histórico');
    assert.match(H.decisao, /v70 «M F\.» → «M\. F\.»/);
    assert.match(REG.pendencias_situacao.itens[2].situacao, /correção de v70 feita na 1C3-08$/);
    assert.match(REG.pendencias_situacao.historico[0].situacao_do_item_3, /aguarda a avaliação do responsável$/);
    // a V13 não foi reaberta: nenhum registro da V13 cita a 1C3-08
    for (const n of [1, 2, 3, 4]) {
      for (const f of [`pontuacao-tomo${n}.json`, `pontuacao-aplicacao-tomo${n}.json`]) assert.ok(!fs.readFileSync(path.join(V, 'revisao-1883', f), 'utf8').includes('1C3-08'), f);
    }
    // nem os critérios V1 a V24: nenhum foi mudado pela 1C3-08
    assert.deepEqual(REG.decisoes.map((x) => x.id), Array.from({ length: 24 }, (_, i) => `V${i + 1}`));
    for (const x of REG.decisoes) assert.ok(!JSON.stringify(x).includes('1C3-08'), `${x.id}: citada na 1C3-08`);
  });

  test('2-19: correção do francês de v04, §22 («!OO jours» → «100 jours», leitura de 1883), depois do encerramento da Etapa 1, com a forma anterior como variante', () => {
    const ids = CAMADAS.map((c) => c.id);
    if (!ids.includes('2-19')) return;
    assert.equal(ids.indexOf('2-19'), ids.indexOf('1C3-08') + 1, 'camada 2-19 logo depois da 1C3-08');
    const R = ler('revisao-1883/correcao-pos-etapa1.json');
    assert.equal(R.tarefa, '2-19');
    assert.equal(R.ponto_de_partida, '56ee9ef');
    assert.match(R.autorizacao, /«Corrigir para 100» \(responsável, 23\/12\/2026\)/);
    assert.deepEqual(R.resumo, { casos: 1, vistos_na_imagem: 1, sermoes_alterados: 1, trocas: 1 });
    const d = R.decisoes[0];
    assert.equal(R.decisoes.length, 1);
    assert.deepEqual([d.id, d.sermao, d.tomo, d.bloco, d.forma_anterior, d.forma_adotada, d.pagina_1883_pdf, d.leitura_1883],
      ['C01', 'v04', 1, '@paragrafo 22', '!OO', '100', '102', '100 jours']);
    assert.match(d.motivo_fora_da_etapa1, /G-19 e R-v04-29 da tarefa 2-18/);
    assert.deepEqual(R.variantes_1893.map((v) => [v.sermao, v.bloco, v.forma_recebida, v.forma_adotada, v.decisao]),
      [['v04', '@paragrafo 22', 'il y a !OO jours', 'il y a 100 jours', 'C01']]);
    assert.match(R.variantes_1893[0].origem_da_forma_recebida, /não se afirma que ela imprima assim/);
    // a troca: só o número, no § 22 de v04; o texto de agora é o da 1C3-08 com só essa troca
    assert.equal(R.itens.length, 1);
    const it = R.itens[0];
    assert.deepEqual([it.id, it.codigo, it.decisao, it.antes, it.depois], ['v04-c001', 'v04', 'C01', '!OO', '100']);
    const antes = textoDepoisDe('v04', '1C3-08'), agora = texto('v04');
    assert.equal(agora, antes.slice(0, it.posicao_antes) + '100' + antes.slice(it.posicao_antes + 3));
    assert.ok(antes.includes('de la sainte Vierge, il y a !OO jours[^7], ainsi'));
    assert.ok(agora.includes('de la sainte Vierge, il y a 100 jours[^7], ainsi'));
    assert.ok(agora.includes('il y a 200 jours d’indulgences[^6]'), '«200 jours» confirmado na imagem fica');
    for (const rx of [/^@.*$/gm, /\[\^\d+\]/g, /[()]/g]) assert.deepEqual(agora.match(rx), antes.match(rx), `v04: ${rx}`);
    // nenhum outro sermão muda; «!OO» não fica em nenhum
    for (const s of CAT) if (s.codigo !== 'v04') assert.equal(textoDepoisDe(s.codigo, '2-19'), textoDepoisDe(s.codigo, '1C3-08'), `${s.codigo}: mudou na 2-19`);
    assert.deepEqual(CAT.filter((s) => texto(s.codigo).includes('!OO')).map((s) => s.codigo), []);
    // catálogo: v04 cita o registro e conta as palavras do texto corrigido; o registro guarda a contagem de antes
    const c4 = CAT.find((s) => s.codigo === 'v04');
    assert.ok(c4.revisao_1883.registros.includes('revisao-1883/correcao-pos-etapa1.json'));
    assert.equal(c4.palavras, R.palavras.v04.depois);
    assert.deepEqual(Object.keys(R.palavras), ['v04']);
    // a Etapa 1 não é reaberta: o consolidado e as decisões V1 a V24 ficam como no encerramento
    const C = ler('revisao-1883/etapa1-consolidado.json');
    assert.equal(C.sermoes_no_fechamento.camada, '1C3-08');
    assert.ok(!C.camadas_posteriores_a_V13.some((c) => c.id === '2-19') && !C.atualizacoes.some((a) => a.tarefa === '2-19'));
    assert.deepEqual(REG.decisoes.map((x) => x.id), Array.from({ length: 24 }, (_, i) => `V${i + 1}`));
    const rel = fs.readFileSync(path.join(V, 'revisao-1883', 'RELATORIO-ETAPA1.md'), 'utf8');
    assert.ok(rel.includes('## 15. Correção depois do encerramento (tarefa 2-19)'));
    // registro editorial: a tarefa 2-19 na Etapa 2, com a autorização, e a nota na Etapa 1
    const t = REG.etapas.etapa_2.tarefas.find((x) => x.id === '2-19');
    assert.ok(t, 'tarefa 2-19 no registro');
    assert.equal(t.registro, 'revisao-1883/correcao-pos-etapa1.json');
    assert.match(t.autorizacao, /«Corrigir para 100»/);
    assert.ok(REG.etapas.etapa_1.correcoes_depois_do_encerramento.some((x) => x.tarefa === '2-19'));
    // a conferência da tradução do v04 refeita sobre o francês corrigido
    const RT = ler('revisao-traducao/v04.json');
    assert.equal(RT.sha256_original, crypto.createHash('sha256').update(agora, 'utf8').digest('hex'));
    assert.ok(!('paragrafo 22: algarismos' in RT.avisos_examinados));
  });

  test('3-04: correção do hífen de v80 na epígrafe («conse-quetur» → «consequetur»), depois da publicação, no francês e na tradução', () => {
    const ids = CAMADAS.map((c) => c.id);
    if (!ids.includes('3-04')) return;
    assert.equal(ids.indexOf('3-04'), ids.indexOf('2-19') + 1, 'camada 3-04 logo depois da 2-19');
    const R = ler('revisao-1883/correcao-hifen-v80.json');
    assert.equal(R.tarefa, '3-04');
    assert.match(R.autorizacao, /^«Corrigir hífen v80» \(responsável, 23\/12\/2026\)/);
    assert.deepEqual(R.resumo, { casos: 1, vistos_na_imagem: 0, sermoes_alterados: 1, trocas: 1 });
    const d = R.decisoes[0];
    assert.deepEqual([R.decisoes.length, d.sermao, d.tomo, d.bloco, d.forma_anterior, d.forma_adotada, d.pagina_1883_pdf, d.leitura_1883],
      [1, 'v80', 4, '@epigrafe', 'conse-quetur', 'consequetur', null, null]);
    assert.match(d.evidencia, /«CONSE-\/QUETUR» \(V19/);
    assert.deepEqual(R.variantes_1893.map((v) => [v.sermao, v.forma_recebida, v.forma_adotada]), [['v80', 'misericordiam conse-quetur', 'misericordiam consequetur']]);
    // a troca: só o hífen, na epígrafe de v80; o texto de agora é o da 2-19 com só essa troca
    const it = R.itens[0], antes = textoDepoisDe('v80', '2-19'), agora = texto('v80');
    assert.deepEqual([R.itens.length, it.codigo, it.antes, it.depois], [1, 'v80', '-', '']);
    assert.equal(agora, antes.slice(0, it.posicao_antes) + antes.slice(it.posicao_antes + 1));
    assert.ok(antes.includes('misericordiam conse-quetur.') && agora.includes('@epigrafe\nQui ascondit scelera sua, non dirigetur : qui autem confessus fuerit et reliquerit ea, misericordiam consequetur.\n'));
    for (const s of CAT) if (s.codigo !== 'v80') assert.equal(texto(s.codigo), textoDepoisDe(s.codigo, '2-19'), `${s.codigo}: mudou na 3-04`);
    assert.deepEqual(CAT.filter((s) => texto(s.codigo).includes('conse-quetur')).map((s) => s.codigo), []);
    // os outros hífens mantidos de v80 (1C3-04) continuam
    for (const h of ['res-sentent', 'ou-vriront', 'com-pris']) assert.ok(agora.includes(h), h);
    assert.deepEqual(CAT.find((s) => s.codigo === 'v80').correcoes_posteriores, ['revisao-1883/correcao-hifen-v80.json']);
    // a tradução: a mesma troca no latim; a conferência refeita sobre os dois textos
    const pt = fs.readFileSync(path.join(V, 'portugues', 'v80.txt'), 'utf8');
    assert.ok(pt.includes('misericordiam consequetur.') && !pt.includes('conse-quetur') && pt.includes('Qui ascondit'));
    const RT = ler('revisao-traducao/v80.json');
    assert.equal(RT.sha256_original, crypto.createHash('sha256').update(agora, 'utf8').digest('hex'));
    assert.equal(RT.sha256_traducao, crypto.createHash('sha256').update(pt, 'utf8').digest('hex'));
    // a Etapa 1 não é reaberta; registro, relatório e decisão V19 com a nota
    assert.deepEqual(REG.decisoes.map((x) => x.id), Array.from({ length: 24 }, (_, i) => `V${i + 1}`));
    assert.equal(REG.decisoes.find((x) => x.id === 'V19').correcoes_posteriores[0].tarefa, '3-04');
    assert.ok(fs.readFileSync(path.join(V, 'revisao-1883', 'RELATORIO-ETAPA1.md'), 'utf8').includes('## 16. Correção depois da publicação (tarefa 3-04)'));
    assert.ok(REG.etapas.etapa_3.tarefas.some((x) => x.id === '3-04' && x.registro === 'revisao-1883/correcao-hifen-v80.json'));
    assert.ok(REG.etapas.etapa_1.correcoes_depois_do_encerramento.some((x) => x.tarefa === '3-04'));
  });
});
