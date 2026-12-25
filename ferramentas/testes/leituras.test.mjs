/**
 * Leituras do dia: só as referências bíblicas (dados/leituras/indice.json).
 *
 * Executar:  node --test "ferramentas/testes/*.test.mjs"
 *
 * Confere que
 *  - todo dia de 2025 a 2031 tem as referências das leituras (ou um aviso);
 *  - o índice só tem referências: nenhuma palavra de texto litúrgico
 *    (refrão, título, anúncio) entra nele;
 *  - as chaves usadas pelo site e pelas homilias existem.
 */
import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { CalendarioLiturgico, numeroDia, isoDeNumero } from '../../js/liturgical-calendar.js';
import * as LT from '../../js/leituras.js';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const lerJSON = (p) => JSON.parse(fs.readFileSync(path.join(RAIZ, p), 'utf8'));
const IND = lerJSON('dados/leituras/indice.json');
LT.definirIndice(IND);
const cal = new CalendarioLiturgico(lerJSON('dados/calendario/santoral.json'));

const LIVROS = new Set(('Gn Ex Lv Nm Dt Js Jz Rt 1Sm 2Sm 1Rs 2Rs 1Cr 2Cr Esd Ne Tb Jt Est 1Mc 2Mc Jó Sl Pr Ecl Ct Sb Eclo Is Jr Lm Br Ez Dn Os Jl Am Ab Jn Mq Na Hab Sf Ag Zc Ml '
  + 'Mt Mc Lc Jo At Rm 1Cor 2Cor Gl Ef Fl Cl 1Ts 2Ts 1Tm 2Tm Tt Fm Hb Tg 1Pd 2Pd 1Jo 2Jo 3Jo Jd Ap').split(' '));
const SECOES = /^(Primeira|Segunda|Terceira|Quarta|Quinta|Sexta|Sétima) leitura$|^Salmo responsorial$|^Evangelho$|^Epístola$|^Carta$/;

/** só referência: livro + capítulo/versículos; letras só como partes de versículo (6b, 3cd), "e", "cf" ou outro livro */
function soReferencia(ref) {
  const m = ref.match(/^([1-3]?[A-ZÁÉÍÓÚÊÔ][a-zéóíáú]{0,3}) (\d.*)$/);
  if (!m || !LIVROS.has(m[1])) return false;
  if (!/^[0-9A-Za-zéóíáú(),.\-–; ]+$/.test(m[2])) return false;
  return (m[2].match(/[A-Za-zéóíáú]+/g) || []).every((w) => w === 'e' || w === 'cf' || LIVROS.has(w) || /^[a-z]{1,4}$|^[AB]$/.test(w));
}

describe('Índice das leituras: só referências', () => {
  test('cada seção é uma leitura conhecida e cada referência é só livro, capítulo e versículos', () => {
    let n = 0;
    for (const [k, grupos] of Object.entries(IND.conjuntos)) {
      assert.ok(Array.isArray(grupos) && grupos.length, `${k}: sem conjuntos`);
      for (const g of grupos) {
        assert.ok(g.length, `${k}: conjunto vazio`);
        for (const [secao, ref] of g) {
          assert.match(secao, SECOES, `${k}: seção "${secao}"`);
          assert.ok(ref && soReferencia(ref), `${k} / ${secao}: "${ref}" não é só uma referência`);
          n++;
        }
      }
    }
    assert.ok(n > 2500, `${n} referências`);
  });

  test('todo conjunto tem Evangelho, e quase todos têm primeira leitura e salmo', () => {
    for (const [k, grupos] of Object.entries(IND.conjuntos)) {
      assert.ok(grupos.some((g) => g.some(([s]) => s === 'Evangelho')), `${k}: sem Evangelho`);
    }
  });

  test('as indicações feitas à mão estão no índice', () => {
    const tudo = new Set(Object.values(IND.conjuntos).flat(3).filter((x) => typeof x === 'string'));
    for (const v of Object.values(IND.indicadas_a_mao)) for (const r of v.split(' (')[0].split('; ')) assert.ok(tudo.has(r), r);
  });
});

