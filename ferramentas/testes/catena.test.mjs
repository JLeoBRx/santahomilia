/**
 * Catena Aurea de Santo Tomás de Aquino, piloto de Marcos (Etapas 0 a 3).
 * Confere o registro das decisões do responsável, a tabela das seções (cobertura de
 * todos os versículos, na Vulgata e na numeração atual), o texto latino, a tradução e,
 * na Etapa 3, o índice próprio do site e o que o site mostra (em prévia até a publicação).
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
    assert.deepEqual(R.decisoes.map((d) => d.id), ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8']);
    for (const d of R.decisoes) {
      assert.equal(d.estado, 'aprovada', d.id);
      // D1 a D4 vieram da aprovação do piloto; D5 (os erros de impressão de Parma), da avaliação da Etapa 1;
      // D6 (as falhas do latim vistas na imagem), da avaliação do ciclo 2 da tradução (tarefa 1-07);
      // D7 (João depois de Marcos), da conversa depois da autorização do ciclo 5;
      // D8 (o Corpus Thomisticum só para conferir), da conversa durante o capítulo 20 de João
      const resposta = { D5: /«Podemos seguir A,/, D6: /«Aprovar os três», resposta do responsável, em 24\/12\/2026 \(UTC\), à pergunta «Aprova o ciclo 2/, D7: /«Certo, vamos manter o plano, .* E depois Joao em levantamento/, D8: /«Corpus Thomisticum -- funciona para revisão» e «.*se for para rever, não copiar deles, me parece prudente»/ };
      assert.match(d.aprovacao, resposta[d.id] || /«Aprovar piloto Marcos»/, d.id);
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

  test('a Catena fica fora do índice das homilias: tem índice próprio (D2)', () => {
    const indice = fs.readFileSync(path.join(RAIZ, 'dados', 'homilias', 'indice.json'), 'utf8');
    assert.doesNotMatch(indice, /catena/i);
    // só o módulo da Catena, a interface e o leitor de textos a conhecem
    const conhecem = fs.readdirSync(path.join(RAIZ, 'js')).filter((f) => /catena/i.test(fs.readFileSync(path.join(RAIZ, 'js', f), 'utf8')));
    assert.deepEqual(conhecem.sort(), ['app.js', 'catena.js']);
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

describe('Catena Aurea, João, Etapa 1: rubricas com a obra abreviada (1-04)', { skip: !fs.existsSync(path.join(C, 'joao/latim/jo21.txt')) }, () => {
  test('a abreviatura maiúscula com ponto antes do parêntese fica na rubrica, e S44 e S48 ficam cobertas pela ferramenta', () => {
    const arqs = fs.readdirSync(path.join(C, 'joao/latim')).filter((f) => /^jo\d\d\.txt$/.test(f));
    assert.equal(arqs.length, 22);
    for (const f of arqs) {
      const linhas = fs.readFileSync(path.join(C, 'joao/latim', f), 'utf8').split('\n');
      for (const l of linhas) assert.doesNotMatch(l, /^(Dom|Domini|Evang|Evangelist|Arian|Moral|Quaest)\.? \(/, f);
    }
    const jo05 = fs.readFileSync(path.join(C, 'joao/latim/jo05.txt'), 'utf8');
    assert.match(jo05, /^@trecho Augustinus \| de Ver\. Dom\. \(serm\. 64\)\.$/m);
    const seg = ler('joao/revisao/segmentacao.json').correcoes;
    assert.deepEqual(seg.filter((c) => c.coberta_pela_ferramenta).map((c) => c.id), ['S44', 'S48']);
    const K = ler('joao/revisao/colacao.json');
    assert.deepEqual(K.segmentacao.cobertas_pela_ferramenta, ['S44', 'S48']);
    assert.deepEqual(K.segmentacao.aplicadas, seg.filter((c) => !c.coberta_pela_ferramenta).map((c) => c.id));
  });

  test('a última palavra da seção fica nela quando o número da seção seguinte se perdeu no OCR', () => {
    const ler_jo = (n) => fs.readFileSync(path.join(C, `joao/latim/jo${n}.txt`), 'utf8');
    assert.match(ler_jo('12'), /Hoc autem dixit significans qua morte esset moriturus\.\n/);
    assert.match(ler_jo('11'), /ex tunc noctem possidebitis angustiarum\.\n/);
    assert.match(ler_jo('18'), /et calumniae eorum frustrarentur\.\n/);
  });

  test('nenhum trecho fica vazio e nenhuma rubrica leva a primeira frase do trecho', () => {
    for (let n = 0; n <= 21; n++) {
      const t = fs.readFileSync(path.join(C, `joao/latim/jo${String(n).padStart(2, '0')}.txt`), 'utf8');
      assert.doesNotMatch(t, /^@trecho [^\n]*\n\s*\n@/m, `jo${n}`);
      assert.doesNotMatch(t, /^@trecho [^\n]*\(\(/m, `jo${n}`);
    }
    const jo20 = fs.readFileSync(path.join(C, 'joao/latim/jo20.txt'), 'utf8');
    assert.match(jo20, /^@trecho Alcuinus\nDidymus graece latine geminus/m);
  });
});

describe('Catena Aurea, João, Etapa 1: tabela conferida e erros de Parma (1-04)', { skip: !fs.existsSync(path.join(C, 'joao/revisao/erros-de-parma.tsv')) }, () => {
  const S = ler('joao/secoes.json');
  const K = ler('joao/revisao/colacao.json');
  const LAT = path.join(C, 'joao/latim');
  const latim = (c) => fs.readFileSync(path.join(LAT, `jo${String(c).padStart(2, '0')}.txt`), 'utf8');

  test('a tabela foi conferida na imagem: sete seções mudaram, nas quatro passagens em que Parma parte o versículo', () => {
    assert.match(S.situacao, /conferida na imagem com o texto estabelecido na tarefa 1-04/);
    const mudadas = S.capitulos.flatMap((c) => c.secoes.filter((s) => s.conferencia_1_04).map((s) => [c.capitulo, s.secao, s.vulgata, !!s.comeca_no_meio_do_versiculo]));
    assert.deepEqual(mudadas, [
      [11, 6, 'Jo 11,33-41', false], [11, 7, 'Jo 11,41-46', true],
      [19, 3, 'Jo 19,9-12', false], [19, 4, 'Jo 19,12-16', true], [19, 5, 'Jo 19,16-18', true],
      [19, 7, 'Jo 19,23-24', false], [19, 8, 'Jo 19,24-27', true],
    ]);
    // nas sete, a numeração atual parte o versículo no mesmo lugar
    for (const c of [11, 19]) for (const s of S.capitulos[c - 1].secoes) if (s.conferencia_1_04) assert.equal(s.referencia_atual, s.vulgata);
    assert.match(latim(19), /^@secao 8 \| Vulgata Jo 19,24-27 \| atual Jo 19,24-27 \|[^\n]*\n@evangelho\nEt milites quidem haec fecerunt\./m);
  });

  test('a divisão confere com a Vulgata em todas as seções; o número de Vivès falta em 103 e só lê errado em uma', () => {
    const outros = [];
    let sem = 0;
    for (const [c, d] of Object.entries(K.divisao)) {
      for (const p of d.conferencia) {
        if (/^seção \d+: sem número correspondente em Vivès$/.test(p)) sem++;
        else outros.push(`${c}: ${p}`);
      }
    }
    assert.equal(sem, 103);
    // o OCR de Vivès lê «42.» antes do comentário de Jo 1,10; o lema, logo antes, traz «12.»
    assert.deepEqual(outros, ['1: seção 12: no começo do comentário, vives traz o número 42']);
    // «suam.», sozinho na última linha do bloco do Evangelho de Jo 7, voltou ao texto
    assert.match(latim(7), /unusquisque in domum suam\.\n/);
  });

  test('os erros de impressão de Parma (D5): ficam no texto como Parma os imprime, cada um com a leitura que a tradução segue', () => {
    const erros = fs.readFileSync(path.join(C, 'joao/revisao/erros-de-parma.tsv'), 'utf8').split('\n').filter((l) => l);
    assert.equal(erros[0], 'chave\tcapitulo\tpagina\tgrau\tparma\ta_traducao_le\tcontexto\tnota_da_decisao\tobservacao');
    const linhas = erros.slice(1).map((l) => l.split('\t'));
    assert.equal(linhas.length, 227);
    const dec = new Map(fs.readFileSync(path.join(C, 'joao/revisao/decisoes.tsv'), 'utf8').split('\n')
      .filter((l) => l && !l.startsWith('#')).slice(1).map((l) => l.split('\t')).map((c) => [c[0], c[3]]));
    const so = (t) => t.replace(/\s+/g, ' ');
    for (const c of linhas) {
      assert.equal(c.length, 9, c[0]);
      assert.equal(c[3], 'certo', c[0]);
      assert.equal(c[7], dec.get(c[0]), `${c[0]}: a nota é a da decisão`);
      assert.ok(c[5] && c[5] !== c[4], `${c[0]}: falta a leitura que a tradução segue`);
      assert.equal(Number(c[2]), Number(c[0].slice(1, 4)) - 12, c[0]);
      assert.ok(so(latim(Number(c[1]))).includes(so(c[4])), `${c[0]}: «${c[4]}» não está em jo${c[1]}`);
    }
    // toda decisão anotada com «a leitura é» entra na tabela, salvo as que já põem no texto a leitura certa
    const fora = [...dec].filter(([k, n]) => /a leitura é/.test(n || '') && !linhas.some((c) => c[0] === k)).map(([k]) => k).sort();
    assert.deepEqual(fora, ['l402:782:3485', 'l405:203:3731', 'l447:1267:822']);
    // as omissões e repetições de Parma, com a leitura escrita à mão
    assert.equal(linhas.filter((c) => /^(omissão|repetição)/.test(c[8])).length, 10);
  });

  test('a conferência com o Corpus Thomisticum fica no projeto só como programa: as páginas e a saída ficam fora (D8)', () => {
    const prog = fs.readFileSync(path.join(RAIZ, 'ferramentas/homilias/catena/conferir_corpus.py'), 'utf8');
    assert.match(prog, /SAIDA = os\.path\.join\(L\.CACHE, 'corpus-saida'\)/);
    assert.match(prog, /não podem ficar dentro do projeto \(D8\)/);
    const achadas = [];
    const andar = (d) => {
      for (const e of fs.readdirSync(d, { withFileTypes: true })) {
        const p = path.join(d, e.name);
        if (e.isDirectory()) andar(p);
        else if (/^c(jo|mt|lc|mc)\d\d[a-z]?\.html$/.test(e.name) || /^ct\d\d\.json$/.test(e.name)) achadas.push(p);
      }
    };
    for (const d of ['dados', 'ferramentas']) andar(path.join(RAIZ, d));
    assert.deepEqual(achadas, []);
  });
});

describe('Catena Aurea, João, Etapa 1: colação e divisão (1-02)', { skip: !fs.existsSync(path.join(C, 'joao/revisao/colacao.json')) }, () => {
  const S = ler('joao/secoes.json');
  const P = ler('joao/revisao/secoes-provisorias-etapa0.json');
  const K = ler('joao/revisao/colacao.json');
  const D = ler('joao/revisao/duvidas.json');

  test('a tabela revista tem as seções que o bloco do Evangelho e o comentário de Parma numeram', () => {
    assert.match(S.situacao, /^revista na Etapa 1 \(tarefa 1-02\)/);
    assert.deepEqual(S.capitulos.map((c) => c.secoes.length),
      [27, 6, 11, 11, 10, 11, 8, 14, 5, 7, 9, 7, 7, 8, 7, 6, 6, 11, 11, 4, 6]);
    assert.equal(S.total_de_secoes_achadas, 192);
    // os capítulos sem mudança ficam como na tabela provisória
    // (o capítulo 19, sem mudança na 1-02, mudou na conferência da 1-04, com o campo conferencia_1_04)
    for (const c of [1, 9, 13]) assert.deepEqual(S.capitulos[c - 1].secoes, P.capitulos[c - 1].secoes);
  });

  test('a divisão achou o prefácio e os 21 capítulos, e cada dúvida tem lugar na imagem de Parma', () => {
    assert.deepEqual(Object.keys(K.divisao).map(Number).sort((a, b) => a - b), Array.from({ length: 22 }, (_, i) => i));
    assert.equal(K.duvidas_pendentes, D.length);
    for (const d of D) {
      assert.match(d.chave, /^l\d{3}:\d+:\d+$/);
      const img = Number(d.chave.slice(1, 4));
      assert.ok(img >= 269 && img <= 476, d.chave);
      assert.ok(d.leituras['parma-tesseract'] !== undefined, d.chave);
    }
  });

  test('os erros de OCR que os dois programas repetem não passam sem ir à imagem', () => {
    // a ferramenta abre dúvida nos dois casos; com os 21 capítulos conferidos na 1-03, as dúvidas já têm decisão na imagem
    const fonte = fs.readFileSync(path.join(RAIZ, 'ferramentas/homilias/catena/colacao_marcos.py'), 'utf8');
    assert.ok(fonte.includes("'a uma troca de OCR de palavra conhecida'"));
    assert.ok(fonte.includes("'palavra fora do léxico sem duas leituras iguais'"));
    // «sieut» (por «sicut»), que o OCR de Vivès também lê assim (capítulo 21), e «educalionem» (por «educationem»,
    // capítulo 1): a dúvida fica pendente ou já tem a decisão tomada na imagem
    const dec = new Map(fs.readFileSync(path.join(C, 'joao/revisao/decisoes.tsv'), 'utf8').split('\n')
      .filter(Boolean).map((l) => l.split('\t')).map(([k, v, b]) => [k, { v, b }]));
    for (const [k, v] of [['l474:386:3597', '=sicut'], ['l476:2522:2978', '=sicut'], ['l271:1217:319', 'educationem']]) {
      assert.ok(D.some((d) => d.chave === k) || (dec.get(k)?.v === v && dec.get(k)?.b === 'imagem'), k);
    }
  });
});

describe('Catena Aurea, João, Etapa 1: fontes', { skip: !fs.existsSync(path.join(C, 'joao/fontes/fontes.json')) }, () => {
  const F = ler('joao/fontes/fontes.json');
  const sha = (arq) => crypto.createHash('sha256').update(fs.readFileSync(arq, 'utf8'), 'utf8').digest('hex');

  test('os OCRs de Parma (tomo 12) e de Vivès (tomo 17) estão guardados sem mudança (sha256 conferido)', () => {
    assert.deepEqual(Object.keys(F.archive).sort(), ['parma-archive', 'vives']);
    assert.equal(F.archive['parma-archive'].identificador, 'sanctithomaeaqui12thom');
    assert.equal(F.archive.vives.identificador, 'doctorisangelici17thom');
    for (const [k, a] of Object.entries(F.archive)) {
      assert.equal(sha(path.join(C, 'joao', a.arquivo)), a.sha256_do_arquivo, k);
      assert.match(a.origem, /^https:\/\/archive\.org\/stream\//, k);
    }
  });

  test('o OCR novo de Parma cobre as imagens 268 a 479, com a página impressa n − 12', () => {
    const ns = Object.keys(F.tesseract).map(Number).sort((a, b) => a - b);
    assert.equal(ns.length, 212);
    assert.equal(ns[0], 268);
    assert.equal(ns.at(-1), 479);
    for (const n of ns) {
      assert.equal(F.tesseract[n].pagina_impressa, n - 12, String(n));
      assert.equal(sha(path.join(C, 'joao/fontes/parma-tesseract', `l${n}.txt`)), F.tesseract[n].sha256, String(n));
    }
  });

  test('a Vulgata de João e a Vulgata inteira ficam só no cache e não entram no texto da Catena', () => {
    for (const k of ['vulgata', 'vulgata_inteira']) {
      assert.match(F[k].guardada, /só no cache/, k);
      assert.match(F[k].uso, /não entra no texto da Catena/, k);
      assert.match(F[k].sha256, /^[0-9a-f]{64}$/, k);
    }
    assert.equal(F.vulgata_inteira.livros.split(' ').length, 73);
  });
});

describe('Catena Aurea, Marcos, Etapa 1: texto latino', { skip: !fs.existsSync(path.join(C, 'marcos/latim')) }, () => {
  const LAT = path.join(C, 'marcos/latim');
  const caps = fs.readdirSync(LAT).filter((a) => /^mc\d\d\.txt$/.test(a)).map((a) => Number(a.slice(2, 4)));
  const tabela = ler('marcos/secoes.json').capitulos;
  const duvidas = ler('marcos/revisao/duvidas.json');
  const colacao = ler('marcos/revisao/colacao.json');
  const linhas = fs.readFileSync(path.join(C, 'marcos/revisao/decisoes.tsv'), 'utf8').split('\n')
    .filter((l) => l && !l.startsWith('#') && !l.startsWith('chave\t'));

  test('as decisões têm chave de palavra, leitura e base, sem chave repetida, e todas acharam a palavra', () => {
    const chaves = new Set();
    for (const l of linhas) {
      const c = l.split('\t');
      assert.equal(c.length, 4, l);
      assert.match(c[0], /^l\d{3}:\d+:\d+$/, l);
      assert.ok(c[1] && c[2], l);
      assert.ok(!chaves.has(c[0]), `chave repetida: ${c[0]}`);
      chaves.add(c[0]);
    }
    assert.equal(colacao.decisoes.registradas, linhas.length);
    assert.deepEqual(colacao.decisoes.sem_lugar, []);
  });

  test('a divisão em seções confere: começo e fim do Evangelho pela Vulgata e números de Vivès e Turim', () => {
    // a única exceção conhecida: a seção 4 do capítulo 3 não tem número em Vivès nem em Turim
    for (const [c, d] of Object.entries(colacao.divisao)) {
      assert.deepEqual(d.conferencia, c === '3' ? ['seção 4: sem número correspondente em Vivès ou Turim'] : [], `capítulo ${c}`);
    }
  });

  test('os erros de impressão de Parma (D5): ficam no texto como Parma os imprime, cada um com a leitura que a tradução segue', () => {
    const erros = fs.readFileSync(path.join(C, 'marcos/revisao/erros-de-parma.tsv'), 'utf8').split('\n').filter((l) => l);
    assert.equal(erros[0], 'chave\tcapitulo\tpagina\tgrau\tparma\ta_traducao_le\tcontexto\tnota_da_decisao\tobservacao');
    const linhasErro = erros.slice(1).map((l) => l.split('\t'));
    assert.equal(linhasErro.length, 162);
    assert.equal(linhasErro.filter((c) => c[3] === 'certo').length, 137);
    assert.equal(linhasErro.filter((c) => c[3] === 'provável').length, 25);
    // as mesmas palavras que as decisões anotam como erro de impressão de Parma, com a mesma nota
    const notas = new Map(linhas.map((l) => l.split('\t')).filter((c) => /erro de impressão de Parma/.test(c[3])).map((c) => [c[0], c[3]]));
    assert.deepEqual(linhasErro.map((c) => c[0]).sort(), [...notas.keys()].sort());
    for (const c of linhasErro) {
      assert.equal(c.length, 9, c[0]);
      assert.equal(c[7], notas.get(c[0]), c[0]);
      assert.ok(c[5], `${c[0]}: falta a leitura que a tradução segue`);
      // a forma de Parma está no texto do capítulo
      const txt = fs.readFileSync(path.join(LAT, `mc${c[1].padStart(2, '0')}.txt`), 'utf8');
      assert.ok(txt.includes(c[4]), `${c[0]}: «${c[4]}» não está em mc${c[1]}`);
    }
  });

  test('as correções da divisão em trechos (tarefa 1-05) estão todas no texto, e nenhuma atribuição ficou no meio de um bloco', () => {
    const seg = ler('marcos/revisao/segmentacao.json');
    assert.equal(seg.correcoes.length, 26);
    assert.deepEqual(colacao.segmentacao.aplicadas, seg.correcoes.map((c) => c.id));
    for (const c of seg.correcoes) {
      const txt = fs.readFileSync(path.join(LAT, `mc${String(c.capitulo).padStart(2, '0')}.txt`), 'utf8');
      assert.ok(txt.includes(c.depois), c.id);
      assert.ok(!txt.includes(c.antes), c.id);
      assert.ok(c.evidencia && /Vivès|Turim|archive|Parma/.test(c.evidencia), c.id);
    }
    const autores = 'Alcuinus|Ambrosius|Anselmus|Athanasius|Augustinus|Basilius|Beda|Chrysologus|Chrysostomus|Cyprianus|Cyrillus|Damascenus|Didymus|Dionysius|Eusebius|Gelasius|Glossa|Gregorius|Haymo|Hieronymus|Hilarius|Isidorus|Leo|Origenes|Rabanus|Remigius|Severianus|Theophylactus|Titus|Victor';
    const meio = new RegExp(`[^.!?:»] (${autores})(?: \\(|\\. [A-Z])`);
    for (const n of caps) {
      const txt = fs.readFileSync(path.join(LAT, `mc${String(n).padStart(2, '0')}.txt`), 'utf8');
      for (const b of txt.split(/\n(?=@)/)) {
        const [cab, ...resto] = b.split('\n');
        const corpo = resto.join(' ');
        if (/^@(trecho|ligacao)/.test(cab)) {
          assert.doesNotMatch(corpo, meio, `capítulo ${n}: atribuição no meio de «${cab}»: ${corpo.slice(0, 80)}`);
          assert.doesNotMatch(corpo, /^\s*[a-z][^ ]* ?[^ ]*\)/, `capítulo ${n}: indicação no texto de «${cab}»`);
        }
        // ligação que começa por minúscula só com «sequitur»
        if (/^@ligacao/.test(cab)) assert.match(corpo.trim(), /^(?:[A-Z«]|sequitur)/, `capítulo ${n}: ligação «${corpo.slice(0, 40)}»`);
      }
    }
  });

  test('as palavras repostas (tarefas 1-06 e 1-07 e revisões dos ciclos da tradução) estão todas no texto, cada uma vista na imagem de Parma', () => {
    const rep = ler('marcos/revisao/palavras-repostas.json');
    assert.equal(rep.correcoes.length, 27);
    assert.deepEqual(colacao.palavras_repostas.aplicadas, rep.correcoes.map((c) => c.id));
    for (const c of rep.correcoes) {
      const txt = fs.readFileSync(path.join(LAT, `mc${String(c.capitulo).padStart(2, '0')}.txt`), 'utf8');
      assert.equal(txt.split(c.depois).length - 1, 1, c.id);
      assert.ok(!txt.includes(c.antes), c.id);
      // só se acrescenta: o «antes» é o «depois» sem a palavra reposta
      const a = c.antes.split(' '), d = c.depois.split(' ');
      assert.ok(d.length > a.length && a.every((w) => d.includes(w) || d.some((x) => x.startsWith(w))), c.id);
      assert.match(c.evidencia, /^Parma, p\. \d+ \(imagem \d+ do archive\.org\), vista na imagem/, c.id);
      assert.match(c.evidencia, /Vivès|Turim/, c.id);
    }
  });

  for (const n of caps) {
    const txt = fs.readFileSync(path.join(LAT, `mc${String(n).padStart(2, '0')}.txt`), 'utf8');
    test(`capítulo ${n}: estrutura, sem notas dos editores e sem dúvida pendente`, () => {
      assert.match(txt, new RegExp(`^@capitulo ${n} \\| Parma p\\. \\d+`));
      if (n === 0) {
        assert.match(txt, /^@parte Epistola dedicatoria \| Parma p\. 335$/m);
        assert.match(txt, /^@parte Praefatio \| Parma p\. 336–337$/m);
        assert.match(txt, /^@epigrafe$/m);
      } else {
        const secoes = [...txt.matchAll(/^@secao (\d+) \| Vulgata (Mc [\d,-]+) \|/gm)];
        const tab = tabela.find((c) => c.capitulo === n).secoes;
        assert.deepEqual(secoes.map((m) => Number(m[1])), tab.map((s) => s.secao));
        assert.deepEqual(secoes.map((m) => m[2]), tab.map((s) => s.vulgata));
        assert.equal((txt.match(/^@evangelho$/gm) || []).length, tab.length);
        // as páginas do Evangelho (no começo do capítulo) e as do comentário de cada seção
        assert.equal((txt.match(/^@secao \d+ \| [^\n]* \| Parma p\. [\d–]+ \(Evangelho\), p\. [\d–]+ \(comentário\)$/gm) || []).length, tab.length);
      }
      assert.ok((txt.match(/^@trecho /gm) || []).length > 0);
      // todo trecho tem texto, e «Petrus» sozinho não é autor (é o começo do texto de outro trecho)
      assert.doesNotMatch(txt, /^@trecho [^\n]*\n(\s*\n)*@/m);
      assert.doesNotMatch(txt, /^@trecho Petrus\s*$/m);
      // nenhuma linha de texto começa por sinal (o ponto do nome do autor ou um resíduo que caiu no texto)
      assert.doesNotMatch(txt, /^[.,;:)?!»]/m);
      assert.doesNotMatch(txt, /Nicolai|\bAl\. |Ex edit|Opera omnia/);
      assert.deepEqual(duvidas.filter((d) => d.capitulo === n).map((d) => d.chave), []);
    });
  }
});

describe('Catena Aurea, Marcos, Etapa 2 (tradução)', { skip: !fs.existsSync(path.join(C, 'marcos', 'portugues')) }, () => {
  const M = path.join(C, 'marcos');
  const R = ler('registro-editorial.json');
  const sha = (t) => crypto.createHash('sha256').update(t, 'utf8').digest('hex');
  // D3: o nome português de cada autor, sem mudar a atribuição (TRADUCAO.md)
  const AUTORES = {
    Ambrosius: 'Ambrósio', Augustinus: 'Agostinho', Beda: 'Beda', Chrysostomus: 'Crisóstomo', Cyrillus: 'Cirilo',
    Eusebius: 'Eusébio', Glossa: 'Glosa', Gregorius: 'Gregório', 'Gregorius Nissenus': 'Gregório de Nissa',
    Hieronymus: 'Jerônimo', Hilarius: 'Hilário', 'Leo Papa': 'Leão Papa', Origenes: 'Orígenes', Remigius: 'Remígio',
    Severianus: 'Severiano', Theophylactus: 'Teofilato', Titus: 'Tito',
  };
  const blocos = (txt) => txt.split('\n').filter((l) => /^@(parte|epigrafe|secao|evangelho|trecho|ligacao)\b/.test(l));
  const autor = (l) => (l.match(/^@trecho ([^|]+?)\s*(\||$)/) || [])[1];
  const erros = fs.readFileSync(path.join(M, 'revisao', 'erros-de-parma.tsv'), 'utf8').trim().split('\n');
  const cab = erros[0].split('\t');
  const D5 = erros.slice(1).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [cab[i], v])));
  const caps = fs.readdirSync(path.join(M, 'portugues')).filter((f) => /^mc\d\d\.txt$/.test(f)).map((f) => f.slice(0, 4));

  test('a Etapa 2 está registrada como autorizada pelo responsável, com o piloto aprovado e a oficina do tradutor montada', () => {
    const e = R.etapas.etapa_2;
    assert.equal(e.estado, 'concluída e aprovada pelo responsável');
    assert.match(e.aprovacao, /«Autorizar Etapa 2», resposta do responsável/);
    assert.equal(e.plano, 'marcos/TRADUCAO.md');
    assert.deepEqual(e.tarefas.map((t) => t.id), ['2-01', '2-02', '2-03', '2-04']);
    assert.match(e.tarefas[3].autorizacao, /«Autorizar fecho Etapa 2», resposta do responsável/);
    assert.match(e.tarefas[3].aprovacao, /«Aprovar e autorizar», resposta do responsável/);
    assert.match(e.avaliacao_do_fecho, /«Aprovar e autorizar», resposta do responsável/);
    assert.equal(e.tarefas[0].estado, 'aprovada');
    assert.match(e.tarefas[0].aprovacao, /«Aprovar piloto Catena», resposta do responsável/);
    for (const f of ['INSTRUCOES-TRADUTOR.md', 'diario-do-tradutor.md', 'revisao.md']) assert.ok(fs.existsSync(path.join(M, 'oficina', f)), f);
    assert.ok(fs.existsSync(path.join(M, 'TRADUCAO.md')) && fs.existsSync(path.join(M, 'DIARIO-DA-TRADUCAO.md')));
  });

  test('há tradução conferida, e só dos capítulos que têm conferência gravada', () => {
    assert.ok(caps.includes('mc00'));
    assert.deepEqual(caps, fs.readdirSync(path.join(M, 'revisao-traducao')).filter((f) => /^mc\d\d\.json$/.test(f)).map((f) => f.slice(0, 4)));
  });

  for (const c of caps) {
    test(`${c}: a conferência está presa aos dois textos, e a tradução tem os mesmos blocos e os autores da tabela`, () => {
      const la = fs.readFileSync(path.join(M, 'latim', `${c}.txt`), 'utf8');
      const pt = fs.readFileSync(path.join(M, 'portugues', `${c}.txt`), 'utf8');
      const RT = JSON.parse(fs.readFileSync(path.join(M, 'revisao-traducao', `${c}.json`), 'utf8'));
      assert.equal(RT.capitulo, c);
      assert.equal(RT.sha256_original, sha(la));
      assert.equal(RT.sha256_traducao, sha(pt));
      assert.match(pt, /^@capitulo \d+ \| Parma p\. [\d–]+\n@lingua pt-BR\n@original latim\/mc\d\d\.txt/);
      assert.doesNotMatch(pt, /^@parcial/m);
      assert.doesNotMatch(pt, /[«»]/);
      const bl = blocos(la);
      const bp = blocos(pt);
      assert.equal(bp.length, bl.length);
      bl.forEach((l, i) => {
        const tipo = l.match(/^@(\w+)/)[1];
        assert.equal(bp[i].match(/^@(\w+)/)[1], tipo, `${c} bloco ${i}`);
        if (tipo === 'secao') assert.equal(bp[i], l);
        if (tipo === 'trecho') assert.equal(autor(bp[i]), AUTORES[autor(l)], `${c} bloco ${i}: ${l}`);
      });
      // todos os blocos de texto foram conferidos, e cada erro de Parma (D5) do capítulo está registrado
      assert.ok(RT.blocos_conferidos.length > 0);
      assert.equal(RT.blocos_conferidos.length, RT.medidas.length);
      const n = Number(c.slice(2));
      const d5 = D5.filter((e) => Number(e.capitulo) === n).map((e) => e.chave).sort();
      assert.deepEqual(RT.erros_de_parma.map((e) => e.chave).sort(), d5);
    });
  }

  test('fecho da Etapa 2 (2-04): as fórmulas fixas valem nos 17 textos, e cada mudança do fecho está na conferência do capítulo', () => {
    let mudancas = 0;
    for (const c of caps) {
      const txt = fs.readFileSync(path.join(M, 'portugues', `${c}.txt`), 'utf8');
      // «por isso se segue» (unde sequitur) e «Ou então,» (Vel no começo do trecho), sem as formas antigas
      assert.doesNotMatch(txt, /por isso segue-se/, c);
      assert.doesNotMatch(txt, /^Ou então (?!,)/m, c);
      const RT = JSON.parse(fs.readFileSync(path.join(M, 'revisao-traducao', `${c}.json`), 'utf8'));
      if (!RT.fecho_da_etapa_2) continue;
      assert.equal(RT.fecho_da_etapa_2.tarefa, '2-04', c);
      const ids = RT.mudancas_na_segunda_leitura.filter((m) => /^H-mc\d\d-\d\d \(revisor\): Fecho da Etapa 2 \(2-04\)/.test(m.motivo)).map((m) => m.motivo.slice(0, 9));
      assert.deepEqual(ids, RT.fecho_da_etapa_2.mudancas, c);
      for (const m of RT.mudancas_na_segunda_leitura.filter((x) => x.motivo.startsWith('H-'))) assert.ok(txt.includes(m.depois.trim()), `${c}: ${m.motivo.slice(0, 9)}`);
      mudancas += ids.length;
    }
    assert.equal(mudancas, 141);
  });

  test('cada rascunho da oficina tem especificação; completo, registra todos os erros de Parma do capítulo; o piloto de mc01 continua lá', () => {
    const RD = path.join(M, 'oficina', 'rascunhos');
    // sem rascunho pendente a pasta fica vazia, e o git não guarda pasta vazia: no clone ela não existe
    const rascunhos = fs.existsSync(RD) ? fs.readdirSync(RD).filter((x) => /^mc\d\d\.txt$/.test(x)) : [];
    for (const f of rascunhos) {
      const c = f.slice(0, 4);
      const r = fs.readFileSync(path.join(RD, f), 'utf8');
      assert.ok(!fs.existsSync(path.join(M, 'portugues', f)), `${c}: está no rascunho e na tradução conferida`);
      const E = JSON.parse(fs.readFileSync(path.join(M, 'oficina', 'especificacoes', `${c}.json`), 'utf8'));
      const d5 = D5.filter((e) => Number(e.capitulo) === Number(c.slice(2)));
      const reg = E.erros_de_parma.map((e) => e.chave);
      for (const k of reg) assert.ok(d5.some((e) => e.chave === k), `${c}: ${k} não é erro de Parma do capítulo`);
      if (!/^@parcial/m.test(r)) assert.deepEqual([...reg].sort(), d5.map((e) => e.chave).sort(), c);
      for (const e of E.erros_de_parma) assert.equal(e.le, d5.find((x) => x.chave === e.chave).a_traducao_le, `${c}: ${e.chave}`);
    }
    // as seções 1 a 4 de mc01 (piloto da 2-01, aprovado pelo responsável) continuam como foram aprovadas,
    // no rascunho ou, depois do fechamento, na tradução conferida
    const p1 = [path.join(RD, 'mc01.txt'), path.join(M, 'portugues', 'mc01.txt')].find((x) => fs.existsSync(x));
    const r1 = fs.readFileSync(p1, 'utf8');
    const E1 = JSON.parse(fs.readFileSync(path.join(M, 'oficina', 'especificacoes', 'mc01.json'), 'utf8'));
    assert.match(r1, /seções 1 a 4 na tarefa 2-01, piloto, 2026-12-24/);
    assert.deepEqual(E1.erros_de_parma.slice(0, 2).map((e) => e.le), ['nuntiaret', 'melle']);
    for (const d of E1.duvidas.filter((x) => /^secao [1-4] /.test(x.bloco))) {
      for (const t of d.traducao.split(' … ')) assert.ok(r1.includes(t), t);
    }
  });
});

describe('Catena Aurea, João, Etapa 2 (tradução)', { skip: !fs.existsSync(path.join(C, 'joao', 'portugues')) }, () => {
  const J = path.join(C, 'joao');
  const R = ler('registro-editorial.json');
  const sha = (t) => crypto.createHash('sha256').update(t, 'utf8').digest('hex');
  // D3: os nomes de Marcos e os quatro que João acrescenta (joao/TRADUCAO.md)
  const AUTORES = {
    Alcuinus: 'Alcuíno', Ambrosius: 'Ambrósio', Augustinus: 'Agostinho', Basilius: 'Basílio', Beda: 'Beda',
    Chrysostomus: 'Crisóstomo', Cyrillus: 'Cirilo', Didymus: 'Dídimo', Eusebius: 'Eusébio', Glossa: 'Glosa',
    Gregorius: 'Gregório', Haymo: 'Haimo', Hieronymus: 'Jerônimo', Hilarius: 'Hilário', Origenes: 'Orígenes',
    Theophylactus: 'Teofilato',
  };
  const blocos = (txt) => txt.split('\n').filter((l) => /^@(parte|epigrafe|secao|evangelho|trecho|ligacao)\b/.test(l));
  const autor = (l) => (l.match(/^@trecho ([^|]+?)\s*(\||$)/) || [])[1];
  const erros = fs.readFileSync(path.join(J, 'revisao', 'erros-de-parma.tsv'), 'utf8').trim().split('\n');
  const cab = erros[0].split('\t');
  const D5 = erros.slice(1).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [cab[i], v])));
  const caps = fs.readdirSync(path.join(J, 'portugues')).filter((f) => /^jo\d\d\.txt$/.test(f)).map((f) => f.slice(0, 4));

  test('a nota de tradução de Jo 1,1-2 («era», e não «estava»), pedida pelo responsável, cita o texto traduzido e fica registrada', () => {
    const e = R.joao.etapas.etapa_2;
    assert.equal(e.nota_de_traducao_jo01.texto, 'joao/TRADUCAO.md, «Nota de tradução (Jo 1,1-2)»');
    assert.match(e.nota_de_traducao_jo01.destino, /Etapa 3 de João/);
    const T = fs.readFileSync(path.join(J, 'TRADUCAO.md'), 'utf8');
    const i = T.indexOf('### Nota de tradução (Jo 1,1-2)');
    assert.ok(i > 0);
    const nota = T.slice(i, T.indexOf('\n## ', i)).split('\n').filter((l) => l.startsWith('>')).map((l) => l.replace(/^>\s?/, '')).join(' ').replace(/\s+/g, ' ');
    assert.match(nota, /^\*\*Nota de tradução\.\*\* Em Jo 1,1-2 a tradução diz «era» nas quatro frases/);
    assert.match(nota, /Não diz «estava junto de Deus»/);
    // cada citação está, letra por letra, no texto traduzido, e cada autor citado é o do trecho
    // jo01 está no rascunho até o fechamento do ciclo 1 e em portugues/ depois dele
    const PJ1 = [path.join(J, 'oficina', 'rascunhos', 'jo01.txt'), path.join(J, 'portugues', 'jo01.txt')].find((x) => fs.existsSync(x));
    const pt = fs.readFileSync(PJ1, 'utf8').replace(/\s+/g, ' ');
    for (const c of ['Mas que tem de comum o era com o fez?', 'Pois o verbo ser tem dupla significação', 'por isso também se chama substantivo.', 'De que modo, porém, põe o verbo substantivo era?']) {
      assert.ok(nota.includes(c), c);
      assert.ok(pt.includes(c), c);
    }
    for (const [a, c] of [['@trecho Crisóstomo | hom. 2 sobre João', 'Mas que tem de comum o era com o fez?'], ['@trecho Orígenes | hom. 2, sobre diversos lugares', 'Pois o verbo ser tem dupla significação'], ['@trecho Alcuíno', 'De que modo, porém, põe o verbo substantivo era?']]) {
      const bloco = fs.readFileSync(PJ1, 'utf8').split(/\n\n+/).filter((b) => b.split('\n')[0] === a && b.replace(/\s+/g, ' ').includes(c));
      assert.equal(bloco.length, 1, a);
    }
    // a limitação da primeira versão fica escrita, com a conferência que a resolveu: a nota cita o texto litúrgico da CNBB
    assert.match(T, /Limitação da primeira versão da nota \(resolvida no mesmo dia, abaixo\)/);
    assert.match(T, /Conferência do texto litúrgico \(27\/12\/2026, depois da limitação acima\)/);
    assert.match(nota, /nem segue o texto litúrgico da CNBB \(«e a Palavra estava com Deus»; «No princípio estava ela com Deus»\)/);
    assert.match(nota, /«Verbum» é «Verbo», e não «Palavra»/);
    for (const c of ['verbo humano', 'verbo interior', 'verbo que soa fora']) assert.ok(pt.includes(c), c);
    assert.match(e.nota_de_traducao_jo01.limitacao_resolvida, /«e a Palavra estava com Deus» \(v\. 1\)/);
  });

  test('a oficina de João (2-02): instruções, diário do tradutor, caderno do revisor e plano dos lotes na ordem do calendário', () => {
    const e = R.joao.etapas.etapa_2;
    assert.match(e.tarefas[1].estado, /^concluída/);
    for (const f of ['INSTRUCOES-TRADUTOR.md', 'diario-do-tradutor.md', 'revisao.md']) {
      assert.ok(fs.existsSync(path.join(J, 'oficina', f)), f);
      assert.ok(e.tarefas[1].resultado.includes(f), f);
    }
    const I = fs.readFileSync(path.join(J, 'oficina', 'INSTRUCOES-TRADUTOR.md'), 'utf8');
    // o ramo é o de João, e as testemunhas que as instruções nomeiam existem
    assert.ok(I.includes('`claude/catena-joao-etapa0`') && !I.includes('claude/catena-aurea-etapa0'));
    for (const f of ['fontes/parma-archive.txt', 'fontes/vives.txt']) assert.ok(I.includes(`\`${f}\``) && fs.existsSync(path.join(J, f)), f);
    assert.ok(I.includes('`fontes/parma-tesseract/lNNN.txt`') && fs.existsSync(path.join(J, 'fontes', 'parma-tesseract', 'l272.txt')));
    assert.match(I, /O Corpus Thomisticum é do revisor, só para conferir \(decisão\s+D8\)/);
    assert.ok(!/\bmc\d\d\b/.test(I.replace(/mc02/g, '')), 'código de Marcos nas instruções de João');
    // o plano: cada capítulo de João (jo01 a jo21) num só ciclo, e as palavras de cada ciclo conferem com o latim
    const plano = fs.readFileSync(path.join(J, 'oficina', 'revisao.md'), 'utf8').split('\n').filter((l) => /^\| \d+ \|/.test(l));
    assert.equal(plano.length, 7);
    const palavras = (t) => t.split('\n').filter((l) => !l.startsWith('@')).join(' ').split(/\s+/).filter(Boolean).length;
    const vistos = [];
    for (const l of plano) {
      const [, , caps, pal] = l.split('|').map((x) => x.trim());
      let soma = 0;
      for (const c of caps.match(/jo\d\d/g)) {
        vistos.push(c);
        const la = fs.readFileSync(path.join(J, 'latim', c + '.txt'), 'utf8');
        // jo01: só as seções 5 a 27 (as seções 1 a 4 são do piloto)
        soma += c === 'jo01' ? palavras(la.split(/\n(?=@secao )/).slice(5).join('\n')) : palavras(la);
      }
      const n = Number(pal.replace(/^cerca de /, '').replace('.', ''));
      assert.ok(Math.abs(n - soma) <= 50, `${caps}: ${n} no plano, ${soma} no latim`);
    }
    assert.deepEqual([...vistos].sort(), Array.from({ length: 21 }, (_, i) => `jo${String(i + 1).padStart(2, '0')}`));
    // a próxima tarefa nomeia um ciclo do plano, aguardando autorização ou autorizado; os ciclos anteriores têm a sua revisão
    const cad = fs.readFileSync(path.join(J, 'oficina', 'revisao.md'), 'utf8');
    const prox = cad.match(/\*\*Ciclo (\d+) \([^)]*\): (aguarda a autorização do responsável|autorizado pelo responsável em \d\d\/\d\d\/\d{4})\.\*\*/);
    assert.ok(prox, 'próxima tarefa');
    for (let k = 1; k < Number(prox[1]); k++) assert.match(cad, new RegExp('^### Revisão do ciclo ' + k + ', ', 'm'), 'revisão do ciclo ' + k);
    // o ciclo 1 foi autorizado pelo responsável
    assert.match(e.tarefas[2].ciclos[0].autorizacao, /^«Sim, pode seguir», resposta do responsável, em 27\/12\/2026/);
    // os avisos das fórmulas do começo do bloco (lição 2 do fecho de Marcos)
    const py = fs.readFileSync(path.join(RAIZ, 'ferramentas', 'homilias', 'catena', 'traducao.py'), 'utf8');
    for (const x of ["('«Vel» → «Ou então,»'", "('«Sequitur:» → «Segue-se:»'", "('«unde sequitur» → «por isso se segue»'"]) assert.ok(py.includes(x), x);
  });

  test('a Etapa 2 de João está autorizada pelo responsável, com o piloto (2-01) registrado e os critérios de João escritos', () => {
    const e = R.joao.etapas.etapa_2;
    assert.match(e.aprovacao, /«Autorizar Etapa 2 João»/);
    assert.equal(e.plano, 'joao/TRADUCAO.md');
    assert.deepEqual(e.tarefas.map((t) => t.id), ['2-01', '2-02', '2-03', '2-04']);
    assert.equal(e.tarefas[0].estado, 'aprovada');
    assert.ok(e.tarefas[0].resultado && /jo00/.test(e.tarefas[0].resultado) && /jo01/.test(e.tarefas[0].resultado));
    assert.match(e.tarefas[0].aprovacao, /^Aprovada pelo responsável em 27\/12\/2026 \(«Aprovar o piloto sim/);
    const T = fs.readFileSync(path.join(J, 'TRADUCAO.md'), 'utf8');
    // os critérios de Marcos valem inteiros; os de João foram aprovados, e o verbo do prólogo também
    assert.match(T, /Os critérios de Marcos\s+\(`\.\.\/marcos\/TRADUCAO\.md`\) valem inteiros para João/);
    assert.match(T, /«erat» é «era» nas quatro frases/);
    assert.ok(T.includes('## O verbo do prólogo (Jo 1,1-2) — aprovado pelo responsável (27/12/2026)'));
    assert.ok(!/para aprovação/.test(T));
    for (const [la, pt] of [['Alcuinus', 'Alcuíno'], ['Basilius', 'Basílio'], ['Didymus', 'Dídimo'], ['Haymo', 'Haimo']]) {
      assert.ok(T.includes(`| ${la} | ${pt} |`), la);
    }
    // a ferramenta conhece os quatro nomes, e cada autor de João está na tabela
    const py = fs.readFileSync(path.join(RAIZ, 'ferramentas', 'homilias', 'catena', 'traducao.py'), 'utf8');
    for (const [la, pt] of Object.entries(AUTORES)) assert.ok(py.includes(`'${la}': '${pt}'`), la);
    for (const f of fs.readdirSync(path.join(J, 'latim')).filter((x) => /^jo\d\d\.txt$/.test(x))) {
      for (const l of blocos(fs.readFileSync(path.join(J, 'latim', f), 'utf8')).filter((x) => x.startsWith('@trecho'))) {
        assert.ok(AUTORES[autor(l)], `${f}: ${l}`);
      }
    }
    assert.ok(fs.existsSync(path.join(J, 'DIARIO-DA-TRADUCAO.md')));
  });

  test('há tradução conferida de João, e só dos capítulos que têm conferência gravada', () => {
    assert.ok(caps.includes('jo00'));
    assert.deepEqual(caps, fs.readdirSync(path.join(J, 'revisao-traducao')).filter((f) => /^jo\d\d\.json$/.test(f)).map((f) => f.slice(0, 4)));
  });

  for (const c of caps) {
    test(`${c}: a conferência está presa aos dois textos, e a tradução tem os mesmos blocos e os autores da tabela`, () => {
      const la = fs.readFileSync(path.join(J, 'latim', `${c}.txt`), 'utf8');
      const pt = fs.readFileSync(path.join(J, 'portugues', `${c}.txt`), 'utf8');
      const RT = JSON.parse(fs.readFileSync(path.join(J, 'revisao-traducao', `${c}.json`), 'utf8'));
      assert.equal(RT.capitulo, c);
      assert.equal(RT.sha256_original, sha(la));
      assert.equal(RT.sha256_traducao, sha(pt));
      assert.match(RT._leia, /um capítulo de João/);
      assert.match(pt, /^@capitulo \d+ \| Parma p\. [\d–]+\n@lingua pt-BR\n@original latim\/jo\d\d\.txt/);
      assert.doesNotMatch(pt, /^@parcial/m);
      assert.doesNotMatch(pt, /[«»]/);
      const bl = blocos(la);
      const bp = blocos(pt);
      assert.equal(bp.length, bl.length);
      bl.forEach((l, i) => {
        const tipo = l.match(/^@(\w+)/)[1];
        assert.equal(bp[i].match(/^@(\w+)/)[1], tipo, `${c} bloco ${i}`);
        if (tipo === 'secao') assert.equal(bp[i], l);
        if (tipo === 'trecho') assert.equal(autor(bp[i]), AUTORES[autor(l)], `${c} bloco ${i}: ${l}`);
      });
      assert.ok(RT.blocos_conferidos.length > 0);
      assert.equal(RT.blocos_conferidos.length, RT.medidas.length);
      const d5 = D5.filter((e) => Number(e.capitulo) === Number(c.slice(2))).map((e) => e.chave).sort();
      assert.deepEqual(RT.erros_de_parma.map((e) => e.chave).sort(), d5);
    });
  }

  test('o piloto de jo01 (seções 1 a 4) continua como foi aprovado, com especificação e os três erros de Parma do trecho', () => {
    const RD = path.join(J, 'oficina', 'rascunhos');
    const p1 = [path.join(RD, 'jo01.txt'), path.join(J, 'portugues', 'jo01.txt')].find((x) => fs.existsSync(x));
    assert.ok(p1, 'o piloto de jo01 está no rascunho ou na tradução conferida');
    const r1 = fs.readFileSync(p1, 'utf8');
    const E1 = JSON.parse(fs.readFileSync(path.join(J, 'oficina', 'especificacoes', 'jo01.json'), 'utf8'));
    // as seções 1 a 4 são as do piloto aprovado pelo responsável em 27/12/2026 (o rascunho no commit a76934b), letra por letra;
    // o tradutor do ciclo 1 continuou o arquivo a partir da seção 5
    const s14 = r1.slice(r1.indexOf('\n@secao 1 |') + 1, r1.indexOf('\n@secao 5 |') > 0 ? r1.indexOf('\n@secao 5 |') : undefined).replace(/\n+$/, '');
    assert.equal(sha(s14), 'e8e7c4eeb7c554c9becaddd72a28b3c56212f5b8f37072c25c3525ec2271e5de');
    if (p1.startsWith(RD)) assert.ok(!fs.existsSync(path.join(J, 'portugues', 'jo01.txt')));
    // os erros registrados são da tabela, com a mesma leitura; os três das seções 1 a 4 estão lá
    const d5 = D5.filter((e) => e.capitulo === '1');
    for (const e of E1.erros_de_parma) assert.equal(e.le, d5.find((x) => x.chave === e.chave).a_traducao_le, e.chave);
    assert.deepEqual(E1.erros_de_parma.slice(0, 3).map((e) => e.le), ['demonstrans', 'similitudinum', '2']);
    // as escolhas do piloto continuam no texto: o lema com «era» e as dúvidas registradas
    assert.match(r1, /^E o Verbo era junto de Deus,$/m);
    assert.match(r1, /^Este era no princípio junto de Deus\.$/m);
    for (const d of E1.duvidas.filter((x) => /^secao [1-4] /.test(x.bloco))) {
      for (const t of d.traducao.split(' … ')) assert.ok(r1.replace(/\s+/g, ' ').includes(t), t);
    }
  });

  test('o erro de Parma achado na tradução (2-01) foi visto na imagem e está na tabela D5', () => {
    const e = D5.find((x) => x.chave === 'l272:2271:2352');
    assert.ok(e);
    assert.equal(e.parma, 'similitudinem');
    assert.equal(e.a_traducao_le, 'similitudinum');
    assert.match(e.nota_da_decisao, /vista na imagem ampliada três vezes/);
  });
});

