# Revisão do tomo 4 pela edição de 1883 (Etapa 1C2)

Feita de 12 a 15/12/2026, tarefa por tarefa, cada uma com autorização própria do responsável (plano de 16 tarefas em `registro-editorial.json`, 1C2). Este relatório é a tarefa 1C2-15; a 1C2-16 é a avaliação do responsável. Tudo no ramo de trabalho; nada foi publicado, e `main` não mudou.

## O que foi feito

O tomo 4 de 1883 tem 16 sermões (v64–v79). Os outros 6 sermões do tomo 4 do projeto (v80–v85) não estão em 1883 e só foram tocados nas epígrafes (V19) e nas marcas de origem das notas (V10); ficam com a ressalva V1.

1. **Levantamento** (1C2-02, `levantamento-tomo4.json`, `LEVANTAMENTO-TOMO4.md`): o texto foi alinhado com duas leituras da digitalização de 1883 (a camada de texto do PDF e o OCR da passada dos parênteses). 1114 diferenças acusadas; 874 a conferir na imagem (palavras 146, estrutura 10, chamadas 2, pontuação 418, hífens 150, ortografia 148). Os 112 parênteses da V11 (99 repostos, 13 que já estavam) ficaram fora da contagem.
2. **Primeira passada** (1C2-03 conferência, 1C2-04 aplicação; `decisoes-tomo4.tsv`, `registro-tomo4.json`): 88 itens vistos na imagem: 37 de palavras e os 51 hífens no meio da palavra (V14). 74 alterações.
3. **Segunda passada** (1C2-05; `decisoes-tomo4-b.tsv`, `conferencia-tomo4-b.json`, `registro-tomo4-b.json`): 123 itens (trocas curtas, acentos que distinguem palavras, palavras juntas ou separadas). 83 alterações.
4. **Estrutura e epígrafes** (1C2-06; `registro-tomo4-c.json`, `epigrafes-tomo4.json`): números de seção, os dois trechos de estrutura de v64 e v74 (V17) e as epígrafes (V15, V19).
5. **Divergências adiadas da V11** (1C2-07; `registro-tomo4-d.json`): v71, v76, v77.
6. **Revisão dos registros** (1C2-08; `revisao-registros-tomo4.json`): as 165 alterações aplicadas até ali passaram por uma triagem automática; as 40 marcadas foram vistas de novo na imagem ampliada. Nenhum erro.
7. **Notas de 1883** (1C2-09; `notas-tomo4.json`, `registro-notas-tomo4.json`, decisões V3 e V20).
8. **Cabeçalhos de 1883** (1C2-10; `cabecalhos-tomo4.json`, V4).
9. **Chamadas de nota** (1C2-11; `chamadas-tomo4.json`, `registro-chamadas-tomo4.json`).
10. **Origem das notas** (1C2-12; `origem-notas-tomo4.json`, V10): cada uma das 314 notas de v64–v85 com a marca `1883` ou `1893`.
11. **Catálogo e medida final** (1C2-13; `medida-tomo4.json`, V18).
12. **Auditoria dos diffs e testes** (1C2-14; `auditoria-tomo4.json`).
13. **Correção dos 8 algarismos no lugar de letras** (na 1C2-15, autorizada pelo responsável; `decisoes-tomo4-e.tsv`, `registro-tomo4-e.json`).

Nos registros, «antes» guarda a leitura do texto de trabalho (transcrição de 1893), que fica como variante. Nenhum item ficou em dúvida.

## Números

| | |
|---|---:|
| itens de palavras, hífens e estrutura conferidos na imagem e decididos | 227 |
| trocados pela leitura de 1883 (A, T, S) | 122 |
| hífens de corte de linha tirados (H, V14) | 51 |
| mantidos: erro do OCR ou erro evidente de 1883 (M; 13 pela V5) | 51 |
| remetidos a outra tarefa (R) e resolvidos lá | 3 |
| em dúvida | 0 |
| trechos do corpo mudados por essas decisões | 173 |
| epígrafes em bloco próprio | 21 (16 de 1883, V15; 5 dos inéditos, V19) |
| cabeçalhos passados à forma de 1883 | 9 de 16 (7 já iguais) |
| notas de 1883 | 34: 23 com o texto de 1883, 6 já iguais, 5 incluídas |
| chamadas de nota mudadas | 6 decisões (7 trechos); 3 mantidas |
| notas com a marca de origem | 314 (1883: 34; 1893: 280) |
| diferenças com 1883 acusadas pelo levantamento, antes da revisão | 1114 |
| depois da revisão | 980, todas explicadas (abaixo, «Medida final») |

