# Revisão do tomo 2 pela edição de 1883 (Etapa 1B)

Concluída em 07/12/2026 e **aprovada pelo responsável em 11/12/2026**, com as decisões V7–V10 (abaixo), já aplicadas. Tudo no ramo de trabalho; nada foi publicado.

## O que foi feito

Mesmo método do tomo 1, já com as decisões V2–V6: os 22 sermões do tomo 2 (v23–v44, todos da edição de 1883) foram alinhados palavra por palavra com a digitalização de 1883, e **cada** diferença que sobrou depois do ruído do OCR foi conferida no recorte da página antes de ser decidida.

1. **Primeira passada** (`decisoes-tomo2.tsv`, `registro-tomo2.json`): 378 diferenças.
2. **Segunda passada** (`decisoes-tomo2-b.tsv`, `registro-tomo2-b.json`): 170 trocas curtas entre palavras reais (nous/vous, le/les, singular/plural…).
3. **Terceira verificação** (`decisoes-tomo2-c.tsv`, `registro-tomo2-c.json`): números de seção e estrutura: 9 correções.
4. **Quarta verificação** (`decisoes-tomo2-d.tsv`, `registro-tomo2-d.json`): revisão dos registros à procura de leituras do OCR aplicadas por engano: 4 correções (entre elas uma leitura da segunda passada, «(liés» por «dies» na epígrafe de v23, que foi desfeita).
5. **Notas e cabeçalhos de 1883** (`notas-tomo2.json`), decisões V3 e V4.

Nenhum item ficou em dúvida. Nos registros, «antes» guarda a leitura do texto de trabalho (1893), que fica como variante.

## Números

| | |
|---|---:|
| diferenças conferidas na imagem | 561 |
| trocadas pela leitura de 1883 (A, T, S) | 458 |
| mantidas: erro do OCR ou erro evidente de 1883 (M) | 77 |
| resolvidas junto com outra (X) | 26 |
| em dúvida | 0 |
| diferenças reais com 1883 antes da revisão (medida automática) | 582 |
| depois da revisão | 79, todas explicadas: capitulares, itálicos e letras que o OCR leu mal, e erros evidentes de 1883 não reproduzidos (decisão V5) |

Por sermão:

| sermão | título | conferidas | trocadas | mantidas | agrupadas | diferenças antes | depois |
|---|---|---:|---:|---:|---:|---:|---:|
| v23 | Sur la Confession pascale | 29 | 28 | 1 | 0 | 32 | 2 |
| v24 | Sur la Persévérance | 61 | 47 | 3 | 11 | 67 | 3 |
| v25 | Sur les Afflictions | 35 | 33 | 0 | 2 | 42 | 0 |
| v26 | Sur la Prière | 48 | 41 | 5 | 2 | 51 | 5 |
| v27 | Sur les Rogations, les Processions, l’Abstinence et les Quatre-Temps | 36 | 34 | 1 | 1 | 39 | 1 |
| v28 | POUR LE JOUR DE L’ASCENSION | 20 | 16 | 4 | 0 | 22 | 4 |
| v29 | FÊTE-DIEU | 21 | 19 | 2 | 0 | 20 | 3 |
| v30 | Sur la sainte Messe | 21 | 18 | 3 | 0 | 20 | 2 |
| v31 | Sur la miséricorde de Dieu | 35 | 29 | 4 | 2 | 41 | 4 |
| v32 | Sur la miséricorde de Dieu envers le Pécheur | 19 | 18 | 1 | 0 | 20 | 1 |
| v33 | Sur l’Espérance | 31 | 24 | 6 | 1 | 28 | 6 |
| v34 | Sur le deuxième Commandement de Dieu | 55 | 50 | 3 | 2 | 54 | 3 |
| v35 | Sur la Communion | 16 | 10 | 5 | 1 | 16 | 5 |
| v36 | Sur la fausse et vraie Vertu | 22 | 21 | 0 | 1 | 20 | 0 |
| v37 | Sur le Mensonge | 17 | 11 | 4 | 2 | 16 | 4 |
| v38 | Sur la nécessité de faire de bonnes œuvres | 17 | 14 | 3 | 0 | 17 | 3 |
| v39 | Sur le jugement particulier | 11 | 6 | 5 | 0 | 11 | 5 |
| v40 | Sur les larmes de Jésus-Christ | 8 | 6 | 2 | 0 | 8 | 2 |
| v41 | Sur l’Orgueil | 14 | 9 | 4 | 1 | 14 | 4 |
| v42 | Sur le Jugement téméraire | 14 | 7 | 7 | 0 | 14 | 7 |
| v43 | Sur la Médisance | 16 | 10 | 6 | 0 | 15 | 7 |
| v44 | Sur les péchés cachés en confession | 15 | 7 | 8 | 0 | 15 | 8 |

## Estrutura

- **v30**: a extração tinha posto no corpo do sermão a continuação de uma nota de 1883 (nota G bis, sobre os ministros do sacrifício), partindo o parágrafo 10 em cinco pedaços; o texto voltou para a nota e o parágrafo ficou inteiro.
- **v36**: parágrafo partido na virada de página, reunido; numeração das seções como em 1883.
- **Tomo 1**: a mesma verificação achou três parágrafos partidos pela extração (v01, v08, v13), reunidos (`decisoes-tomo1-d.tsv`).
- **Numeração das seções**: onde 1893 harmonizou os números (v24, v25, v26, v32, v34, v36), ficou a numeração de 1883.

## Notas e cabeçalhos de 1883 (decisões V3 e V4)

- As notas de 1883 do tomo 2 (os rodapés e as 10 notas do fim do volume: A, B, E, G, G bis, H, J, O, O bis, P) foram conferidas na imagem e têm o texto de 1883, com «le Vénérable». São 39, listadas com o texto em `notas-tomo2.json` («notas_1883»).
- Faltavam duas: o rodapé de v33 «Marques, preuves.» (explica «montres») e a nota G bis de v30, cuja chamada estava sem nota; ambas acrescentadas.
- Em v30, no ponto «péché mortel», 1883 tem o rodapé «Lorsque la messe est d’obligation.» e, no fim do volume, a nota H; o texto de trabalho tinha só o comentário. Ficaram as duas notas, lado a lado.
- Depois da aprovação, uma nova conferência página por página dos rodapés de 1883 achou mais um, que não estava na lista: v36, na chamada «brûlé à l’heure même», 1883 tem «Tiré des Pères du désert.» (p. 283 do PDF) e o texto de trabalho tinha a nota de 1893 «Vie des pères du désert, t. 1er, p.256.». Ficou a de 1883 (V3); a de 1893 está registrada como variante.
- Cabeçalhos de 1883 em todos os sermões; o de 1893 fica no catálogo (`cabecalho_1893`).

## Decisões do responsável (11/12/2026)

1. **V7 — v24, plano com três meios**: fica o texto de 1883 («J’en trouve trois principaux…»); a leitura de 1893 («cinq principaux», com a lista de cinco) fica só como variante (`registro-tomo2.json` e `notas-tomo2.json`, «variantes_1893»).
2. **V8 — v35, nome em branco**: o texto conserva «saint .....», como em 1883. Uma nota do projeto, marcada como tal (`@nota N projeto`), informa que a edição de 1893 traz «saint Cyrille d’Alexandrie». A leitura de 1893 vem da transcrição de trabalho dessa edição.
3. **V9 — Referências de rodapé diferentes**: ficam as de 1883 — v30 «Rodriguez, t. III, p. 73» (1893: p. 573) e v41 «p. 313, tom. IV» (1893: p. 213, tome III). As divergências estão registradas (`notas-tomo2.json`, «variantes_1893») sem decidir qual está certa: a obra de Rodriguez, na edição citada, não foi consultada, e por isso não se pode dizer qual página ou tomo é o correto.
4. **V10 — Notas que só existem em 1893**: ficam todas, como notas de rodapé, com a origem no cabeçalho (`@nota N 1893`), para serem mostradas com a indicação «Edição de 1893»; a lista com o texto de cada uma está em `notas-tomo2.json` («notas_1893»). No tomo 2: 285 notas, 39 de 1883, 245 só de 1893 e 1 do projeto. Entre as de 1893 está a de v27 «Saint Ambroise… (Note du Saint)», que em 1883 é rodapé de v30 e não aparece em v27. O texto dessas notas vem da transcrição de trabalho da edição de 1893 e não foi conferido com a impressão de 1893 (mesma limitação da decisão V1). A única exceção à regra de manter (o comentário sobre o «Miracle des Billettes») está no tomo 1, v21 (ver `RELATORIO-TOMO1.md`).

## Achado para a Etapa 1C2

Erros de digitação «!» por «1» nas epígrafes de v68 («!6») e v76 («!2»), como os já corrigidos em v11 e v29.

## Depois da aprovação: parênteses de 1883 (decisão V11)

Em 11/12/2026, na aprovação da Etapa 1C1, o responsável decidiu repor nos quatro tomos os parênteses que a edição de 1883 imprime e que o texto de trabalho não tem. A passada foi própria, separada da revisão das palavras, e cada ocorrência foi conferida na imagem. Neste tomo: 679 repostos e 32 que já estavam no texto. Há ainda 2 parênteses sem par em 1883 (v23 e v26), reproduzidos como impressos, cada um com nota do projeto (opção b, decidida pelo responsável em 11/12/2026). Registro em `parenteses-tomo2.json`; relatório em `RELATORIO-PARENTESES.md`. As decisões desta etapa não mudaram.

Em 12/12/2026, pela política de pontuação aprovada pelo responsável (opção 1: pontuação de 1883, sem restaurar hífens, maiúsculas ou grafia), três sinais de pontuação deste tomo passaram à leitura de 1883, cada um conferido de novo na imagem: v27 «Nous (devons nous) exciter» (sem a vírgula do texto de trabalho), v43 «enfant ; mais» (sem a vírgula antes do ponto e vírgula) e v43 «(je ne veux pas dire, qu’il» (com a vírgula de 1883). Registro em `pontuacao-1883.json`. Ficaram adiados os hífens de v28 «(non-)seulement» e v42 «croyez-(vous que)».
