# Revisão do tomo 2 pela edição de 1883 (Etapa 1B)

Concluída em 07/12/2026, no ramo de trabalho; nada foi publicado. Falta a aprovação do responsável antes dos tomos 3 e 4 (Etapa 1C).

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

- As 38 notas de 1883 do tomo 2 (28 rodapés e as 10 notas do fim do volume: A, B, E, G, G bis, H, J, O, O bis, P) foram conferidas na imagem e têm o texto de 1883, com «le Vénérable».
- Faltavam duas: o rodapé de v33 «Marques, preuves.» (explica «montres») e a nota G bis de v30, cuja chamada estava sem nota; ambas acrescentadas.
- Em v30, no ponto «péché mortel», 1883 tem o rodapé «Lorsque la messe est d’obligation.» e, no fim do volume, a nota H; o texto de trabalho tinha só o comentário. Ficaram as duas notas, lado a lado.
- Cabeçalhos de 1883 em todos os sermões; o de 1893 fica no catálogo (`cabecalho_1893`).

## Para o responsável decidir

1. **v24, plano e numeração**: em 1883 o plano anuncia três meios de perseverar (prière, fuite des mauvaises compagnies, sacrements), mas o corpo desenvolve cinco, com números irregulares; 1893 harmonizou («cinq principaux», I a V). Ficou o texto de 1883. Recomendação: manter 1883.
2. **v35, nome em branco**: 1883 imprime «écoutez saint ..... qui nous dit»; 1893 completa «saint Cyrille d’Alexandrie». Ficou 1883 (a forma de 1893 está no registro). Recomendação: manter 1883 e acrescentar uma nota editorial do projeto com a identificação de 1893, marcada como tal.
3. **Referências diferentes nos rodapés**: v30 «Rodriguez, t. III, p. 73» (1893: p. 573) e v41 «p. 313, tom. IV» (1893: p. 213, tome III). Ficou 1883, porque não se pode dizer qual está certo sem o livro de Rodriguez. Recomendação: manter 1883.
4. **Notas que só existem em 1893** (pendente desde o tomo 1): inclui v27 «Saint Ambroise… (Note du Saint)», que em 1883 é rodapé de v30 e não aparece em v27.

## Achado para a Etapa 1C

Erros de digitação «!» por «1» nas epígrafes de v68 («!6») e v76 («!2»), como os já corrigidos em v11 e v29.
