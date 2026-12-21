# Parênteses da edição de 1883 (decisão V11)

Passada própria nos quatro tomos, feita em 11/12/2026, depois da aprovação da Etapa 1C1. Ela foi separada da revisão das palavras, para não misturar as duas coisas. Abrange os 77 sermões da edição de 1883; os 8 inéditos de 1893 ficam de fora, porque não existem em 1883. Tudo está no ramo de trabalho; nada foi publicado.

## O que a passada afirma e o que não afirma

O prefácio de 1883 (tomo 1, p. 15 do PDF) diz: «Un grand nombre de phrases étaient incomplètes ; on a indiqué le mot absent, que l’on a écrit entre parenthèses, ou bien l’on a mis des points suspensifs, quand le vrai sens n’a pu être trouvé.» Segundo o prefácio, portanto, em determinados casos os parênteses indicam palavras acrescentadas pelos editores.

- **O que foi feito.** A passada reproduz os parênteses tal como a edição de 1883 os imprime. É uma afirmação documental: «assim está em 1883».
- **O que não se afirma.** Não se afirma que cada palavra entre parênteses foi acrescentada pelos editores. Nenhum parêntese foi deixado de fora por parecer um aparte do próprio autor, como «(ou du moins ils doivent savoir)», em v50, ou o longo «(je ne veux pas dire un chrétien lâche, …)», em v77.
- **Origem da diferença.** O texto de trabalho é uma transcrição da edição de 1893 e não tem a maior parte desses parênteses. Sem uma digitalização de 1893 não se sabe se eles faltam na própria edição de 1893 ou só na transcrição.
- **O que não foi tocado.** A camada recebida de 1893 (as notas só de 1893 e as variantes registradas) não foi alterada. Os parênteses repostos não tocaram em nenhuma chamada de nota. Só nos quatro sinais sem par (ver abaixo) entrou uma nota do projeto; por isso as notas desses quatro sermões (v23, v26, v45, v48) foram renumeradas, com o mesmo texto e na mesma ordem.

## Método

1. **Levantamento** (`ferramentas/homilias/vianney/parenteses_1883.py levantar`). Foram reunidas as palavras entre parênteses do corpo de 1883: epígrafe e parágrafos, sem os rodapés e sem as chamadas de nota «(1)», «(2)»…
   - As palavras vêm do OCR da digitalização, alinhado palavra por palavra com o texto de trabalho.
   - Um **segundo OCR** (tesseract, francês, 300 dpi) leu todas as páginas dos quatro tomos para achar parênteses que o primeiro não leu.
   - Cada ponto virou um item com uma proposta: o trecho do texto de trabalho com os parênteses de 1883.
2. **Conferência na imagem.** Cada item foi visto no recorte da página de 1883, em folhas de conferência com a proposta ao lado. Os casos difíceis foram vistos num recorte ampliado. A contagem automática não foi usada como resultado.
3. **Decisões** (`parenteses-tomoN.tsv`), uma linha por item:
   - A: parênteses repostos como na proposta;
   - T: trecho tirado da imagem;
   - P: os parênteses já estavam no texto de trabalho;
   - N: não há parêntese de 1883 no ponto (o OCR leu um ornamento de capitular, um «»», um itálico…);
   - F: fora desta passada;
   - X: resolvido com outro item;
   - U: sinal sem par em 1883, reproduzido como está impresso, com nota do projeto (decisão do responsável);
   - D: em dúvida, não aplicado (nenhum ficou nesse estado).
4. **Aplicação** (`parenteses_1883.py aplicar`). A ferramenta só aplica se:
   - o texto não mudou desde o levantamento;
   - a proposta A não muda nada além de parênteses;
   - nenhuma chamada de nota foi tocada (na ação U, o trecho só ganha o sinal, com o espaço que 1883 imprime junto dele, e a chamada da nota do projeto);
   - dois itens não mexem no mesmo ponto.
5. **Registro** (`parenteses-tomoN.json`). Para cada item: tomo (no nome do arquivo), sermão, bloco, página do PDF de 1883, leitura do OCR, ação, trecho **antes** (texto de trabalho), trecho **depois** (como ficou) e motivo. O catálogo registra por sermão os parênteses repostos e os que já estavam (`parenteses_1883`).

### Critério de pontuação usado na passada (11/12/2026)

- **Seguem 1883:** os parênteses e a pontuação colada a eles por dentro, por exemplo «(à moi.)», «(du moins en apparence,)», «(inspirait.)», «(pendant les offices ?)».
  - Quando essa pontuação de 1883 substitui a do texto de trabalho no mesmo ponto, fica a de 1883. São dois casos, conferidos na imagem: v01 «malheur à moi ! Une pierre» passou a «malheur (à moi.) Une pierre»; v03 «priez aussi,du moins…» passou a «priez aussi, (du moins … devoirs.)». Nesse caso o texto de trabalho tinha só o parêntese de fechamento.
