/**
 * Catena Aurea, Etapa 3: o índice próprio que o site lê
 * (dados/homilias/catena-aurea/indice.json), separado do índice das homilias (decisão D2).
 *
 * Gerado a partir de:
 *   - dados/homilias/catena-aurea/marcos/portugues/mcNN.txt (as seções e os trechos traduzidos);
 *   - dados/leituras/indice.json (os Evangelhos de cada dia, só as referências).
 *
 * A correspondência é mecânica, pelos versículos: uma seção da Catena aparece no dia cujo
 * Evangelho lê ao menos um versículo dela, na numeração atual (a das leituras do site; a
 * tabela das seções traz as duas numerações). Num versículo partido entre duas seções
 * (Mc 6,6 e 15,20), a seção seguinte começa pela segunda metade e não conta esse versículo
 * para a correspondência: sem isso, o Evangelho que acaba nele mostraria a seção seguinte
 * inteira.
 *
 *   node ferramentas/homilias/catena/indice_site.mjs gerar      grava o índice
 *   node ferramentas/homilias/catena/indice_site.mjs conferir   só confere (sai com erro se mudou)
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { versiculos } from '../referencias.mjs';
import { descreverChave, evangelhosDaChave } from '../lecionario.mjs';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..', '..');
const DADOS = path.join(RAIZ, 'dados');
const C = path.join(DADOS, 'homilias', 'catena-aurea');
export const ARQ = path.join(C, 'indice.json');

/** Estado de cada livro no site: 'previa' (só com ?previa) ou 'publicada'. */
export const ESTADO = { marcos: 'publicada' };

const OBRA = {
  titulo: 'Catena Aurea',
  titulo_latino: 'Catena aurea in quatuor Evangelia',
  compilador: 'Santo Tomás de Aquino',
  compilador_titulo: 'Presbítero e Doutor da Igreja',
  compilador_datas: '1225–1274',
  descricao: 'Comentário contínuo aos Evangelhos, versículo a versículo, feito de trechos dos Padres latinos e gregos e de glosas, compilados por Santo Tomás de Aquino. O comentário a Mateus foi feito a pedido do papa Urbano IV; os de Marcos, Lucas e João, dedicados ao cardeal Anibaldo, foram concluídos depois da morte do papa (1264).',
  metodo: 'O texto é a redação de Santo Tomás, e não a citação literal de cada autor. Cada trecho traz o nome do autor; as glosas vêm sob o nome «Glosa». Segundo as cartas dedicatórias, como as resume De Rubeis na advertência impressa na edição de Turim de 1902, Santo Tomás cortou partes dos textos para evitar a prolixidade, mudou a ordem das frases e das palavras para tornar o sentido mais claro e às vezes deu o sentido sem as palavras, sobretudo nas homilias de Crisóstomo, porque a tradução latina que tinha era defeituosa. Na carta dedicatória do comentário a Marcos, ele diz que fez traduzir para o latim exposições dos Doutores gregos.',
  autoria: 'Os nomes dos autores estão como a Catena os dá, na forma portuguesa. Algumas dessas atribuições são hoje contestadas, e nem todos os autores citados são santos (Orígenes, Teofilato e Eusébio, por exemplo). O projeto não investigou a autoria trecho por trecho.',
  evangelho: 'O texto do Evangelho no começo de cada seção é o que a Catena comenta (a Vulgata), traduzido do latim pelo projeto. Não é o texto do Lecionário: para as leituras da Missa, a Liturgia Diária da CNBB.',
  traducao: {
    credito: 'Tradução do projeto Santa Homilia, feita do latim com inteligência artificial e conferida com o latim, trecho a trecho; nenhuma tradução portuguesa foi usada como base.',
    erros_de_parma: 'Os erros de impressão de Parma ficam no texto latino como Parma os imprime; a tradução segue a leitura correta, e cada caso está registrado.',
    revisao_humana: 'O texto ainda precisa de revisão humana independente.',
  },
};

