/**
 * Etapa 3 de São João Maria Vianney, tarefa 3-03: monta dados/homilias/vianney/distribuicao.json
 * a partir das decisões P1 a P10 aprovadas no estudo (estudo-distribuicao.json, tarefa 3-01) e do
 * quadro de títulos abaixo (como cada sermão aparece no catálogo do site). As entradas do índice
 * do site e o vianney/DISTRIBUICAO.md são gerados daqui por ferramentas/homilias/aplicar_distribuicao.mjs.
 *
 *   node ferramentas/homilias/vianney/montar_distribuicao.mjs           grava distribuicao.json
 *   node ferramentas/homilias/vianney/montar_distribuicao.mjs conferir  só confere (sai com 1 se diferir)
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { montar } from './estudo_distribuicao.mjs';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..', '..');
const V = path.join(RAIZ, 'dados', 'homilias', 'vianney');
export const ARQ = path.join(V, 'distribuicao.json');

/**
 * Título e ocasião no catálogo do site, tirados do cabeçalho da tradução (portugues/vNN.txt).
 * As linhas em caixa mista ficam como no cabeçalho (que segue a edição de referência); as que
 * estão todas em maiúsculas passam a caixa de frase. A página do sermão mostra o cabeçalho inteiro,
 * como está no texto. Ocasião null: o título não indica um dia (P8, P10).
 */
