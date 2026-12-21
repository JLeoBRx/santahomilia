# Revisão do tomo 3 pela edição de 1883 (Etapa 1C1)

Concluída em 11/12/2026 e **aprovada pelo responsável em 11/12/2026**, com uma ressalva de conferência documental (abaixo, «Aprovação»). Tudo no ramo de trabalho; nada foi publicado.

## O que foi feito

Mesmo método dos tomos 1 e 2, com as decisões V2–V10: os 19 sermões do tomo 3 (v45–v63, todos da edição de 1883) foram alinhados palavra por palavra com a digitalização de 1883, e **cada** diferença que sobrou depois do ruído do OCR foi conferida no recorte da página antes de ser decidida.

1. **Primeira passada** (`decisoes-tomo3.tsv`, `registro-tomo3.json`): 80 diferenças.
2. **Segunda passada** (`decisoes-tomo3-b.tsv`, `registro-tomo3-b.json`): 105 trocas curtas entre palavras reais (singular/plural, le/les, concordâncias…).
3. **Terceira verificação** (`decisoes-tomo3-c.tsv`, `registro-tomo3-c.json`): números de seção e estrutura. Os 145 números de seção do tomo (I., II., 1°, 2°…) foram conferidos um a um na imagem e estão todos de acordo com 1883; a única correção é de estrutura (v51, abaixo).
4. **Revisão dos registros** à procura de leituras do OCR aplicadas por engano (como «(liés» no tomo 2): nenhuma achada. Todas as palavras que a revisão pôs no texto e que não existiam antes são formas de 1883 conferidas na imagem («soyions», «quelqu’aspect», «jusques à», «Magdeleine», «Vas»…) ou dos cabeçalhos e notas de 1883.
5. **Notas e cabeçalhos de 1883** (`notas-tomo3.json`), decisões V3, V4 e V10.

Nenhum item ficou em dúvida. Nos registros, «antes» guarda a leitura do texto de trabalho (1893), que fica como variante.

## Números

| | |
|---|---:|
| diferenças conferidas na imagem | 187 |
| trocadas pela leitura de 1883 (A, T, S) | 120 |
| mantidas: erro do OCR ou erro evidente de 1883 (M) | 62 |
| resolvidas junto com outra (X) | 5 |
| em dúvida | 0 |
| diferenças reais com 1883 antes da revisão (medida automática) | 182 |
| depois da revisão | 66, todas explicadas: capitulares, títulos de página e letras que o OCR leu mal, o rodapé «Tumulte.» lido no corpo, e erros evidentes de 1883 não reproduzidos (decisão V5) |

O tomo 3 tinha bem menos diferenças que o tomo 2 (182 contra 582): o texto de trabalho já estava mais perto de 1883.

Por sermão:

| sermão | título | conferidas | trocadas | mantidas | agrupadas | diferenças antes | depois |
|---|---|---:|---:|---:|---:|---:|---:|
| v45 | Sur le premier Commandement de Dieu | 10 | 6 | 4 | 0 | 10 | 4 |
| v46 | Sur le premier Commandement de Dieu (Deuxième Sermon) | 6 | 4 | 2 | 0 | 5 | 2 |
| v47 | Sur l’amour du prochain | 10 | 8 | 2 | 0 | 8 | 2 |
| v48 | Sur l’Absolution | 10 | 7 | 2 | 1 | 10 | 2 |
| v49 | Sur le service de Dieu | 8 | 7 | 1 | 0 | 8 | 1 |
| v50 | Sur le Monde | 11 | 5 | 5 | 1 | 11 | 5 |
| v51 | Sur la pensée de la mort | 16 | 10 | 6 | 0 | 16 | 8 |
| v52 | Sur l’Humilité | 7 | 7 | 0 | 0 | 7 | 1 |
| v53 | Sur l’amour de Dieu | 13 | 7 | 5 | 1 | 13 | 5 |
| v54 | Sur la Charité | 10 | 6 | 4 | 0 | 11 | 4 |
| v55 | Sur la pureté | 10 | 5 | 3 | 2 | 9 | 3 |
| v56 | Sur la Tiédeur | 8 | 6 | 2 | 0 | 8 | 2 |
| v57 | Sur l’Envie | 8 | 4 | 4 | 0 | 8 | 4 |
| v58 | Sur l’Impureté | 6 | 3 | 3 | 0 | 6 | 3 |
| v59 | Devoir des parents envers les enfants | 8 | 6 | 2 | 0 | 8 | 2 |
| v60 | Sur l’Ivrognerie | 7 | 5 | 2 | 0 | 7 | 2 |
| v61 | Sur la Colère | 11 | 8 | 3 | 0 | 11 | 3 |
| v62 | Sur la Restitution | 16 | 7 | 9 | 0 | 15 | 10 |
| v63 | Sur la mort du juste | 12 | 9 | 3 | 0 | 11 | 3 |

(Em v51, v52 e v62 a medida automática acusa uma ou duas diferenças a mais que as mantidas: são trechos que o OCR leu mal fora dos itens das passadas — o título da página junto à epígrafe e a capitular em v51, o «6° Il ne» em v52, «riote» lido «viole» em v62 —, conferidos na imagem: o texto está de acordo com 1883.)

Leituras de 1883 que merecem nota, aplicadas:

- **v48**: 1883 cita as orações como «le Salue, Marie», «le Crois en Dieu»; 1893 tinha completado («le Je vous salue Marie», «le Je crois en Dieu»).
- **v50, v53, v55, v58, v59**: ordem das palavras ou da frase como em 1883 (ex.: v50 «Ils iront dans une paroisse, en ces saints jours»; v55 «il ferme la porte de sa chambre à clé»).
- **v51 e v62**: epígrafes latinas com «æ» como em 1883 («portæ», «suæ», «hæc»; «quæ sunt Cæsaris, Cæsari»).
- **v63**: «Tolentin» (1893: «Tolentino»).

Erros evidentes de 1883 não reproduzidos (decisão V5), cada um registrado: v48 «ne / ne doit» (repetido na quebra de linha), v50 «aussi bon chrétiens», v57 «aie», v58 «souffre» (por «soufre»), «vous ravi», «au moins au trois quarts», v61 «qu’ils on reçus», v62 «celui qu veut».

## Estrutura

- **v51**: a extração tinha posto no meio do sermão, como parágrafo, o fim de uma nota de 1893 («Préface, que le Vénérable se servait de la Vie des Saints de Ribadénéira.»), partindo a frase «qu’ils l’y conduiraient». Em 1883 a frase é contínua (p. 163 do PDF); o parágrafo foi refeito e o trecho voltou para o fim da nota.

## Notas e cabeçalhos de 1883 (decisões V3, V4 e V10)

- **Notas de 1883**: 39 — 37 rodapés (13 «Note du Vénérable»; 21 explicações de palavras e expressões regionais ou familiares, como «Tumulte.», «Passer, absoudre.», «Qui hante.», «Champ de raves.», «Un lien de gerbe.», «Fermier.», uma delas com «Note des éditeurs»; e 3 referências ou observações dos editores) e as duas notas do fim do volume (I e J). Todas foram conferidas na imagem e têm o texto de 1883, com «le Vénérable»; 32 tinham redação diferente no texto de trabalho, que fica em «antes». Lista completa, com página, em `notas-tomo3.json` («notas_1883»).
- **Uma nota de 1883 faltava** e foi acrescentada: v61, rodapé de «je veux qu’il soit mis à mort»: «Père Le Jeune, t. II, page 234. (Note du Vénérable.)». O número da página está gasto na digitalização (vê-se «2:34»): «234» é **leitura provisória**, não leitura certa, e a ressalva está registrada em `notas-tomo3.json`.
- **Chamada fora do lugar**: v62, a nota «Un domestique.» é chamada em «garçon» («Une fille (1) ou un garçon (2) ont»); no texto de trabalho a chamada estava depois de «ont». Ficou como em 1883.
- **Nota I (v50) — correção de localização feita pelo projeto**: a nota I do fim do volume diz que se refere ao «Sermon pour le XIVe Dimanche après la Pentecôte, P. 130» e cita o trecho dessa página (v50, «un marché, un peu gros, fait le dimanche…»). Mas a chamada «Voir note I à la fin du volume» foi impressa em v53 (XVIIe dimanche, «trésor dans le ciel (1)», p. 187 do PDF), onde a nota não tem relação com o texto. A nota ficou em v50, onde ela mesma diz que se aplica e onde o texto de trabalho (1893) já a punha; nada foi acrescentado em v53. É uma correção de localização: o registro não diz que a edição de 1883 traz a chamada em v50 (neste ponto, 1883 não imprime chamada). Está em `notas-tomo3.json` («observacao»).
- **Notas de 1893 refeitas a partir das marcas do texto de trabalho** (não são de 1883 e ficam marcadas `1893`):
  - v47 e v58: a extração tinha emendado duas notas numa só (o «2» antes do segundo texto era o número da nota). A segunda voltou para a sua chamada, que estava marcada «[^?]»: v47 «une poignée de foin» (Ez. XIII, 19) e v58 «qui produit la virginité» (Zach. IX, 17).
  - v51, v52 e v55: notas sem chamada cujo lugar estava marcado no texto de trabalho por um espaço ou número solto: v51 «l’impératrice Élisabeth» («Isabelle, et non Elisabeth…»), v52 «sans le secours du Saint-Esprit» (I Cor. XII, 3), v55 «mourir martyrs» (Ribadeneira, 22 de novembro).
  - A nota de 1893 «MATTH. XV, 25.» de v52 continua sem chamada: não há marca do lugar no texto de trabalho, e o projeto não a põe por suposição (como em v19 e v36).
- **Origem das notas (V10)**: no tomo 3, 417 notas: 39 de 1883 e 378 só de 1893 (a maior parte, referências bíblicas e de Ribadeneira ou da Vie des Pères du désert). Nenhuma nota de 1893 do tomo 3 tem comentário alheio à obra, como o retirado de v21 (V10). O texto das notas de 1893 vem da transcrição de trabalho e não foi conferido com a impressão de 1893 (mesma limitação de V1).
- **Cabeçalhos de 1883 (V4)** nos 19 sermões; o de 1893 fica no catálogo (`cabecalho_1893`). Diferenças que mudam o sentido: v49 é do **quatorzième** dimanche em 1883 (1893: «13ème»); v45 não tem «(Premier Sermon)» em 1883; v59 tem «Devoir des parents envers les enfants» (1893: «Devoirs»). Como nos tomos 1 e 2, os acentos das maiúsculas são escritos («PENTECÔTE»; 1883 imprime «PENTECOTE») e «XXIe» transcreve o «e» sobrescrito de 1883.

## Parênteses da edição de 1883 (decisão V11)

O prefácio de 1883 (tomo 1, p. 15 do PDF) diz: «Un grand nombre de phrases étaient incomplètes ; on a indiqué le mot absent, que l’on a écrit entre parenthèses, ou bien l’on a mis des points suspensifs, quand le vrai sens n’a pu être trouvé.» Segundo o prefácio, portanto, em determinados casos os parênteses indicam palavras acrescentadas pelos editores. Exemplos do tomo 3: v51 «femme de Charles-Quint (mourut)», «Ils (lui) dirent», «qu’ils l’y (conduiraient)»; v52 «L’humilité extérieure (consiste)»; v58 «je (vais) vous montrer».

O texto de trabalho é uma transcrição da edição de 1893 e não tem a maior parte desses parênteses. Sem uma digitalização de 1893 não se sabe se eles faltam na própria edição de 1893 ou só na transcrição. A conferência palavra por palavra não acusa essa diferença, porque as palavras são as mesmas; por isso as passadas 1A, 1B e 1C1 não repuseram os parênteses.

**Decisão do responsável (11/12/2026, na aprovação desta etapa):** repor os parênteses exatamente como aparecem em 1883, nos quatro tomos, conferindo cada ocorrência na imagem, numa passada própria, separada da revisão das palavras.

- O registro só afirma o que a edição de 1883 imprime. Não afirma que cada palavra entre parênteses foi acrescentada pelos editores.
- Nenhum parêntese foi deixado de fora por parecer um aparte do autor, como «(ou du moins ils doivent savoir)», em v50.
- No tomo 3: 374 itens conferidos; 346 parênteses repostos, 21 já estavam no texto, 5 leituras do OCR que não eram parênteses e 2 parênteses sem par em 1883 (v45, p. 25, e v48, p. 94). Os dois foram reproduzidos como impressos, cada um com nota do projeto (opção b, decidida pelo responsável em 11/12/2026).
- Relatório da passada nos quatro tomos: `RELATORIO-PARENTESES.md`; registro: `parenteses-tomo3.json`.
- Política de pontuação (opção 1, aprovada pelo responsável em 12/12/2026): neste tomo, só a epígrafe de v55 mudou, para «(S. Matth., V, 8.)», com o ponto de 1883 depois de «S», conferido de novo na imagem (p. 229 do PDF). A maiúscula «V» ficou, porque a regra não restaura maiúsculas. Registro em `pontuacao-1883.json`.

## Aprovação

Aprovada pelo responsável em 11/12/2026, com base neste relatório e nos dados que ele apresenta. Observações da aprovação, já registradas nos arquivos:

- **v50, nota I.** Ficou em v50 como **correção de localização feita pelo projeto**. O registro diz expressamente que houve essa correção; não diz que a edição de 1883 traz a chamada nesse lugar.
- **v61, página 234.** Fica a leitura provisória «234», com a ressalva da imagem gasta; não é registrada como leitura certa.
- **Chamadas das notas de 1893.** Foram recolocadas só onde há vestígio identificável no texto de trabalho. Nenhuma chamada ausente teve o lugar inventado; «MATTH. XV, 25.», de v52, continua sem chamada.

**Limite da aprovação**, nas palavras do responsável: «Aprovo a Etapa 1C1 com base no relatório HTML e nos dados nele apresentados. Isso não equivale a uma auditoria independente de cada uma das 187 imagens ou dos arquivos do ramo Git. Os testes aprovados demonstram consistência técnica, não substituem a verificação filológica.»

## Pendências que seguem para 1C2 e 1C3

- 1C2 (tomo 4): epígrafes de v68 («!6») e v76 («!2»); divergências da passada V11 adiadas para o tomo 4 (v71, v76, v77); estrutura de v64 §16 e v74 §9/§10; os 6 inéditos do tomo 4 (v80–v85) só têm as notas marcadas como de 1893 (ressalva V1).
- 1C3 (fechamento): notas sem chamada que restam (v19, v36, v52 e as do tomo 4); paragrafação; diferenças vistas na passada V11 e adiadas pela política de pontuação (v01, v04, v21, v28, v42; lista em `RELATORIO-PARENTESES.md`); relatório final da Etapa 1.