Por sermão (conferidas: itens decididos nas passadas, na 1C2-06, na 1C2-07 e na correção dos algarismos; diferenças: as acusadas pelo levantamento):

| sermão | título | conferidas | trocadas | hífens | mantidas | remetidas | diferenças antes | depois | vistas na imagem |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v64 | Sur la Croix | 16 | 9 | 4 | 2 | 1 | 109 | 104 | 10 |
| v65 | FÊTE DE SAINT JEAN-BAPTISTE | 17 | 11 | 3 | 3 | 0 | 83 | 72 | 7 |
| v66 | SUR LE MARTYRE DES MACHABÉES | 15 | 8 | 5 | 2 | 0 | 66 | 56 | 5 |
| v67 | Sur les grandeurs de Marie | 8 | 6 | 1 | 1 | 0 | 50 | 45 | 4 |
| v68 | FÊTE DE LA NATIVITÉ DE LA SAINTE VIERGE | 12 | 6 | 2 | 4 | 0 | 61 | 56 | 7 |
| v69 | FÊTE DU SAINT ROSAIRE | 16 | 7 | 4 | 5 | 0 | 61 | 52 | 7 |
| v70 | FÊTE DES SAINTS ANGES GARDIENS | 15 | 9 | 4 | 2 | 0 | 74 | 63 | 4 |
| v71 | Sur la Sainteté | 9 | 5 | 3 | 1 | 0 | 49 | 43 | 3 |
| v72 | Sur le culte des Saints et des saintes Images | 10 | 6 | 3 | 1 | 0 | 59 | 50 | 5 |
| v73 | COMMÉMORATION DES MORTS | 18 | 7 | 4 | 7 | 0 | 91 | 82 | 10 |
| v74 | POUR LE JOUR DES MORTS | 14 | 8 | 3 | 2 | 1 | 51 | 45 | 7 |
| v75 | POUR LA FÊTE DU SAINT PATRON | 15 | 7 | 5 | 3 | 0 | 73 | 62 | 6 |
| v76 | Du respect que l’on doit avoir dans les églises | 25 | 15 | 2 | 7 | 1 | 97 | 80 | 8 |
| v77 | SUR LA RELIGION | 13 | 6 | 4 | 3 | 0 | 58 | 50 | 5 |
| v78 | SUR LA CONFIRMATION | 7 | 3 | 1 | 3 | 0 | 53 | 51 | 6 |
| v79 | SUR L’EXTRÊME-ONCTION | 17 | 9 | 3 | 5 | 0 | 79 | 69 | 9 |
| **total** | | **227** | **122** | **51** | **51** | **3** | **1114** | **980** | **103** |

Leituras de 1883 que merecem nota, aplicadas:

- **v72**: 1883 deixa em branco o nome do mosteiro: «monastère de..... où» (p. 166); 1893 completou «de Saint Séride».
- **v66**: «ne l’avaient pas chassé.» (p. 65), trecho inteiro trocado por decisão do responsável, para não juntar formas de 1883 e de 1893.
- **v71**: na epígrafe, «(Lévit., xix, 2.)», como impresso em 1883 (V12); no começo do sermão, «Soyez saint, parce que je suis saint» (1893: «saints»).
- **v76**: «ô» (1893: «oh !»), e **v77**: «d’un voisin, se prêtera», com a vírgula de 1883 (1C2-07, V11).
- Leituras tiradas da imagem, porque o OCR errava: v64 «les démons» e «de quels moyens» (p. 24), v76 «tes besoins» (p. 226) e «ces paroles» (p. 227). Só a palavra mudou; a pontuação do texto de trabalho ficou (V13).
- **v69**: ordem das palavras de 1883, «tant fait».