export const TITULOS = {
  v01: ['Sobre o Juízo final', null, 'Primeiro domingo do Advento'],
  v02: ['Sobre as verdades eternas', 'Segundo sermão', 'Primeiro domingo do Advento'],
  v03: ['Sobre o respeito humano', null, 'Segundo domingo do Advento'],
  v04: ['Sobre a Satisfação', null, 'Quarto domingo do Advento'],
  v05: ['Sobre o Mistério', null, 'Para o dia de Natal'],
  v06: ['Sobre o Mistério', 'Segundo sermão', 'Para o dia de Natal'],
  v07: ['Primeiro domingo do ano', null, 'Primeiro domingo do ano'],
  v08: ['Epifania', null, 'Epifania'],
  v09: ['Sobre o Matrimônio', null, 'Segundo domingo depois da Epifania'],
  v10: ['Sobre a oração de um pecador que não quer deixar o pecado', null, 'Terceiro domingo depois da Epifania'],
  v11: ['Sobre o inferno dos cristãos', null, 'Terceiro domingo depois da Epifania'],
  v12: ['Sobre os inimigos da nossa salvação', null, 'Quarto domingo depois da Epifania'],
  v13: ['Sobre a palavra de Deus', null, 'Sexagésima'],
  v14: ['Sobre a Penitência', null, 'Quarta-feira de Cinzas'],
  v15: ['Sobre as Tentações', null, 'Primeiro domingo da Quaresma'],
  v16: ['Sobre as Indulgências', null, 'Primeiro domingo da Quaresma'],
  v17: ['Sobre a esmola', null, 'Segundo domingo da Quaresma'],
  v18: ['Sobre a morte do pecador', 'Inacabado', 'Quarto domingo da Quaresma'],
  v19: ['Adiamento da Conversão', null, 'Quarto domingo da Quaresma'],
  v20: ['Sobre a Contrição', null, 'Domingo da Paixão'],
  v21: ['Quinta-feira Santa', null, 'Quinta-feira Santa'],
  v22: ['O pecado renova a paixão de Jesus Cristo', null, 'Sexta-feira Santa'],
  v23: ['Sobre a Confissão pascal', null, 'Domingo de Quasímodo'],
  v24: ['Sobre a Perseverança', null, 'Segundo domingo depois da Páscoa'],
  v25: ['Sobre as Aflições', null, 'Terceiro domingo depois da Páscoa'],
  v26: ['Sobre a Oração', null, 'Quinto domingo depois da Páscoa'],
  v27: ['Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas', null, null],
  v28: ['Para o dia da Ascensão', null, 'Para o dia da Ascensão'],
  v29: ['Corpus Christi', null, 'Corpus Christi'],
  v30: ['Sobre a santa Missa', null, 'Segundo domingo depois de Pentecostes'],
  v31: ['Sobre a misericórdia de Deus', null, 'Terceiro domingo depois de Pentecostes'],
  v32: ['Sobre a misericórdia de Deus para com o Pecador', null, 'Terceiro domingo depois de Pentecostes'],
  v33: ['Sobre a Esperança', null, 'Quarto domingo depois de Pentecostes'],
  v34: ['Sobre o segundo Mandamento de Deus', null, 'Quinto domingo depois de Pentecostes'],
  v35: ['Sobre a Comunhão', null, 'Sexto domingo depois de Pentecostes'],
  v36: ['Sobre a falsa e a verdadeira Virtude', null, 'Sétimo domingo depois de Pentecostes'],
  v37: ['Sobre a Mentira', null, 'Sétimo domingo depois de Pentecostes'],
  v38: ['Sobre a necessidade de fazer boas obras', null, 'Sétimo domingo depois de Pentecostes'],
  v39: ['Sobre o juízo particular', null, 'Oitavo domingo depois de Pentecostes'],
  v40: ['Sobre as lágrimas de Jesus Cristo', null, 'Nono domingo depois de Pentecostes'],
  v41: ['Sobre o Orgulho', null, 'Décimo domingo depois de Pentecostes'],
  v42: ['Sobre o Juízo temerário', null, 'Décimo primeiro domingo depois de Pentecostes'],
  v43: ['Sobre a Maledicência', null, 'Décimo primeiro domingo depois de Pentecostes'],
  v44: ['Sobre os pecados escondidos na confissão', null, 'Décimo primeiro domingo depois de Pentecostes'],
  v45: ['Sobre o primeiro Mandamento de Deus', null, 'Décimo segundo domingo depois de Pentecostes'],
  v46: ['Sobre o primeiro Mandamento de Deus', 'Segundo sermão', 'Décimo segundo domingo depois de Pentecostes'],
  v47: ['Sobre o amor do próximo', 'Terceiro sermão', 'Décimo segundo domingo depois de Pentecostes'],
  v48: ['Sobre a Absolvição', null, 'Décimo terceiro domingo depois de Pentecostes'],
  v49: ['Sobre o serviço de Deus', null, 'Décimo quarto domingo depois de Pentecostes'],
  v50: ['Sobre o Mundo', null, 'Décimo quarto domingo depois de Pentecostes'],
  v51: ['Sobre o pensamento da morte', null, 'Décimo quinto domingo depois de Pentecostes'],
  v52: ['Sobre a Humildade', null, 'Décimo sexto domingo depois de Pentecostes'],
  v53: ['Sobre o amor de Deus', null, 'Décimo sétimo domingo depois de Pentecostes'],
  v54: ['Sobre a Caridade', 'Fragmentos', 'Décimo sétimo domingo depois de Pentecostes'],
  v55: ['Sobre a pureza', null, 'Décimo sétimo domingo depois de Pentecostes'],
  v56: ['Sobre a Tibieza', null, 'Décimo oitavo domingo depois de Pentecostes'],
  v57: ['Sobre a Inveja', null, 'Décimo oitavo domingo depois de Pentecostes'],
  v58: ['Sobre a Impureza', null, 'Décimo nono domingo depois de Pentecostes'],
  v59: ['Dever dos pais para com os filhos', null, 'Vigésimo domingo depois de Pentecostes'],
  v60: ['Sobre a Embriaguez', null, 'Vigésimo domingo depois de Pentecostes'],
  v61: ['Sobre a Cólera', null, 'Vigésimo primeiro domingo depois de Pentecostes'],
  v62: ['Sobre a Restituição', null, 'Vigésimo segundo domingo depois de Pentecostes'],
  v63: ['Sobre a morte do justo', null, 'Vigésimo terceiro domingo depois de Pentecostes'],
  v64: ['Sobre a Cruz', null, '3 de maio — Invenção da Santa Cruz'],
  v65: ['Festa de São João Batista', null, '24 de junho — Festa de São João Batista'],
  v66: ['Sobre o martírio dos Macabeus', null, '1º de agosto'],
  v67: ['Sobre as grandezas de Maria', null, '15 de agosto — Festa da Assunção da Santa Virgem'],
  v68: ['Festa da Natividade da Santa Virgem', null, '8 de setembro — Festa da Natividade da Santa Virgem'],
  v69: ['Festa do Santo Rosário', null, 'Primeiro domingo de outubro — Festa do Santo Rosário'],
  v70: ['Festa dos Santos Anjos da Guarda', null, '2 de outubro — Festa dos Santos Anjos da Guarda'],
  v71: ['Sobre a Santidade', null, '1º de novembro — Festa de Todos os Santos'],
  v72: ['Sobre o culto dos Santos e das santas Imagens', 'Segundo sermão', 'Festa de Todos os Santos'],
  v73: ['Comemoração dos mortos', null, '2 de novembro — Comemoração dos mortos'],
  v74: ['Para o dia dos mortos', 'Outro sermão', 'Para o dia dos mortos'],
  v75: ['Para a festa do santo padroeiro', null, 'Para a festa do santo padroeiro'],
  v76: ['Do respeito que se deve ter nas igrejas', null, 'Para a festa da Dedicação'],
  v77: ['Sobre a religião', null, null],
  v78: ['Sobre a confirmação', null, null],
  v79: ['Sobre a extrema-unção', null, null],
  v80: ['Sobre o exame de consciência', null, null],
  v81: ['Sobre as qualidades da confissão', null, null],
  v82: ['Sobre o pecado mortal', null, null],
  v83: ['Sobre a comunhão indigna', null, null],
  v84: ['Sobre os deveres dos pais', null, null],
  v85: ['Sobre as indulgências', null, null],
};