describe('Catena Aurea, Marcos, Etapa 3: o site (índice próprio, cartão no dia, páginas)', { skip: !fs.existsSync(path.join(C, 'indice.json')) }, async () => {
  const { montar } = await import('../homilias/catena/indice_site.mjs');
  const dados = await import('../../js/dados.js');
  const { CalendarioLiturgico } = await import('../../js/liturgical-calendar.js');
  const LD = await import('../../js/leituras.js');
  const HM = await import('../../js/homilias.js');
  const CT = await import('../../js/catena.js');
  const I = ler('indice.json');
  const R = ler('registro-editorial.json');
  const M = montar();
  dados.definirCarregador(async (c) => { try { return fs.readFileSync(path.join(RAIZ, c), 'utf8'); } catch { return null; } });
  await LD.iniciar();
  await CT.iniciar();
  const cal = new CalendarioLiturgico(JSON.parse(fs.readFileSync(path.join(RAIZ, 'dados', 'calendario', 'santoral.json'), 'utf8')));
  const doDia = (iso, previa = true, op = null) => {
    HM.definirPrevia(previa);
    const r = CT.catenaDoDia(LD.resolver(cal.dia(iso), op)).map((e) => [e.ref, e.secoes.map((x) => [x.capitulo, x.n])]);
    HM.definirPrevia(false);
    return r;
  };

  test('a Etapa 3 está registrada como autorizada pelo responsável, e a publicação com autorização própria', () => {
    const e = R.etapas.etapa_3;
    assert.match(e.autorizacao, /^«Aprovar e autorizar», resposta do responsável, em 25\/12\/2026 \(UTC\)/);
    assert.match(e.autorizacao, /A publicação \(merge em main\) pede autorização própria/);
    assert.deepEqual(e.tarefas.map((t) => t.id), ['3-01', '3-02']);
    assert.equal(e.tarefas[0].estado, 'concluída e aprovada pelo responsável');
    assert.match(e.tarefas[0].aprovacao, /^«Aprovar e publicar», resposta do responsável, em 25\/12\/2026 \(UTC\)/);
    assert.match(e.tarefas[1].autorizacao, /^«Aprovar e publicar», resposta do responsável/);
    assert.equal(e.estado, 'Marcos publicado no site em 25/12/2026, com autorização expressa do responsável');
  });

  test('o índice está em dia com a tradução e o índice das leituras (indice_site.mjs)', () => {
    assert.deepEqual(M.erros, []);
    assert.equal(fs.readFileSync(path.join(C, 'indice.json'), 'utf8'), M.json, 'rode: node ferramentas/homilias/catena/indice_site.mjs gerar');
  });

  test('Marcos está publicado (autorização expressa do responsável): o site mostra a Catena sem ?previa', () => {
    assert.equal(I.livros.marcos.estado, 'publicada');
    assert.deepEqual(doDia('2027-01-24', false), [['Mc 1,14-20', [[1, 6], [1, 7]]]]);
    HM.definirPrevia(false);
    assert.deepEqual(CT.livros().map((l) => l.id), ['marcos']);
    assert.equal(CT.temPrevia(), false);
  });

  test('as 105 seções, com os autores e os trechos contados da tradução', () => {
    const caps = I.livros.marcos.capitulos;
    assert.deepEqual(caps.map((c) => c.n), [...Array(17).keys()]);
    assert.equal(caps.reduce((s, c) => s + c.secoes.length, 0), 105);
    assert.deepEqual(caps[0].partes, ['Carta dedicatória', 'Prefácio']);
    let trechos = 0;
    for (const c of caps) {
      const txt = fs.readFileSync(path.join(RAIZ, 'dados', `${c.arquivo}.txt`), 'utf8');
      const t = CT.lerCapitulo(txt);
      assert.deepEqual(t.secoes.map((s) => s.atual), c.secoes.map((s) => s.atual), `mc${c.n}`);
      for (const s of c.secoes) {
        const lido = t.secoes.find((x) => x.n === s.n);
        assert.equal(lido.blocos.filter((b) => b.tipo === 'trecho').length, s.trechos, `mc${c.n} s${s.n}`);
        assert.ok(lido.evangelho.length > 10, `mc${c.n} s${s.n}: Evangelho`);
      }
      // o leitor do site não perde nenhum trecho do arquivo
      const lidos = [...t.partes, ...t.secoes].flatMap((s) => s.blocos).filter((b) => b.tipo === 'trecho');
      assert.equal(lidos.length, (txt.match(/^@trecho /gm) || []).length, `mc${c.n}`);
      trechos += lidos.length;
    }
    assert.equal(trechos, 1456);
  });

  test('cada Evangelho de Marcos do índice das leituras tem as suas seções (escritas à mão)', () => {
    const leit = JSON.parse(fs.readFileSync(path.join(RAIZ, 'dados', 'leituras', 'indice.json'), 'utf8'));
    const refs = new Set(Object.values(leit.conjuntos).flat(2).filter(([sec, ref]) => sec === 'Evangelho' && /^Mc /.test(ref || '')).map(([, ref]) => ref));
    assert.equal(refs.size, 78);
    assert.deepEqual(Object.keys(I.evangelhos).sort(), [...refs].sort());
    const E = (r) => I.evangelhos[r].secoes;
    assert.deepEqual(E('Mc 1,14-20'), [[1, 6], [1, 7]]);
    assert.deepEqual(E('Mc 1,12-15'), [[1, 5], [1, 6]]);
    // versículo partido: Mc 6,6b abre a seção 2, que não entra no Evangelho que acaba em 6,6
    assert.deepEqual(E('Mc 6,1-6'), [[6, 1]]);
    assert.deepEqual(E('Mc 6,7-13'), [[6, 2]]);
    // numeração: a Vulgata põe Mc 9,1 no capítulo 8 e numera o capítulo 9 um a menos
    assert.deepEqual(E('Mc 8,34-9,1'), [[8, 5]]);
    assert.deepEqual(E('Mc 9,2-10'), [[9, 1], [9, 2]]);
    assert.deepEqual(E('Mc 2,23-3,6'), [[2, 4], [3, 1], [3, 2]]);
    assert.deepEqual(E('Mc 7,1-8.14-15.21-23'), [[7, 1], [7, 2]]);
    assert.deepEqual(E('Mc 16,15-20'), [[16, 3], [16, 4]]);
    assert.equal(I.evangelhos['Mc 1,14-20'].alem, false);
    assert.equal(I.evangelhos['Mc 6,1-6'].alem, false);
    assert.equal(I.evangelhos['Mc 9,2-10'].alem, true);
    assert.deepEqual(I.evangelhos['Mc 1,14-20'].dias.sort(), ['3º Domingo do Tempo Comum, Ano B', 'Segunda-feira da 1ª semana do Tempo Comum, Ano I', 'Segunda-feira da 1ª semana do Tempo Comum, Ano II']);
    // Domingo de Ramos, Ano B, depois da correção do índice das leituras (25/12/2026): a procissão e a Paixão
    assert.deepEqual(E('Mc 11,1-10'), [[11, 1]]);
    assert.deepEqual(E('Mc 14,1-15,47'), [...Array.from({ length: 12 }, (_, i) => [14, i + 1]), ...Array.from({ length: 8 }, (_, i) => [15, i + 1])]);
    assert.equal(I.evangelhos['Mc 14,1-15,47'].alem, false);
    assert.deepEqual(I.evangelhos['Mc 11,1-10'].dias, ['Domingo de Ramos, Ano B']);
    assert.deepEqual(I.evangelhos['Mc 14,1-15,47'].dias, ['Domingo de Ramos, Ano B']);
    assert.deepEqual(I.evangelhos['Mc 14,12-16.22-26'].dias, ['Corpo e Sangue de Cristo, Ano B']);
    // a referência impossível da quinta-feira da 7ª semana, Ano II, saiu; o dia lê Mc 9,41-50, como o Ano I
    assert.ok(!I.evangelhos['Mc 9,41-43.45-56.47-50']);
    assert.deepEqual(I.evangelhos['Mc 9,41-50'].dias.sort(), ['Quinta-feira da 7ª semana do Tempo Comum, Ano I', 'Quinta-feira da 7ª semana do Tempo Comum, Ano II']);
  });

  test('o cartão aparece nos dias com Evangelho de Marcos, em prévia (dias escritos à mão)', () => {
    assert.deepEqual(doDia('2027-01-24'), [['Mc 1,14-20', [[1, 6], [1, 7]]]]); // 3º domingo do Tempo Comum, Ano B
    assert.deepEqual(doDia('2027-01-11'), [['Mc 1,14-20', [[1, 6], [1, 7]]]]); // segunda-feira da 1ª semana
    assert.deepEqual(doDia('2027-02-14'), [['Mc 1,12-15', [[1, 5], [1, 6]]]]); // 1º domingo da Quaresma, Ano B
    assert.deepEqual(doDia('2027-02-21'), [['Mc 9,2-10', [[9, 1], [9, 2]]]]); // 2º domingo da Quaresma, Ano B (a Transfiguração)
    assert.deepEqual(doDia('2026-11-29'), [['Mc 13,33-37', [[13, 7]]]]); // 1º domingo do Advento, Ano B
    assert.deepEqual(doDia('2027-02-10'), []); // Quarta-feira de Cinzas: Mateus
    assert.deepEqual(doDia('2026-12-25'), []); // Natal: João e Lucas
    assert.deepEqual(doDia('2028-04-25'), [['Mc 16,15-20', [[16, 3], [16, 4]]]]); // São Marcos (festa, numa terça-feira do Tempo Pascal)
    // Domingo de Ramos, Ano B: o Evangelho da procissão e a Paixão (João, à escolha na procissão, não entra)
    assert.deepEqual(doDia('2027-03-21').map(([r, s]) => [r, s.length]), [['Mc 11,1-10', 1], ['Mc 14,1-15,47', 20]]);
  });

  test('num dia cujas leituras próprias faltam no acervo, a Catena não aparece (como as homilias)', () => {
    HM.definirPrevia(true);
    assert.deepEqual(CT.catenaDoDia({ chave: 'TC-3-domingo-B', alternativas: [], substitutas: true }), []);
    assert.equal(CT.catenaDoDia({ chave: 'TC-3-domingo-B', alternativas: [], substitutas: false }).length, 1);
    HM.definirPrevia(false);
  });

  test('a página: o texto de cada seção vem do arquivo sem mudança', async () => {
    HM.definirPrevia(true);
    const l = CT.livro('marcos');
    const t = await CT.carregarCapitulo(l, 6);
    HM.definirPrevia(false);
    const txt = fs.readFileSync(path.join(C, 'marcos', 'portugues', 'mc06.txt'), 'utf8');
    for (const s of t.secoes) {
      assert.ok(txt.includes(`@evangelho\n${s.evangelho}\n`), `s${s.n}`);
      for (const b of s.blocos) assert.ok(txt.includes(`\n${b.texto}\n`), `s${s.n}: ${b.texto.slice(0, 40)}`);
    }
    assert.deepEqual(t.secoes.map((s) => s.atual), ['Mc 6,1-6', 'Mc 6,6-13', 'Mc 6,14-16', 'Mc 6,17-29', 'Mc 6,30-34', 'Mc 6,35-44', 'Mc 6,45-52', 'Mc 6,53-56']);
    assert.equal(t.secoes[0].blocos[0].autor, 'Teofilato');
    assert.equal(t.secoes[0].blocos[0].indicacao, 'Mc 6, no início do Comentário');
  });

  test('a nota sobre o método e a autoria (D3) e o crédito da tradução', () => {
    assert.match(I.obra.metodo, /redação de Santo Tomás/);
    assert.match(I.obra.autoria, /como a Catena os dá/);
    assert.match(I.obra.autoria, /não investigou a autoria trecho por trecho/);
    assert.match(I.obra.evangelho, /Não é o texto do Lecionário/);
    assert.match(I.obra.traducao.credito, /inteligência artificial/);
    assert.match(I.obra.traducao.revisao_humana, /revisão humana independente/);
  });
});