Erros evidentes de 1883 não reproduzidos (decisão V5), cada um registrado com a página: v64 «que je te donnes», v66 «qu’il eut rendu», v69 «quoiqu’il se rendit», v70 «moi-même qui portait», v71 «que le saints», v73 «n’avait pas suffit», v74 «celui-là même a qui», v76 «ces temps heureux ou», «étendu sûr cette croix», «qui t’es donné», «il nous seront montrés», v77 «je vous en citerai», v79 «qu’il eut besoin»; e, nas notas, «l’absoution» da nota O (lida «l’absolution»).

## Correção dos 8 algarismos no lugar de letras

Ao rever as pendências para este relatório, apareceram oito algarismos no lugar de letras no texto do tomo 4. A 1C2-11 os tinha anotado para a medida final, e a 1C2-13 não os tratou. O levantamento não acusa esse tipo de erro, por isso não estavam na medida. Nenhum veio da revisão: estavam no texto antes da 1C2. Pela condição da autorização, o relatório parou e o caso foi ao responsável, que decidiu «Corrigir os 8 casos».

| decisão | página de 1883 (PDF) | antes | depois |
|---|---:|---|---|
| v64-f001 | 16 | «Sauveur ?... 0 mon Dieu !» | «Sauveur ?... O mon Dieu !» |
| v64-f002 | 17 | «péché ? 0 mon Dieu,» | «péché ? O mon Dieu,» |
| v64-f003 | 24 | «toute 1a cour» | «toute la cour» |
| v65-f001 | 45 | «a tracé 1e chemin» | «a tracé le chemin» |
| v69-f001 | 119 | «découpée ! 0 mon Dieu,» | «découpée ! O mon Dieu,» |
| v73-f001 | 175 | «“ 0 mon Dieu, s’écrie» | «“ O mon Dieu, s’écrie» |
| v73-f002 | 186 | «Fils. 0 Père éternel» | «Fils. O Père éternel» |
| v75-f001 | 211 | «comme i1 l’a fait» | «comme il l’a fait» |

Os oito foram conferidos em recortes ampliados: 1883 imprime a letra. Só o algarismo mudou. Uma busca em todo o corpo de v64–v79 não acha outros; o «1» de «moi 1 ”» (v74) é pontuação e fica para a V13. O mesmo erro nos outros tomos e nos inéditos fica para a 1C3.

## Estrutura e epígrafes

- **Números de seção**: dos 10 itens, os três «!°» (v67, v68, v71) passaram a «1°», como em 1883; 3 ficaram (o texto está de acordo com 1883); os 4 algarismos soltos de v69, v75, v76 e v79 foram remetidos à 1C2-11, que os reconheceu como vestígios de chamadas de nota.
- **v74 (V17)**: o §9 do texto de trabalho, que não está em 1883 nesse ponto (p. 196), é o fim da nota 9 (a nota K de 1883). Voltou para a nota; a frase partida ficou contínua; o sermão passou de 16 para 14 parágrafos.
- **v64 «(Note du Saint.)» (V17)**: forma o §16 e parte a frase «Saint Jean / Chrysostome», contínua em 1883 (p. 26). Não se achou prova documental de onde o trecho vem; pela V17, não foi movido nem apagado e continua **pendência**.
- **Epígrafes**: as 16 de 1883 saíram do cabeçalho e ganharam bloco próprio, com as palavras e a pontuação de 1883 e o padrão de maiúsculas dos tomos 1 a 3 (V15). As 5 dos inéditos v80–v84 também, como padronização do projeto, sem conferência com 1883 (V19); v85 não tem epígrafe. A forma recebida de cada uma está guardada em `epigrafes-tomo4.json`.

## Notas, chamadas e cabeçalhos