- **Não foram aplicadas** nesta passada:
  - as diferenças de palavras;
  - as de grafia (hífens, maiúsculas);
  - as de pontuação fora desse ponto, mesmo dentro do trecho entre parênteses.
  - Ficam listadas abaixo para decisão ou para a 1C3.
- **Pontuação de fora:** a do texto de trabalho, antes e depois dos parênteses, foi mantida.
- **Espaços:** o texto de trabalho põe espaço antes de «?», «!», «;» e «:»; esse costume foi mantido.

### Política de pontuação aprovada depois da passada (opção 1, 12/12/2026)

Depois da passada, o responsável aprovou a opção 1 entre as três apresentadas. A regra é:

- seguir a edição de 1883 na pontuação textual;
- seguir 1883 na pontuação interna aos parênteses, inclusive na posição dos sinais;
- não restaurar automaticamente hífens, capitalização ou particularidades ortográficas;
- manter a revisão lexical e ortográfica separada;
- não fazer harmonizações conjecturais nem correções silenciosas.

A fidelidade documental à edição de 1883 continua sendo a prioridade. Hífens e maiúsculas ficam fora porque a revisão das palavras dos tomos 1–3 não aplicou nenhuma diferença só de hífen (o texto tem 69 «non seulement» sem hífen): restaurá-los só dentro dos parênteses deixaria a grafia desigual. Foram aplicadas só as quatro correções autorizadas (seção «Correções de pontuação de 1883» abaixo); as demais divergências ficaram adiadas.

## Resultado: parênteses achados e conferidos

| tomo | itens conferidos | repostos (A, T) | já no texto (P) | não são parênteses de 1883 (N) | fora (F) | com outro (X) | sem par, com nota (U) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 216 | 163 | 43 | 9 | 1 | 0 | 0 |
| 2 | 729 | 679 | 32 | 14 | 0 | 2 | 2 |
| 3 | 374 | 346 | 21 | 5 | 0 | 0 | 2 |
| 4 | 116 | 99 | 13 | 4 | 0 | 0 | 0 |
| **total** | **1.435** | **1.287** | **109** | **32** | **1** | **2** | **4** |

Nenhum item ficou em dúvida (D).

**Limites destes números.**

- São os parênteses que os dois OCR acharam e que foram conferidos na imagem. Um parêntese que nenhum dos dois leu pode ter escapado, por isso estes números não são uma contagem definitiva dos parênteses de 1883.
- A estimativa automática anterior (cerca de 1.275: 160, 676, 343, 96) também não é uma contagem definitiva.
- O segundo OCR levantou 8 pontos que o primeiro não tinha. Conferidos na imagem, nenhum era um parêntese novo:
  - ornamentos de capitular, um itálico e letras lidas como parêntese (N);
  - uma referência de epígrafe já entre parênteses no texto (P);
  - dois pontos que eram os parênteses de outros itens, lidos na linha errada (X).

Parênteses repostos por sermão (os 0 são sermões sem nenhum a repor):

| tomo | sermões |
|---|---|
| 1 | v01 16, v02 0, v03 6, v04 4, v05 1, v06 0, v07 7, v08 5, v09 13, v10 6, v11 9, v12 1, v13 5, v15 19, v16 5, v18 3, v19 12, v20 34, v21 17, v22 0 |
| 2 | v23 46, v24 32, v25 22, v26 22, v27 23, v28 58, v29 30, v30 22, v31 26, v32 8, v33 20, v34 46, v35 25, v36 19, v37 21, v38 25, v39 29, v40 44, v41 19, v42 35, v43 23, v44 84 |
| 3 | v45 25, v46 33, v47 17, v48 28, v49 22, v50 36, v51 34, v52 25, v53 28, v54 26, v55 31, v56 14, v57 8, v58 3, v59 1, v60 3, v61 8, v62 0, v63 4 |
| 4 | v64 2, v65 0, v66 8, v67 5, v68 5, v69 3, v70 5, v71 4, v72 4, v73 2, v74 5, v75 13, v76 14, v77 11, v78 11, v79 7 |

## Parênteses sem par em 1883 (decisão do responsável, opção b)

Em quatro pontos, a edição de 1883 imprime só um dos dois sinais. Foram apresentadas três opções: (a) deixar o texto sem o sinal; (b) reproduzir o sinal como está impresso, com uma nota do projeto; (c) completar o par num ponto escolhido pelo projeto. Em 11/12/2026 o responsável decidiu pela **(b)** nos quatro pontos.