describe('Catena Aurea, João, Etapa 0', { skip: !fs.existsSync(path.join(C, 'joao/secoes.json')) }, () => {
  const R = ler('registro-editorial.json');
  const S = ler('joao/secoes.json');
  // versículos por capítulo na Vulgata Clementina (Jo 6 e Jo 11 diferem da numeração atual)
  const VULG_JO = [51, 25, 36, 54, 47, 72, 53, 59, 41, 42, 56, 50, 38, 31, 27, 33, 26, 40, 42, 31, 25];
  const ATUAL_JO = [51, 25, 36, 54, 47, 71, 53, 59, 41, 42, 57, 50, 38, 31, 27, 33, 26, 40, 42, 31, 25];

  test('o registro de João guarda as autorizações das Etapas 0 e 1, sem mudar as etapas de Marcos', () => {
    const e0 = R.joao.etapas.etapa_0;
    assert.match(e0.autorizacao, /«Autorizar João Etapa 0»/);
    assert.deepEqual(e0.tarefas.map((t) => t.id), ['0-01', '0-02', '0-03', '0-04']);
    assert.ok(e0.tarefas.every((t) => t.estado === 'concluída' && t.resultado));
    assert.equal(e0.estado, 'concluída; avaliada pelo responsável, que autorizou a Etapa 1');
    assert.ok(fs.existsSync(path.join(C, e0.relatorio)));
    // a Etapa 1 foi autorizada depois, e a Etapa 2 com a avaliação dela; a 1-05 corrigiu o latim depois do encerramento
    const e1 = R.joao.etapas.etapa_1;
    assert.match(e1.aprovacao, /«Autorizar Etapa 1 João»/);
    assert.deepEqual(e1.tarefas.map((t) => t.id), ['1-01', '1-02', '1-03', '1-04', '1-05']);
    assert.match(e1.avaliacao, /«Autorizar Etapa 2 João»/);
    const e2 = R.joao.etapas.etapa_2;
    assert.match(e2.aprovacao, /«Autorizar Etapa 2 João»/);
    assert.equal(e2.plano, 'joao/TRADUCAO.md');
    assert.deepEqual(e2.tarefas.map((t) => t.id), ['2-01', '2-02', '2-03', '2-04']);
    assert.equal(R.etapas.etapa_0.relatorio, 'marcos/INVENTARIO-ETAPA0.md');
  });

  test('a tabela provisória cobre os 21 capítulos, em ordem, do primeiro ao último versículo', () => {
    // revista na Etapa 1 (1-02), a tabela provisória fica guardada sem mudança em revisao/
    const guardada = 'joao/revisao/secoes-provisorias-etapa0.json';
    const P = fs.existsSync(path.join(C, guardada)) ? ler(guardada) : S;
    assert.equal(P.situacao, 'provisória (Etapa 0)');
    assert.equal(cobreOsCapitulos(P), P.total_de_secoes_achadas);
    assert.equal(P.capitulos[0].secoes.length, 27);
  });

  test('a tabela em uso cobre os 21 capítulos, em ordem, do primeiro ao último versículo', () => {
    assert.equal(cobreOsCapitulos(S), S.total_de_secoes_achadas);
  });

  function cobreOsCapitulos(S) {
    assert.deepEqual(S.capitulos.map((c) => c.capitulo), Array.from({ length: 21 }, (_, i) => i + 1));
    let total = 0;
    for (const c of S.capitulos) {
      assert.equal(c.versiculos_vulgata, VULG_JO[c.capitulo - 1]);
      let fimAnterior = 0;
      c.secoes.forEach((s, k) => {
        assert.equal(s.secao, k + 1);
        const [, cap, a, b] = s.vulgata.match(/^Jo (\d+),(\d+)-(\d+)$/).map(Number);
        assert.equal(cap, c.capitulo);
        assert.ok(a <= b && b <= c.versiculos_vulgata, s.vulgata);
        // contíguas; a seção que começa no meio de um versículo repete o versículo da anterior
        assert.equal(a, s.comeca_no_meio_do_versiculo ? fimAnterior : fimAnterior + 1, `${s.vulgata} depois de ${fimAnterior}`);
        fimAnterior = b;
      });
      assert.equal(fimAnterior, c.versiculos_vulgata, `capítulo ${c.capitulo}`);
      total += c.secoes.length;
    }
    return total;
  }

  test('a numeração atual segue a da Vulgata, salvo em Jo 6,51-72 e Jo 11,56', () => {
    for (const c of S.capitulos) {
      for (const s of c.secoes) {
        const [, , a, b] = s.vulgata.match(/^Jo (\d+),(\d+)-(\d+)$/).map(Number);
        const [, , x, y] = s.referencia_atual.match(/^Jo (\d+),(\d+)-(\d+)$/).map(Number);
        const conv = (v, fim) => (c.capitulo === 6 && v >= 52 ? v - 1 : c.capitulo === 11 && v === 56 && fim ? 57 : v);
        assert.deepEqual([x, y], [conv(a, false), conv(b, true)], s.vulgata);
      }
      assert.ok(Number(c.secoes.at(-1).referencia_atual.split('-')[1]) === ATUAL_JO[c.capitulo - 1]);
    }
    assert.match(S.numeracao, /Jo 6,51-52 o que hoje é Jo 6,51/);
  });
});