/** Nota sobre o nome antigo do domingo (P2) e sobre as festas em outra data (P6, P9). */
const HISTORIA = {
  v20: 'No calendário antigo, o domingo da Paixão é o que vem antes do Domingo de Ramos: no calendário de hoje, o 5º domingo da Quaresma. Hoje, «Domingo da Paixão» é o nome do Domingo de Ramos.',
  v23: 'O domingo de Quasímodo é o domingo depois da Páscoa: no calendário de hoje, o 2º domingo da Páscoa (da Divina Misericórdia).',
  v24: 'O calendário antigo contava os domingos «depois da Páscoa»; o de hoje conta o próprio domingo da Páscoa como o 1º do tempo pascal. O 2º domingo depois da Páscoa é hoje o 3º domingo da Páscoa.',
  v25: 'O calendário antigo contava os domingos «depois da Páscoa»; o de hoje conta o próprio domingo da Páscoa como o 1º do tempo pascal. O 3º domingo depois da Páscoa é hoje o 4º domingo da Páscoa.',
  v26: 'O calendário antigo contava os domingos «depois da Páscoa»; o de hoje conta o próprio domingo da Páscoa como o 1º do tempo pascal. O 5º domingo depois da Páscoa é hoje o 6º domingo da Páscoa.',
  v69: 'O título põe a festa no primeiro domingo de outubro; hoje Nossa Senhora do Rosário se celebra em 7 de outubro.',
  v07: 'No calendário de hoje, o primeiro domingo de janeiro é quase sempre a Epifania do Senhor (no Brasil, no domingo entre 2 e 8 de janeiro); quando 1º de janeiro cai num domingo, é a solenidade de Santa Maria, Mãe de Deus.',
};

