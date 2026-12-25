/**
 * Catena Aurea de Santo Tomás de Aquino: os Padres sobre o Evangelho do dia.
 *
 * Índice próprio, separado do índice das homilias (decisão D2 do registro
 * editorial da Catena): dados/homilias/catena-aurea/indice.json, gerado por
 * ferramentas/homilias/catena/indice_site.mjs. A correspondência com o dia é
 * pelos versículos e vem pronta no índice: para cada Evangelho do índice das
 * leituras, as seções da Catena que leem ao menos um versículo dele.
 *
 * Como nas homilias: num dia de festa cujas leituras próprias faltam no
 * acervo (o site mostra as do dia de semana), a Catena não aparece, porque
 * aquelas não são as leituras da celebração.
 */
import * as dados from './dados.js';
import { lerDocumento } from './texto.js';
import { conjuntosDe } from './leituras.js';
import { emPrevia } from './homilias.js';

let indice = null;

export async function iniciar() {
  if (indice) return indice;
  indice = (await dados.json('homilias/catena-aurea/indice.json')) || { livros: {}, evangelhos: {} };
  return indice;
}

/** Um livro aparece se estiver publicado, ou em prévia com o endereço ?previa. */
export const visivel = (l) => !!l && (l.estado === 'publicada' || (emPrevia() && l.estado === 'previa'));
/** Há algum livro em prévia (preparado e ainda não publicado)? */
export const temPrevia = () => Object.values(indice?.livros || {}).some((l) => l.estado === 'previa');
export const obra = () => indice?.obra || null;
export function livro(id) {
  const l = indice?.livros?.[id];
  return visivel(l) ? { id, ...l } : null;
}
export const livros = () => Object.keys(indice?.livros || {}).map(livro).filter(Boolean);
export const capitulo = (l, n) => l?.capitulos?.find((c) => c.n === n) || null;

/** Referência para mostrar: um versículo só ("Mc 1,1-1", como está na tabela) -> "Mc 1,1". */
export const mostrarRef = (r) => String(r || '').replace(/,(\d+)-(\d+)$/, (m, a, b) => (a === b ? `,${a}` : m));

/** Autores de várias seções, na ordem em que aparecem, sem repetir. */
export function autoresDe(secoes) {
  const out = [];
  for (const s of secoes) for (const a of s.autores) if (!out.includes(a)) out.push(a);
  return out;
}

/**
 * Evangelhos do dia comentados na Catena.
 * @param {object} res  resultado de leituras.resolver(dia, opcao)
 * @returns [{ ref, livro, rotulo, alem, secoes: [{capitulo, n, atual, vulgata, autores, trechos}] }]
 *   alem = as seções, inteiras, leem versículos que o Evangelho do dia não lê.
 *   rotulo = o das leituras alternativas (ex.: "Leituras próprias da memória"), ou null.
 */
export function catenaDoDia(res, ind = indice) {
  if (!ind || res.substitutas) return [];
  const conjuntos = [{ chave: res.chave, rotulo: null }, ...(res.alternativas || []).map((a) => ({ chave: a.chave, rotulo: a.rotulo }))]
    .filter((c) => c.chave);
  const out = [];
  const vistos = new Set();
  for (const c of conjuntos) {
    for (const g of conjuntosDe(c.chave) || []) {
      for (const [secao, ref] of g) {
        if (!/^Evangelho/.test(secao) || !ref || vistos.has(ref)) continue;
        const e = ind.evangelhos?.[ref];
        const l = e && ind.livros?.[e.livro];
        if (!visivel(l)) continue;
        vistos.add(ref);
        const secoes = e.secoes.map(([cap, n]) => ({ capitulo: cap, ...l.capitulos.find((x) => x.n === cap).secoes.find((x) => x.n === n) }));
        out.push({ ref, livro: e.livro, rotulo: c.rotulo, alem: !!e.alem, secoes });
      }
    }
  }
  return out;
}

/**
 * Um capítulo da tradução -> { partes: [{titulo, epigrafe, texto, blocos}], secoes: [{n, atual, vulgata, evangelho, blocos}] }
 * blocos: [{tipo: 'trecho', autor, indicacao, texto} | {tipo: 'ligacao', texto}]
 * O texto é o do arquivo, sem nenhuma mudança.
 */
export function lerCapitulo(txt) {
  const r = { partes: [], secoes: [] };
  let alvo = null;
  for (const b of lerDocumento(txt).blocos) {
    const [a0, ...resto] = b.arg.split(' | ');
    if (b.tipo === 'parte') { alvo = { titulo: a0, epigrafe: '', texto: b.texto, blocos: [] }; r.partes.push(alvo); }
    else if (b.tipo === 'secao') {
      const m = b.arg.match(/^(\d+) \| Vulgata (.+?) \| atual (.+?) \|/);
      alvo = { n: Number(m[1]), vulgata: m[2], atual: m[3], evangelho: '', blocos: [] };
      r.secoes.push(alvo);
    } else if (b.tipo === 'evangelho' && alvo) alvo.evangelho = b.texto;
    else if (b.tipo === 'epigrafe' && alvo) alvo.epigrafe = b.texto;
    else if (b.tipo === 'trecho' && alvo) alvo.blocos.push({ tipo: 'trecho', autor: a0.trim(), indicacao: resto.join(' | ').trim(), texto: b.texto });
    else if (b.tipo === 'ligacao' && alvo) alvo.blocos.push({ tipo: 'ligacao', texto: b.texto });
  }
  return r;
}

/** Texto de um capítulo (null se não existe). */
export async function carregarCapitulo(l, n) {
  const c = capitulo(l, n);
  if (!c) return null;
  const t = await dados.texto(c.arquivo + '.txt');
  return t == null ? null : { ...lerCapitulo(t), arquivo: c.arquivo };
}