- **Notas de 1883 (V3)**: 34, todas lidas na imagem. Dos 32 rodapés de 1883 destes sermões, 21 têm texto próprio e 11 remetem às notas do fim do volume («Voir note A, à la fin du volume.»); as notas do fim do volume dão as outras 13 (A nº 1 a nº 3, B, C, J nº 1 e nº 2, K, L, L nº 2, N e O; a A nº 3 vale para v64 e para v72). 23 passaram ao texto de 1883, com a atribuição de 1883 («Note du Vénérable»); 6 já eram iguais; a redação de 1893 de cada uma fica como variante em `registro-notas-tomo4.json`.
- **Notas de 1883 incluídas** (5): v65 «Abîme. Voir note A du tome I.»; v72, onde 1883 imprime «Voir note A, à la fin du volume.», o texto da nota A nº 3 (V20); v73, a nota do Vénérable sobre a penitência de santa Madalena; v75, a nota L nº 2 como nota independente, ao lado da nota 3 de 1893, que fica (V20: a correspondência entre as duas é só provável); v77 «Trait déjà cité, p. 46.», no lugar do parêntese de 1893 «(sermon sur le martyr des Machabées)», que fica como variante.
- **v74, nota 9**: é a nota K de 1883; tem agora as leituras de 1883 «au mystère» e «de foi, enseignées».
- **v72**: o rodapé de 1883 «Trait raconté dans le sermon pour la fête de la Nativité, p. 88.» remete à p. 88, leitura confirmada na imagem (o OCR lia «p. 83»).
- **Chamadas (1C2-11)**: as 32 chamadas de 1883 foram vistas na imagem. Duas mudaram em v64: a da nota A nº 1 foi posta em «Tout-Puissant», no lugar do vestígio «3.», e a da nota A nº 3 foi de «marcher» para «un mort», onde 1883 a imprime (p. 17). Em v69, v75, v76 e v79, o algarismo solto virou a chamada da nota de 1893 que não tinha chamada. Ficaram como estavam: a nota A nº 2 em «abîmes», a nota L em «souffrir» e a chamada própria da nota L nº 2. As 180 chamadas de notas só de 1893 foram verificadas pela estrutura (cada uma com a sua nota, numeração contínua); a imagem de 1883 não pode mostrá-las.
- **Origem das notas (V10)**: 34 de 1883 e 280 de 1893 (184 em v64–v79, 96 nos inéditos); nenhuma do projeto, nenhuma inconclusiva. Cada nota de 1893 tem prova positiva na transcrição de 1893 (o mesmo texto, num rodapé numerado dentro das páginas do sermão). Em 20 delas a redação tem «le Saint» para Vianney, onde 1883 diz «le Vénérable» (a troca está provada em 13 notas de 1883): a origem é 1893, e a redação fica com ressalva. Uma busca por comentários alheios à obra, como o retirado de v21, achou 7 notas; lidas inteiras, todas tratam do sermão. A busca não cobre notas curtas sem os termos procurados.
- **Cabeçalhos (V4)**: 9 passaram à forma de 1883 (v64, v66, v67, v68, v71, v73, v76, v77, v78), por exemplo: v64 «Sur la Croix»; v67 e v68 «SAINTE VIERGE»; v71 e v73 sem «(PREMIER SERMON)», acréscimo de 1893; v77 só «SUR LA RELIGION», sem «SERMON». Os outros 7 já eram iguais. O cabeçalho de 1893 de cada sermão fica no catálogo (`cabecalho_1893`).

## Medida final (V18)

O mesmo levantamento, com os mesmos dois OCR, feito de novo sobre o texto revisto, acusa 980 diferenças com 1883 (eram 1114). Todas têm explicação e base registradas em `medida-tomo4.json`:

| | diferenças |
|---|---:|
| vistas na imagem nas tarefas da 1C2 (texto de acordo com 1883: erro do OCR, V5, capitulares, rodapés lidos no corpo) | 103 |
| não vistas: pontuação, para a passada própria (V13) | 421 |
| não vistas: o segundo OCR lê como o texto de trabalho (V18) | 221 |
| não vistas: ortografia — maiúsculas, acentos, ligaduras da mesma palavra (V11) | 150 |
| não vistas: hífen de palavra composta, ou palavra junta ou separada sem mudança de palavra (V11; fora do escopo das passadas, V14) | 85 |

As 877 não vistas **não** foram conferidas na imagem. A concordância dos dois OCR não é confirmação documental (V18), nem quando eles concordam com o texto nem quando concordam contra ele.

## Auditoria e testes (1C2-14)