/** Motivo de ficar só no catálogo (P4, P5, P7, P8, P10). */
const MOTIVO = {
  P4: 'A Invenção da Santa Cruz (3 de maio, no título) não está no calendário de hoje; a Exaltação da Santa Cruz (14 de setembro) é outra festa. Decisão P4 do responsável.',
  P5: 'O martírio dos Macabeus (1º de agosto, no título) não tem celebração no calendário de hoje; nesse dia se celebra Santo Afonso Maria de Ligório. Decisão P5 do responsável.',
  P7: 'O sermão é para a festa da dedicação da igreja do lugar, que não tem data fixa no calendário; a Dedicação da Basílica do Latrão é outra celebração. Decisão P7 do responsável.',
  P8: { v27: 'O título não indica um dia; as Rogações e as Quatro Têmporas não estão no calendário de hoje. Decisão P8 do responsável.', v75: 'A festa do santo padroeiro muda de lugar para lugar, e o título não indica um dia. Decisão P8 do responsável.' },
  P10: 'O título não indica ocasião, e o sermão não é ligado a um dia só pelo assunto. Decisão P10 do responsável.',
};

export function montarDistribuicao() {
  const R = montar();
  if (R.erros.length) throw new Error('estudo com erros:\n  - ' + R.erros.join('\n  - '));
  const E = R.E;
  const DEC = Object.fromEntries(E.decisoes.map((d) => [d.id, d]));
  for (const p of E.decisoes_pendentes) if (DEC[p.id]?.opcao !== 'a') throw new Error(`${p.id}: esta montagem só conhece a opção (a), a aprovada`);
  const decisaoDe = (cod) => E.decisoes_pendentes.find((p) => p.sermoes.includes(cod))?.id ?? null;
  const LDI = JSON.parse(fs.readFileSync(path.join(RAIZ, 'dados', 'leituras', 'indice.json'), 'utf8'));
  const chavesDoDomingo = (base) => ['A', 'B', 'C'].map((a) => `${base}-${a}`).filter((k) => LDI.conjuntos[k]);
  const sermoes = R.sermoes.map((s, i) => {
    const [titulo, complemento, ocasiao] = TITULOS[s.codigo];
    const ed = s.inedito ? '1893' : '1883';
    const titulo1883 = ocasiao ? `Título na edição de ${ed}: «${ocasiao}».` : null;
    const d = decisaoDe(s.codigo);
    const x = {
      codigo: s.codigo, numero: i + 1, titulo, complemento_do_titulo: complemento, ocasiao, titulo_da_edicao: ed, inedito: s.inedito,
      classe: s.classe, decisao: d, situacao: 'calendario', liturgicas: [], biblicas: [],
    };
    const fund = (txt) => `${txt} Classe ${s.classe} do estudo${d ? `; decisão ${d} do responsável, opção (a)` : ''}.`;
    if (s.classe === 'A') {
      x.liturgicas.push({ celebracao: s.celebracao_de_hoje, descricao: titulo1883, fundamento: fund('A celebração do título existe no calendário de hoje.') });
    } else if (s.classe === 'B' || s.classe === 'B2') {
      const ks = chavesDoDomingo(s.celebracao_de_hoje);
      const alvo = ks.length ? { chaves: ks } : { celebracao: s.celebracao_de_hoje };
      x.liturgicas.push({ ...alvo, descricao: titulo1883, fundamento: fund(s.classe === 'B' ? 'O mesmo domingo, com o mesmo nome, nos três anos.' : 'O mesmo domingo no ano litúrgico, hoje com outro nome ou número, nos três anos.'), ...(HISTORIA[s.codigo] ? { observacao_historica: HISTORIA[s.codigo] } : {}) });
    } else if (s.classe === 'C') {
      const dia = R.dias[s.dia_antigo];
      for (const p of dia.plenas) x.biblicas.push({ leituras: p.chave, dia_antigo: s.dia_antigo, evangelho_do_dia_antigo: dia.evangelho });
      x.fundamento_biblico = fund(`Domingo que não existe mais; o Evangelho desse domingo no Missal Romano (${dia.evangelho}) é lido nestes dias, pelos limiares do site.`);
    } else if (d === 'P6') {
      x.liturgicas.push({ celebracao: 'NSRosario', descricao: titulo1883, fundamento: fund('A mesma festa em outra data.'), observacao_historica: HISTORIA.v69 });
    } else if (d === 'P9') {
      x.liturgicas.push({ primeiro_domingo_de_janeiro: true, descricao: titulo1883, fundamento: fund('O dia do título, o primeiro domingo do ano, existe hoje.'), observacao_historica: HISTORIA.v07 });
    } else {
      x.situacao = 'catalogo';
      x.motivo_catalogo = typeof MOTIVO[d] === 'string' ? MOTIVO[d] : MOTIVO[d][s.codigo];
    }
    if (!x.biblicas.length) delete x.biblicas;
    if (!x.liturgicas.length) delete x.liturgicas;
    return x;
  });
  return {
    _leia: [
      'Distribuição dos 85 sermões de São João Maria Vianney no calendário do site (Etapa 3, tarefa 3-03). Gerado por ferramentas/homilias/vianney/montar_distribuicao.mjs a partir das decisões aprovadas no estudo (estudo-distribuicao.json); não editar à mão.',
      'As entradas do índice do site (dados/homilias/indice.json) e o vianney/DISTRIBUICAO.md são gerados daqui por ferramentas/homilias/aplicar_distribuicao.mjs, que confere de novo cada correspondência.',
      "estado_da_publicacao: 'publicada' = as entradas aparecem no site; 'previa' = só com a prévia ligada (endereço com ?previa). Publicado por autorização expressa do responsável (publicacao).",
    ],
    etapa: 3, tarefa: '3-03',
    autorizacao: '«Autorizar prévia» (responsável, 2026-12-23), em resposta à pergunta «Autoriza a integração ao site (2-02) com a distribuição (3-03), em prévia?».',
    estado_da_publicacao: 'publicada',
    publicacao: {
      data: '2026-12-23',
      aprovacao: 'Autorização expressa do responsável («pode merger e publicar oficialmente», 2026-12-23), depois do relatório da prévia (2-02 e 3-03) e das telas do site em prévia.',
      estado_anterior: 'previa (23/12/2026, até a aprovação)',
      fora_da_publicacao: 'Os dois textos de abertura da edição de 1893 (aprovações e prefácio), traduzidos na Etapa 2, não entram no site: a integração cobriu os 85 sermões.',
    },
    criterio: E.criterio_do_responsavel,
    decisoes: E.decisoes.map((d) => ({ id: d.id, opcao: d.opcao })),
    criterios: { biblica_plena: { limiares: E.limiares_da_leitura } },
    sermoes,
  };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const txt = JSON.stringify(montarDistribuicao(), null, 1) + '\n';
  if (process.argv[2] === 'conferir') {
    const ok = fs.existsSync(ARQ) && fs.readFileSync(ARQ, 'utf8') === txt;
    console.log(ok ? 'distribuicao.json em dia' : 'ERRO distribuicao.json desatualizado: rode sem argumentos');
    process.exit(ok ? 0 : 1);
  }
  fs.writeFileSync(ARQ, txt);
  const D = JSON.parse(txt).sermoes;
  console.log(`distribuicao.json: ${D.length} sermões; ${D.filter((s) => s.situacao === 'calendario').length} no calendário, ${D.filter((s) => s.situacao === 'catalogo').length} só no catálogo; ${D.reduce((n, s) => n + (s.liturgicas?.length || 0), 0)} litúrgicas, ${D.reduce((n, s) => n + (s.biblicas?.length || 0), 0)} pela leitura`);
}