const LIVROS = {
  marcos: {
    titulo: 'Evangelho segundo Marcos',
    sigla: 'Mc',
    pasta: 'homilias/catena-aurea/marcos/portugues',
    prefixo: 'mc',
    edicao: 'Edição de Parma (Fiaccadori, Opera omnia, tomo 11, série de 1852–1873), conferida com as de Vivès (Paris, 1871, tomo 16) e de Turim (Marietti, 1902, volume 1), nas digitalizações do archive.org.',
    criterios: 'Critérios e escolhas da tradução: dados/homilias/catena-aurea/marcos/TRADUCAO.md e DIARIO-DA-TRADUCAO.md.',
  },
};

/** Cabeçalho e blocos de um arquivo da tradução (@tipo arg + linhas de texto). */
function blocos(txt) {
  const out = [];
  let atual = null;
  const linhas = txt.split('\n');
  let i = 0;
  while (i < linhas.length && linhas[i].trim()) i++;
  for (const l of linhas.slice(i)) {
    const m = l.match(/^@(\S+)\s*(.*)$/);
    if (m) { atual = { tipo: m[1], arg: m[2].trim(), linhas: [] }; out.push(atual); } else if (l.trim()) atual.linhas.push(l);
  }
  return out;
}

/** Nome legível da chave das leituras; completa descreverChave nas chaves que ela não conhece. */
function rotuloDaChave(k, SAN) {
  let m;
  if ((m = k.match(/^ramos-([ABC])$/))) return `Domingo de Ramos, Ano ${m[1]}`;
  if ((m = k.match(/^santo:(.+)-([ABC])(-domingo)?$/))) {
    const nome = descreverChave(`santo:${m[1]}`, SAN);
    return `${nome}, Ano ${m[2]}${m[3] ? ', quando cai em domingo' : ''}`;
  }
  return descreverChave(k, SAN);
}