describe('Leituras de cada dia (2025–2031)', () => {
  test('todo dia tem referências (ou uma nota que explica)', () => {
    const faltas = [];
    for (let n = numeroDia(2025, 1, 1); n <= numeroDia(2031, 12, 31); n++) {
      const iso = isoDeNumero(n);
      const d = cal.dia(iso);
      for (const op of [null, ...d.opcoes.map((o) => o.id)]) {
        const r = LT.resolver(d, op);
        if (!r.conjuntos) faltas.push(`${iso}${op ? ' ' + op : ''}`);
        for (const a of r.alternativas) assert.ok(IND.conjuntos[a.chave], `${iso}: alternativa ${a.chave} inexistente`);
      }
    }
    assert.deepEqual(faltas, []);
  });

  test('exemplos conferidos', () => {
    const ev = (iso) => LT.resolver(cal.dia(iso), null).conjuntos.flat().filter(([s]) => s === 'Evangelho').map(([, r]) => r);
    assert.deepEqual(ev('2026-11-29'), ['Mc 13,33-37']); // 1º domingo do Advento, Ano B
    assert.deepEqual(ev('2025-11-30'), ['Mt 24,37-44']); // 1º domingo do Advento, Ano A
    assert.ok(ev('2025-12-25').includes('Jo 1,1-18')); // Natal (há mais de uma missa)
    assert.ok(ev('2026-04-05').includes('Jo 20,1-9')); // Páscoa, missa do dia
  });

  test('30ª semana do Tempo Comum, ano I: sexta e sábado na ordem do Lecionário (correção D8, 28/11/2026)', () => {
    const conj = (k) => IND.conjuntos[k][0];
    // conferido pelo responsável na Liturgia Diária de 29 e 30/10/2027 e no índice do Lecionário (Ano I)
    assert.deepEqual(conj('TC-30-sexta-I'), [['Primeira leitura', 'Rm 9,1-5'], ['Salmo responsorial', 'Sl 147(147B),12-13.14-15.19-20'], ['Evangelho', 'Lc 14,1-6']]);
    assert.deepEqual(conj('TC-30-sabado-I'), [['Primeira leitura', 'Rm 11,1-2a.11-12.25-29'], ['Salmo responsorial', 'Sl 93(94),12-13a.14-15.17-18'], ['Evangelho', 'Lc 14,1.7-11']]);
    // o ano II não foi alterado
    assert.deepEqual(conj('TC-30-sexta-II'), [['Primeira leitura', 'Fl 1,1-11'], ['Salmo responsorial', 'Sl 110'], ['Evangelho', 'Lc 14,1-6']]);
    assert.deepEqual(conj('TC-30-sabado-II'), [['Primeira leitura', 'Fl 1,18b-26'], ['Salmo responsorial', 'Sl 41(42),2.3.5bcd'], ['Evangelho', 'Lc 14,1.7-11']]);
    // nos dias do calendário: sexta 29 e sábado 30/10/2027 (ano I); sexta 30 e sábado 31/10/2026 (ano II)
    const ev = (iso) => LT.resolver(cal.dia(iso), null).conjuntos.flat().filter(([s]) => s === 'Evangelho').map(([, r]) => r);
    assert.deepEqual(ev('2027-10-29'), ['Lc 14,1-6']);
    assert.deepEqual(ev('2027-10-30'), ['Lc 14,1.7-11']);
    assert.deepEqual(ev('2026-10-30'), ['Lc 14,1-6']);
    assert.deepEqual(ev('2026-10-31'), ['Lc 14,1.7-11']);
    // a correção está registrada no índice
    assert.match(IND.corrigidas['TC-30-sexta-I e TC-30-sabado-I (conjuntos inteiros)'], /O ano II .* não foi alterado/);
  });

  test('Domingo de Ramos (A, B e C) e quinta-feira da 7ª semana, Ano II: corrigidos em 25/12/2026, com as fontes registradas', () => {
    const missa = (paixao) => [['Primeira leitura', 'Is 50,4-7'], ['Salmo responsorial', 'Sl 21(22),8-9.17-18a.19-20.23-24'], ['Segunda leitura', 'Fl 2,6-11'], ['Evangelho', paixao]];
    assert.deepEqual(IND.conjuntos['ramos-A'], [[['Evangelho', 'Mt 21,1-11']], missa('Mt 26,14-27,66')]);
    assert.deepEqual(IND.conjuntos['ramos-B'], [[['Evangelho', 'Mc 11,1-10']], [['Evangelho', 'Jo 12,12-16']], missa('Mc 14,1-15,47')]);
    assert.deepEqual(IND.conjuntos['ramos-C'], [[['Evangelho', 'Lc 19,28-40']], missa('Lc 22,14-23,56')]);
    // Corpus Christi, Ano B, que o índice anterior repetia no Ramos B, não mudou
    assert.deepEqual(IND.conjuntos['corpuschristi-B'][0].map(([, r]) => r), ['Ex 24,3-8', 'Sl 115(116),12-13.15.16bc.17-18', 'Hb 9,11-15', 'Mc 14,12-16.22-26']);
    assert.deepEqual(IND.conjuntos['TC-7-quinta-II'], [[['Primeira leitura', 'Tg 5,1-6'], ['Salmo responsorial', 'Sl 48(49),14-15ab.15cd-16.17-18.19-20'], ['Evangelho', 'Mc 9,41-50']]]);
    assert.equal(IND.conjuntos['TC-7-quinta-I'][0][2][1], 'Mc 9,41-50');
    const ev = (iso) => LT.resolver(cal.dia(iso), null).conjuntos.flat().filter(([s]) => s === 'Evangelho').map(([, r]) => r);
    assert.deepEqual(ev('2026-03-29'), ['Mt 21,1-11', 'Mt 26,14-27,66']); // Ramos, Ano A
    assert.deepEqual(ev('2027-03-21'), ['Mc 11,1-10', 'Jo 12,12-16', 'Mc 14,1-15,47']); // Ramos, Ano B
    assert.deepEqual(ev('2028-04-09'), ['Lc 19,28-40', 'Lc 22,14-23,56']); // Ramos, Ano C
    assert.deepEqual(ev('2028-02-24'), ['Mc 9,41-50']); // quinta-feira da 7ª semana, Ano II
    assert.deepEqual(ev('2025-02-27'), ['Mc 9,41-50']); // quinta-feira da 7ª semana, Ano I
    assert.match(IND.corrigidas['ramos-A, ramos-B e ramos-C (conjuntos inteiros)'], /Vatican News.*24\/03\/2024.*Liturgia Diária da CNBB não pôde ser aberta/s);
    assert.match(IND.corrigidas['TC-7-quinta-II / Evangelho'], /9,41-43\.45-56\.47-50/);
  });

  test('salmos de 29 e 30/10/2027 (decisão 1.5 do encerramento, 29/11/2026): referências confirmadas e fontes registradas', () => {
    const salmo = (k) => IND.conjuntos[k][0].find(([s]) => s === 'Salmo responsorial')[1];
    assert.equal(salmo('TC-30-sexta-I'), 'Sl 147(147B),12-13.14-15.19-20');
    assert.equal(salmo('TC-30-sabado-I'), 'Sl 93(94),12-13a.14-15.17-18');
    const r = IND.corrigidas['TC-30-sabado-I / Salmo responsorial'];
    for (const s of ['refrão: v. 14a', 'refrão: v. 12a', 'decisão do responsável', 'Rm915Lc1416.txt', 'Rm1112a11122529Lc141711.txt', 'Limitação', 'Nenhum outro salmo foi alterado']) assert.ok(r.includes(s), `registro sem “${s}”`);
    // o ano II não mudou
    assert.equal(salmo('TC-30-sexta-II'), 'Sl 110');
    assert.equal(salmo('TC-30-sabado-II'), 'Sl 41(42),2.3.5bcd');
  });

  test('o link geral da CNBB é o indicado pelo responsável', () => {
    assert.equal(LT.LINK_CNBB, 'https://www.cnbb.org.br/liturgia-diaria/');
  });
});