- Cada um dos 9 commits que mudaram v64–v85 desde o texto anterior à revisão foi refeito, sermão a sermão, só com o registro da tarefa daquele commit: 198 comparações, todas iguais letra por letra. A correção dos 8 algarismos foi conferida do mesmo modo.
- Camada de 1893: as 61 formas que saíram do texto (21 epígrafes recebidas, 23 notas e o parêntese de v77, 16 cabeçalhos) estão guardadas nos registros e são iguais ao que estava no arquivo.
- Os parênteses da V11 continuam no texto; os inéditos só mudaram na epígrafe e nas marcas de origem; nenhum arquivo dos outros tomos mudou.
- Testes: 543 de 543, com testes próprios para as tarefas da 1C2. Em várias delas e na correção dos algarismos, estragos de propósito numa cópia mostraram que os testes acusam o erro.

Os testes e a auditoria mostram que o texto é o que os registros dizem. Não substituem a conferência filológica.

## Situação das tarefas

| tarefa | situação |
|---|---|
| 1C2-01 abertura, 1C2-02 levantamento | concluídas |
| 1C2-03 primeira passada (conferência) | concluída, com fechamento formal pedido pelo responsável |
| 1C2-04 aplicação da primeira passada | concluída e aprovada (e390afa) |
| 1C2-05 segunda passada | concluída (conferência e aplicação autorizadas separadamente) |
| 1C2-06 estrutura e epígrafes | concluída e aprovada (37e72be) |
| 1C2-07 divergências adiadas da V11 | concluída e aprovada (44b5c6c) |
| 1C2-08 revisão dos registros | concluída, sem correção a aplicar |
| 1C2-09 notas de 1883 | concluída e aprovada (b9cf3ff) |
| 1C2-10 cabeçalhos | concluída e aprovada (503b7f9) |
| 1C2-11 chamadas | concluída e aprovada (6954317) |
| 1C2-12 origem das notas | concluída e aprovada (65b6cbd) |
| 1C2-13 catálogo e medida final | concluída e aprovada (235ed4d) |
| 1C2-14 testes e diffs | concluída (4ccf090) |
| 1C2-15 relatório, com a correção dos 8 algarismos | concluída (916c0ea e este relatório) |
| 1C2-16 avaliação do responsável | a fazer |

Para as tarefas 1C2-01, 02, 03, 05 e 08 não há aprovação expressa registrada; cada uma foi seguida da autorização da tarefa seguinte. A 1C2-14 e a 1C2-15 aguardam a avaliação da 1C2-16.

## Pendências

- **V17**: v64 «(Note du Saint.)», sem prova documental para mover o trecho. A fórmula da transcrição corresponde a «(Note du Vénérable.)» de 1883, o que ajuda mas não decide. Se nada novo aparecer, fica registrada no relatório consolidado da Etapa 1.
- **V13, pontuação nos quatro tomos**: 421 diferenças no tomo 4; os tomos 1 a 3 ainda não têm levantamento de pontuação. Estão anotados para ela, entre outros, v64 «moyens:» (sem dois-pontos em 1883), v70 «M F.» e v74 «moi 1 ”» (1883: «moi ! »).
- **V18**: as 221 diferenças que o segundo OCR lê como o texto de trabalho não foram vistas na imagem.
- **1C3, fechamento da Etapa 1**:
  - algarismos no lugar de letras nos tomos 1 a 3 (12 no corpo, como «I1» e «1’on»; 3 a 5 nas notas de 1893) e nos inéditos (3), a conferir;
  - hífens de corte de linha nos tomos 1 a 3 e nos inéditos (V16);
  - a ressalva sobre «le Saint» nas notas de 1893 vale também para os tomos 1 a 3;
  - notas sem chamada dos tomos 1 a 3; paragrafação; divergências adiadas v01, v04, v21, v28 e v42 (para os hífens de «non-seulement», uma regra do responsável);
  - v65 «chaos», que 1883 imprime «cahos» (ortografia, V11).
- **V1**: os 6 inéditos do tomo 4 continuam conferidos só com a transcrição.
- **Linha `@conferencia`** de v64–v79: continua a dizer «tarefas 1C2-03 a 1C2-12» e não cita a correção dos 8 algarismos; a correção está no catálogo (`revisao_1883.registros`) e no registro editorial.