export function montar() {
  const LEIT = JSON.parse(fs.readFileSync(path.join(DADOS, 'leituras', 'indice.json'), 'utf8'));
  const SAN = JSON.parse(fs.readFileSync(path.join(DADOS, 'calendario', 'santoral.json'), 'utf8'));
  const erros = [];
  const livros = {};
  const evangelhos = {};
  for (const [id, L] of Object.entries(LIVROS)) {
    const arquivos = fs.readdirSync(path.join(DADOS, L.pasta)).filter((f) => new RegExp(`^${L.prefixo}\\d\\d\\.txt$`).test(f)).sort();
    const capitulos = [];
    const todas = [];
    for (const f of arquivos) {
      const n = Number(f.slice(L.prefixo.length, -4));
      const txt = fs.readFileSync(path.join(DADOS, L.pasta, f), 'utf8');
      const cab = txt.split('\n')[0].match(/^@capitulo (\d+) \| (.+)$/);
      if (!cab || Number(cab[1]) !== n) erros.push(`${f}: cabeçalho @capitulo`);
      const cap = { n, arquivo: `${L.pasta}/${f.slice(0, -4)}`, parma: cab ? cab[2] : '', secoes: [], partes: [] };
      let sec = null;
      for (const b of blocos(txt)) {
        if (b.tipo === 'parte') { cap.partes.push(b.arg.split(' | ')[0]); sec = null; }
        if (b.tipo === 'secao') {
          const m = b.arg.match(/^(\d+) \| Vulgata (Mc [^|]+?) \| atual (Mc [^|]+?) \| (.+)$/);
          if (!m) { erros.push(`${f}: @secao ${b.arg}`); continue; }
          sec = { n: Number(m[1]), atual: m[3], vulgata: m[2], autores: [], trechos: 0, dias: [] };
          cap.secoes.push(sec);
          todas.push({ cap: n, sec, versos: versiculos(m[3]) });
        }
        if (b.tipo === 'trecho' && sec) {
          const autor = b.arg.split(' | ')[0].trim();
          sec.trechos++;
          if (!sec.autores.includes(autor)) sec.autores.push(autor);
        }
      }
      capitulos.push(cap);
    }
    // versículo partido: a seção seguinte não o conta para a correspondência
    for (let i = 1; i < todas.length; i++) {
      todas[i].conta = new Set([...todas[i].versos].filter((v) => !todas[i - 1].versos.has(v)));
    }
    if (todas.length) todas[0].conta = todas[0].versos;
    // rótulo: capítulo e número da seção (Mc 6, seção 2 começa em 6,6b; Mc 15, seção 4, em 15,20b)
    const partidos = todas.filter((t) => t.conta.size !== t.versos.size).map((t) => `${L.sigla} ${t.cap},${t.sec.n}`);
    if (JSON.stringify(partidos) !== JSON.stringify(['Mc 6,2', 'Mc 15,4'])) erros.push(`versículos partidos inesperados: ${partidos.join('; ')}`);
    // os Evangelhos do índice das leituras
    const chavesPorRef = new Map();
    for (const k of Object.keys(LEIT.conjuntos)) {
      for (const ref of evangelhosDaChave(LEIT, k)) {
        if (!ref.startsWith(`${L.sigla} `)) continue;
        if (!chavesPorRef.has(ref)) chavesPorRef.set(ref, []);
        if (!chavesPorRef.get(ref).includes(k)) chavesPorRef.get(ref).push(k);
      }
    }
    for (const [ref, chaves] of [...chavesPorRef].sort((a, b) => a[0].localeCompare(b[0], 'pt', { numeric: true }))) {
      const v = versiculos(ref);
      const secs = todas.filter((t) => [...t.conta].some((x) => v.has(x)));
      if (!secs.length) { erros.push(`${ref}: nenhuma seção`); continue; }
      const dias = chaves.map((k) => rotuloDaChave(k, SAN));
      // além: as seções, inteiras, leem versículos que este Evangelho não lê
      const alem = secs.some((t) => [...t.conta].some((x) => !v.has(x)));
      evangelhos[ref] = { livro: id, secoes: secs.map((t) => [t.cap, t.sec.n]), alem, dias };
      for (const t of secs) for (const d of dias) if (!t.sec.dias.includes(d)) t.sec.dias.push(d);
    }
    const { pasta, prefixo, ...resto } = L;
    livros[id] = { ...resto, estado: ESTADO[id], capitulos };
  }
  const indice = {
    _leia: [
      'Índice da Catena Aurea no site, separado do índice das homilias (decisão D2 do registro editorial da Catena). Gerado por ferramentas/homilias/catena/indice_site.mjs; não edite à mão.',
      'livros.<id>.estado: «previa» (o site só mostra com o endereço ?previa) ou «publicada».',
      'evangelhos: cada Evangelho de Marcos do índice das leituras (dados/leituras/indice.json), com as seções da Catena que leem ao menos um dos seus versículos, na numeração atual ([capítulo, seção]), se essas seções vão além dele («alem») e os dias em que é lido. Num versículo partido entre duas seções (Mc 6,6 e 15,20), a seção seguinte não o conta.',
      'capitulos[].secoes[]: o alcance na numeração atual e na da Vulgata, os autores na ordem em que aparecem, o número de trechos e os dias em que a seção aparece.',
    ],
    obra: OBRA,
    livros,
    evangelhos,
  };
  return { indice, json: `${JSON.stringify(indice, null, 1)}\n`, erros };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const cmd = process.argv[2];
  const { json, erros, indice } = montar();
  if (erros.length) { console.error(erros.join('\n')); process.exit(1); }
  const atual = fs.existsSync(ARQ) ? fs.readFileSync(ARQ, 'utf8') : null;
  if (cmd === 'gerar') {
    fs.writeFileSync(ARQ, json);
    const L = indice.livros.marcos;
    console.log(`gravado: ${path.relative(RAIZ, ARQ)} — ${L.capitulos.reduce((s, c) => s + c.secoes.length, 0)} seções, ${Object.keys(indice.evangelhos).length} Evangelhos`);
  } else if (cmd === 'conferir') {
    if (atual !== json) { console.error('índice desatualizado: rode «gerar»'); process.exit(1); }
    console.log('índice em dia');
  } else {
    console.error('uso: indice_site.mjs gerar|conferir');
    process.exit(2);
  }
}
