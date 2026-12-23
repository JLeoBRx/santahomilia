/**
 * Catena Aurea de Santo Tomás de Aquino, piloto de Marcos (Etapas 0 e 1).
 * Confere o registro das decisões do responsável, a tabela provisória das seções (cobertura de
 * todos os versículos, na Vulgata e na numeração atual) e que nada da Catena entrou no site.
 */
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const C = path.join(RAIZ, 'dados', 'homilias', 'catena-aurea');
const ler = (p) => JSON.parse(fs.readFileSync(path.join(C, p), 'utf8'));

// Versículos por capítulo de Marcos na Vulgata Clementina (Mc 4 tem 40; Mc 8, 39; Mc 9, 49).
const VULGATA = [45, 28, 35, 40, 43, 56, 37, 39, 49, 52, 33, 44, 37, 72, 47, 20];
// Na numeração atual: Mc 4 tem 41; Mc 8, 38; Mc 9, 50.
const ATUAL = [45, 28, 35, 41, 43, 56, 37, 38, 50, 52, 33, 44, 37, 72, 47, 20];

describe('Catena Aurea, Marcos, Etapa 0', { skip: !fs.existsSync(C) }, () => {
  const R = ler('registro-editorial.json');
  const S = ler('marcos/secoes.json');

  test('as quatro decisões do piloto estão registradas como aprovadas, com a resposta do responsável', () => {
    assert.deepEqual(R.decisoes.map((d) => d.id), ['D1', 'D2', 'D3', 'D4']);
    for (const d of R.decisoes) {
      assert.equal(d.estado, 'aprovada', d.id);
      assert.match(d.aprovacao, /«Aprovar piloto Marcos»/, d.id);
    }
    assert.match(R.etapas.etapa_1.estado, /em andamento|concluída/);
    assert.match(R.etapas.etapa_1.aprovacao, /Autorizar Etapa 1/);
  });

  test('105 seções que cobrem, sem lacuna, todos os versículos de Marcos na Vulgata', () => {
    assert.equal(S.total_de_secoes, 105);
    assert.equal(S.capitulos.length, 16);
    for (const cap of S.capitulos) {
      assert.equal(cap.versiculos_vulgata, VULGATA[cap.capitulo - 1], `Mc ${cap.capitulo}`);
      let fim = 0;
      cap.secoes.forEach((s, i) => {
        assert.equal(s.secao, i + 1);
        const m = s.vulgata.match(/^Mc (\d+),(\d+)-(\d+)$/);
        assert.ok(m, s.vulgata);
        assert.equal(Number(m[1]), cap.capitulo);
        const [a, b] = [Number(m[2]), Number(m[3])];
        assert.ok(a <= b, s.vulgata);
        // começa no versículo seguinte ao fim da seção anterior, ou no mesmo, se ele foi partido
        assert.equal(a, s.versiculo_inicial_partido ? fim : fim + 1, `Mc ${cap.capitulo}, seção ${s.secao}`);
        fim = b;
      });
      assert.equal(fim, cap.versiculos_vulgata, `Mc ${cap.capitulo}: a última seção chega ao fim do capítulo`);
    }
  });

  test('a numeração atual segue as diferenças da Vulgata em Mc 4,40 e Mc 8,39–9,49', () => {
    const ref = (c, n) => S.capitulos[c - 1].secoes[n - 1].referencia_atual;
    assert.equal(ref(4, 5), 'Mc 4,35-41');
    assert.equal(ref(8, 5), 'Mc 8,34-9,1');
    assert.equal(ref(9, 1), 'Mc 9,2-8');
    assert.equal(ref(9, 6), 'Mc 9,43-50');
    assert.equal(ref(1, 7), 'Mc 1,16-20');
    // os fins de capítulo na numeração atual
    for (const cap of S.capitulos) {
      const ult = cap.secoes.at(-1).referencia_atual.match(/(\d+),(\d+)$|-(\d+)$/);
      const fimAtual = Number(ult[2] ?? ult[3]);
      const capAtual = cap.capitulo === 8 ? 9 : cap.capitulo;
      if (cap.capitulo !== 8) assert.equal(fimAtual, ATUAL[capAtual - 1], `Mc ${cap.capitulo}`);
      else assert.equal(fimAtual, 1);
    }
  });

  test('nada da Catena entrou no site nem no índice das homilias', () => {
    const indice = fs.readFileSync(path.join(RAIZ, 'dados', 'homilias', 'indice.json'), 'utf8');
    assert.doesNotMatch(indice, /catena/i);
    for (const f of fs.readdirSync(path.join(RAIZ, 'js'))) {
      assert.doesNotMatch(fs.readFileSync(path.join(RAIZ, 'js', f), 'utf8'), /catena/i, f);
    }
  });
});

describe('Catena Aurea, Marcos, Etapa 1: fontes', { skip: !fs.existsSync(path.join(C, 'marcos/fontes/fontes.json')) }, () => {
  const F = ler('marcos/fontes/fontes.json');
  const sha = (arq) => crypto.createHash('sha256').update(fs.readFileSync(arq, 'utf8'), 'utf8').digest('hex');

  test('os três OCRs do archive.org estão guardados sem mudança (sha256 conferido)', () => {
    assert.deepEqual(Object.keys(F.archive).sort(), ['parma-archive', 'turim', 'vives']);
    for (const [k, a] of Object.entries(F.archive)) {
      assert.equal(sha(path.join(C, 'marcos', a.arquivo)), a.sha256_do_arquivo, k);
      assert.match(a.origem, /^https:\/\/archive\.org\/stream\//, k);
    }
  });

  test('o OCR novo de Parma cobre as imagens 351 a 460, com a página impressa n − 16', () => {
    const ns = Object.keys(F.tesseract).map(Number).sort((a, b) => a - b);
    assert.equal(ns.length, 110);
    assert.equal(ns[0], 351);
    assert.equal(ns.at(-1), 460);
    for (const n of ns) {
      assert.equal(F.tesseract[n].pagina_impressa, n - 16, String(n));
      assert.equal(sha(path.join(C, 'marcos/fontes/parma-tesseract', `l${n}.txt`)), F.tesseract[n].sha256, String(n));
    }
  });
});