O sinal foi reproduzido exatamente onde 1883 o imprime, e nada mais mudou no trecho. A chamada da nota do projeto fica logo depois do sinal. Não se indica onde o parêntese se fecharia ou se abriria.

| item | página (PDF) | 1883 | como ficou | nota |
|---|---:|---|---|---:|
| v23-p012 | 12 | abre «(et de suivre, le chemin qui conduit au ciel…» e não fecha | «de Dieu, ([^1]et de suivre» | 1 |
| v26-p009 | 73 | abre «(de ce que, quoique bien misérables…» e não fecha | «de confiance, ([^1]de ce que,» | 1 |
| v45-p022 | 25 | «laisser passer plus d’) un an»: fecha sem ter aberto | «plus d’)[^24] un an,» | 24 |
| v48-p025 | 94 | abre «(ceux qui sont scandaleux;» e não fecha | «à ([^15]ceux qui sont» | 15 |

- **Texto das notas.**
  - Para «(»: «Nota do projeto: assim na edição de 1883, que abre aqui um parêntese e não o fecha. O sinal é reproduzido como está impresso; não se indica onde se fecharia.»
  - Para «)»: «Nota do projeto: assim na edição de 1883, que fecha aqui um parêntese sem o ter aberto. O sinal é reproduzido como está impresso; não se indica onde se abriria.»
  - As quatro notas estão em `notas-tomo2.json` e `notas-tomo3.json` («notas_projeto», decisão V11) e no texto com a origem «projeto».
- **v26.** Só o parêntese de «(de ce que» não tem par. O parêntese seguinte da mesma página, «(nous le verrons)», fecha-se na linha de baixo, e foi reposto como par (item v26-p010). A imagem foi conferida de novo em 11/12/2026.
- **v48.** O item anterior do mesmo sermão (2°) tem «l’absolution (à ceux)», fechado, e foi reposto como par.
- **v45.** O espaço depois do sinal é o da impressão («d’) un an»).

## Diferenças vistas durante a passada

Diferenças de palavras, grafia ou pontuação percebidas nas imagens durante a conferência dos parênteses. Não são parênteses, por isso ficaram fora desta passada e foram listadas para a 1C3 ou para decisão. Em 12/12/2026, pela política de pontuação (opção 1), quatro foram aplicadas, cada uma conferida de novo na imagem (marcadas «aplicada»); as outras continuam adiadas (marcadas «adiada»).

- v01 (tomo 1, aprovado): 1883 «où vous (serez) la victime de ma colère»; texto de trabalho «les victimes». **Adiada:** divergência textual, para a revisão lexical (1C3).
- v21: 1883 «(non-seulement)», com hífen; texto de trabalho «non seulement». **Adiada:** hífen, não restaurado automaticamente (revisão ortográfica).
- v27: 1883 «Nous (devons nous) exciter», sem vírgula; texto de trabalho «devons, nous». **Aplicada** (v27-pt1): ficou «Nous (devons nous) exciter».
- v28: 1883 «(non-)seulement», com hífen dentro do parêntese; texto de trabalho «non seulement». Ficou «(non) seulement». **Adiada:** hífen, não restaurado automaticamente (revisão ortográfica).
- v42: 1883 «croyez-(vous que)», com hífen; texto de trabalho «croyez vous que». **Adiada:** hífen, não restaurado automaticamente (revisão ortográfica).
- v43: o texto de trabalho tem «enfant, ; mais» (vírgula e ponto e vírgula); 1883 «enfant; mais». **Aplicada** (v43-pt1): ficou «enfant ; mais».
- v43: 1883 «dire, qu’il», com vírgula, dentro do parêntese longo; texto de trabalho «dire qu’il». **Aplicada** (v43-pt2): ficou «(je ne veux pas dire, qu’il».
- v55: epígrafe, 1883 «(S. Matth., v, 8.)»; texto de trabalho «(S Matth., V, 8.)». **Aplicada** (v55-pt1), só a pontuação: ficou «(S. Matth., V, 8.)»; a maiúscula «V» não foi trocada.
- v71: epígrafe, 1883 «(Lévit., xix, 2.)»; texto de trabalho «XIXX» (tomo 4: entra na 1C2). **Adiada:** tomo 4. Decisão V12 (12/12/2026): na tarefa 1C2-07, restaurar integralmente «(Lévit., xix, 2.)», conferida a imagem.
- v76: 1883 «(divine), ô qu’elle»; texto de trabalho «(divine), oh ! qu’elle» (tomo 4). **Adiada:** tomo 4.
- v77: 1883 «d’un voisin, se prêtera», dentro do parêntese longo; texto de trabalho sem a vírgula (tomo 4). **Adiada:** fica para a revisão do tomo 4 (Etapa 1C2).
- v04 (item F): a referência «(Dan. IV, 24).» está no corpo de 1883; no texto de trabalho ela é a nota de 1893 [^4]. A camada de 1893 foi preservada. O parêntese solto do texto de trabalho («aumône [^4]). ”») fica para a 1C3. **Adiada:** referência bíblica e chamada de nota (1C3).

## Correções de pontuação de 1883 (opção 1)

Aplicadas em 12/12/2026, depois da aprovação da política de pontuação. Antes de cada uma, o trecho foi localizado no texto e a leitura de 1883 foi conferida de novo na imagem da página, também num recorte ampliado. Registro em `pontuacao-1883.json`; decisões em `pontuacao-1883.tsv`.

| id | sermão | página (PDF) | antes | 1883 | depois |
|---|---|---:|---|---|---|
| v27-pt1 | v27 | 96 | Nous (devons, nous) exciter | Nous (devons nous) exciter | Nous (devons nous) exciter |
| v43-pt1 | v43 | 435 | cet enfant, ; mais | cet enfant; mais | cet enfant ; mais |
| v43-pt2 | v43 | 444 | (je ne veux pas dire qu’il ne faut | (je ne veux pas dire, qu’il ne faut | (je ne veux pas dire, qu’il ne faut |
| v55-pt1 | v55 | 229 | (S Matth., V, 8.) | (S. Matth., v, 8.) | (S. Matth., V, 8.) |

- **Só pontuação.** Cada troca é um único sinal: duas vírgulas tiradas (v27, v43-pt1), uma vírgula posta (v43-pt2) e um ponto posto (v55). A ferramenta recusa a troca se mudar letras, maiúsculas, hífens, apóstrofos, algarismos ou chamadas de nota.
- **Espaços e maiúsculas.** Seguem o texto de trabalho, como manda a regra. Em v43-pt1 fica o espaço antes de «;», como em todo o texto. Em v55 fica «V»; o «v» minúsculo de 1883 não foi aplicado.
- **Espaçamento tipográfico.** A política preserva o espaçamento tipográfico geral do projeto (espaço antes de «;», «:», «?» e «!»). Segue 1883 no sinal de pontuação e na sua posição, não no espaçamento; por isso a reprodução não é tipograficamente literal (v43: 1883 «enfant; mais», texto «enfant ; mais»).
- **Aprovação.** Em 12/12/2026 o responsável aprovou a execução e a considerou encerrada, com uma ressalva tipográfica em v43-pt1: o espaço antes de «;» segue o costume do projeto. Isso não altera o sinal de pontuação.
- **O que não mudou.** As notas e chamadas de nota desses sermões ficaram iguais; a camada de 1893 não foi tocada. Os registros dos parênteses (`parenteses-tomoN.json`) ficaram como estavam: o «depois» de v27-p008, v43-p011 e v43-p021 é o trecho logo depois da passada dos parênteses, antes desta correção.

## Nota metodológica para o site (texto proposto)

Para usar quando houver publicação. Nada foi alterado no site.

> Os parênteses do texto francês reproduzem os da edição de 1883. Segundo o prefácio dessa edição, os editores indicaram entre parênteses, em determinados casos, a palavra que faltava nas frases incompletas dos manuscritos («on a indiqué le mot absent, que l’on a écrit entre parenthèses»). Não se afirma que cada ocorrência, individualmente, seja um acréscimo dos editores.

## Limitações

- **OCR.** O levantamento depende do que os dois OCR leram. Pontos difíceis para ambos são, por exemplo, parênteses gastos na impressão, palavras cortadas no fim da linha e as primeiras linhas junto das capitulares ornamentadas.
- **Conferência.** A conferência na imagem foi feita pelo projeto, como nas etapas 1A–1C1. Ela não substitui uma verificação filológica independente.
- **Arquivos fora do repositório.** As folhas de conferência e o resultado do segundo OCR não estão no repositório. O comando `levantar` refaz o levantamento; o segundo OCR leva algumas horas.

## Arquivos

- `parenteses-tomo1.tsv` … `parenteses-tomo4.tsv`: decisões.
- `parenteses-tomo1.json` … `parenteses-tomo4.json`: registro.
- `pontuacao-1883.tsv` e `pontuacao-1883.json`: decisões e registro das correções de pontuação (opção 1).
- `../catalogo.json`: campo `parenteses_1883` de cada sermão de 1883; campo `pontuacao_1883` de v27, v43 e v55.
- `ferramentas/homilias/vianney/parenteses_1883.py`: levantamento, segundo OCR, aplicação dos parênteses e das correções de pontuação (`pontuacao`, depois de `aplicar`).
