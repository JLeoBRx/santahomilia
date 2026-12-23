# Etapa 1 — relatório consolidado (revisão pela edição de 1883)

Tarefa 1C3-07, 17/12/2026; atualizado na tarefa 1C3-08, 19/12/2026. Fecha a Etapa 1: os 77 sermões que a edição de 1883 imprime foram revistos por ela, tomo a tomo, e os 8 inéditos ficaram com a ressalva da decisão V1. Tudo está no ramo de trabalho `claude/vianney-etapa0`. **Nada foi publicado; o `main` não foi alterado.** O responsável avaliou este relatório e aprovou a Etapa 1 em 19/12/2026, com a condição de corrigir v70, feita na tarefa 1C3-08 (seção 11). Merge, publicação e revisão humana do site são etapas posteriores, cada uma com autorização própria.

Os números deste relatório não foram copiados à mão. Vêm de `revisao-1883/etapa1-consolidado.json`, gerado a partir do catálogo, dos sermões e dos registros das passadas por `ferramentas/homilias/vianney/etapa1_consolidado.py`. O comando `conferir` da ferramenta recalcula tudo e compara com o registro. Os relatórios de cada tomo e de cada passada continuam valendo para o detalhe:

- `RELATORIO-TOMO1.md` a `RELATORIO-TOMO4.md`;
- `RELATORIO-PARENTESES.md` (V11);
- `RELATORIO-V13.md` (pontuação);
- `LEVANTAMENTO-TOMO4.md`.

## 1. O que a Etapa 1 fez

| | |
|---|---|
| sermões no catálogo | 85 |
| impressos na edição de 1883 | 77 (tomo 1: 20; tomo 2: 22; tomo 3: 19; tomo 4: 16) |
| inéditos da edição de 1893 | 8 (v14, v17, v80, v81, v82, v83, v84, v85), «conferidos só com transcrição» (V1) |
| texto de trabalho | a transcrição da edição de 1893 |
| referência da revisão | a edição de 1883, nas digitalizações dos quatro tomos |

| subetapa | escopo | situação |
|---|---|---|
| 1A | tomo 1 | aprovada em 07/12/2026 (V2–V6) |
| 1B | tomo 2 | aprovada em 11/12/2026 (V7–V10) |
| 1C1 | tomo 3 | aprovada em 11/12/2026, com uma ressalva de conferência documental |
| V11 | parênteses de 1883, quatro tomos | concluída em 12/12/2026 |
| 1C2 | tomo 4 (1C2-01 a 1C2-16) | aprovada com ressalvas em 15/12/2026 |
| V13 | pontuação de 1883, quatro tomos | aplicada, aprovada e encerrada em 16/12/2026 |
| 1C3 | fechamento (1C3-01 a 1C3-08) | 1C3-01 a 1C3-07 concluídas em 16 e 17/12/2026; 1C3-08 (correção de v70) em 19/12/2026 |

## 2. Método e critérios

1. **Levantamento.** O texto de trabalho foi comparado com dois OCR das páginas de 1883 e as diferenças foram separadas por tipo: palavras, ortografia, hífens, pontuação, estrutura e rodapé lido no corpo.
2. **Conferência na imagem.** Cada diferença real foi vista na imagem da página de 1883, com recortes da linha, e decidida uma a uma: troca pela leitura de 1883, ou mantida, com o motivo. O OCR nunca foi tomado como prova. Quando a imagem não deu leitura segura, o texto não mudou e a pendência ficou registrada.
3. **1883 é a referência do texto; 1893 é camada registrada.**
   - As leituras de 1893 que saíram do texto ficaram como variantes, nos registros de `revisao-1883/`.
   - As notas que só existem em 1893 ficaram como rodapé, marcadas com a origem (V10).
4. **Política de pontuação** (V11, opção 1, 12/12/2026):
   - segue-se 1883 na pontuação;
   - não se restauram automaticamente hífens, maiúsculas nem grafia;
   - fica o espaçamento tipográfico do projeto.
5. **Erro evidente de 1883** (V5): não é reproduzido, e cada caso fica registrado.
6. **Rastreabilidade.**
   - Cada mudança tem «antes», «depois», página de 1883 e decisão.
   - As mudanças feitas depois da V13 são camadas, com posições, em `camadas-posteriores.json`.
   - Cada passada tem uma ferramenta com o comando `conferir`, que refaz a verificação a partir dos arquivos.
7. **Divergência que nenhuma decisão cobre.** O texto não é alterado; o item e a evidência ficam registrados e aparecem no relatório (aqui, seção 11).

## 3. Decisões V1 a V24

| decisão | data | tema | situação |
|---|---|---|---|
| V1 | 29/11 | os 8 inéditos só existem em transcrição de 1893 | ressalva «conferido só com transcrição» no catálogo e na linha `@conferencia` dos 8 |
| V2 | 07/12 | epígrafe de v11: 1883 «Ubi», Vulgata e texto «Ibi» | «Ibi» mantido; «Ubi» registrado como variante (v11-c005) |
| V3 | 07/12 | notas de 1883 («le Vénérable», «Note du Vén.») | texto de 1883 nas notas que vêm de 1883, nos quatro tomos; a forma de 1893 fica como variante |
| V4 | 07/12 | cabeçalhos acrescentados em 1893 | cabeçalho de 1883 no texto; o de 1893 no catálogo (`cabecalho_1893`); tomo 4 na 1C2-10 |
| V5 | 07/12 | erros evidentes de 1883 | corrigidos em favor da forma correta e registrados (ação M; na V13, 143 sinais) |
| V6 | 07/12 | PDFs da transcrição no repositório | retirados no ramo de trabalho |
| V7 | 11/12 | v24: «trois» em 1883, «cinq» em 1893 | texto de 1883; 1893 como variante |
| V8 | 11/12 | v35: «saint .....» em 1883 | conservado, com nota do projeto que informa a leitura de 1893 |
| V9 | 11/12 | referências de Rodriguez (v30, v41) diferentes em 1893 | as de 1883 mantidas; divergências registradas sem dizer qual está certa |
| V10 | 11/12 | notas só de 1893 | rodapé com a marca de origem; exceção: o comentário polêmico da nota de v21, retirado e documentado |
| V11 | 11/12 | parênteses de 1883 (política de pontuação, opção 1, em 12/12) | 1.287 parênteses repostos (seção 5) |
| V12 | 12/12 | referência de v71 | «(Lévit., xix, 2.)», aplicada na 1C2-07 |
| V13 | 12/12 | passada própria de pontuação | 4.420 trocas nos quatro tomos (seção 6) |
| V14 | 12/12 | hífens internos do tomo 4 | 51 tirados na 1C2-04, cada um visto na imagem |
| V15 | 12/12 | epígrafes do tomo 4 | 16 em bloco `@epigrafe` (1C2-06) |
| V16 | 12/12 | hífens internos dos tomos 1 a 3 e dos inéditos | 77 tirados na 1C3-04; 1 indeterminado; 24 dos inéditos só registrados |
| V17 | 12/12 | conteúdo de nota no corpo (v64, v74) | v74 refeito na 1C2-06; v64 preservado (decisao_v64, 15/12) |
| V18 | 12/12 | medida final do tomo 4 com classes separadas | aplicada na 1C2-13 e refeita nesta tarefa (seção 8) |
| V19 | 13/12 | epígrafes dos inéditos | 5 em bloco próprio (v80–v84); v85 não tem |
| V20 | 14/12 | notas v72 e v75 do tomo 4 | aplicada na 1C2-09 |
| V21 | 15/12 | hífen dentro de parênteses (v21, v28, v42) | forma de 1883, na 1C3-06 |
| V22 | 15/12 | «I1» nos inéditos | «Il» em v82, v84 e v85, na 1C3-05 |
| V23 | 15/12 | v04: referência «(Dan. IV, 24).» | de volta ao corpo, na 1C3-06; a nota de 1893 fica |
| V24 | 16/12 | casos pontuais (v05, v13, v38, números de seção, v78, v19, v01, caixa, v65, v64, prefácio de 1925) | aplicada na 1C3-03, 1C3-04 e 1C3-06; o restante é registrado neste relatório (seções 10 e 12) |

O texto completo de cada decisão, com o que foi perguntado, as opções e a aplicação, está em `registro-editorial.json` («decisoes»).

## 4. Revisão das palavras, por tomo

Números do catálogo (`revisao_1883` de cada sermão), que incluem as verificações feitas depois do relatório de cada tomo:

| tomo | conferidas na imagem | trocadas pela leitura de 1883 | hífens tirados | mantidas (erro do OCR ou de 1883) | agrupadas | remetidas | em dúvida |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.329 | 1.197 | 0 | 44 | 88 | 0 | 0 |
| 2 | 561 | 458 | 0 | 77 | 26 | 0 | 0 |
| 3 | 187 | 120 | 0 | 62 | 5 | 0 | 0 |
| 4 | 227 | 122 | 51 | 51 | 0 | 3 | 0 |
| **total** | **2.304** | **1.897** | **51** | **234** | **119** | **3** | **0** |

- **Tomo 1.** O relatório do tomo dá 1.325, 1.194 e 43. A diferença vem de quatro itens posteriores:
  - as 3 junções da quarta verificação (v01-d001, v08-d002, v13-d003, em `decisoes-tomo1-d.tsv`);
  - o item v11-c005 da V2, «Ibi» mantido.
- **Tomo 4.** Os 3 itens remetidos foram tratados nas tarefas seguintes da 1C2: 2 na 1C2-06 e 1 na 1C2-07.

Diferenças reais com 1883 na medida automática, antes e depois da revisão de cada tomo:

| tomo | antes | depois |
|---|---:|---:|
| 1 | 1.498 | 48 (1A) |
| 2 | 582 | 79 (1B) |
| 3 | 182 | 66 (1C1) |
| 4 | 1.114 | 980 (1C2-13), **580 agora (1C3-07)** |

As medidas dos tomos 1 a 3 foram feitas no fim de cada subetapa, antes da V11, da V13 e da 1C3. A tarefa só pedia refazer a do tomo 4 (seção 8), e as dos tomos 1 a 3 não foram refeitas. Os parênteses, a pontuação e a paragrafação desses tomos foram conferidos item a item nas passadas próprias (seções 5 a 7).

## 5. Parênteses de 1883 (V11)

| tomo | itens conferidos | repostos | já presentes | sem par, com nota do projeto | não eram parênteses | outros |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 216 | 163 | 43 | 0 | 9 | 1 |
| 2 | 729 | 679 | 32 | 2 | 14 | 2 |
| 3 | 374 | 346 | 21 | 2 | 5 | 0 |
| 4 | 116 | 99 | 13 | 0 | 4 | 0 |
| **total** | **1.435** | **1.287** | **109** | **4** | **32** | **3** |

- Os 4 parênteses sem par em 1883 (v23, v26, v45, v48) foram reproduzidos como impressos, cada um com nota do projeto (opção b, decidida pelo responsável em 11/12/2026).
- Pela política de pontuação foram aplicados quatro sinais: v27-pt1, v43-pt1, v43-pt2 e v55-pt1.
- As diferenças de palavras e de grafia vistas nessa passada ficaram listadas. As que tinham decisão foram aplicadas depois: v71, v76 e v77 na 1C2-07; v01, v04, v21, v28 e v42 na 1C3-06.

## 6. Pontuação de 1883 (V13)

| tomo | itens vistos na imagem | aplicados | não aplicados | intactos («texto») | ilegíveis | fora do escopo | erro de 1883 mantido (V5) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.434 | 2.315 | 3 | 73 | 0 | 5 | 38 |
| 2 | 1.137 | 961 | 2 | 107 | 2 | 4 | 61 |
| 3 | 912 | 749 | 0 | 126 | 3 | 1 | 33 |
| 4 | 480 | 395 | 0 | 66 | 5 | 3 | 11 |
| **total** | **4.963** | **4.420** | **5** | **372** | **10** | **13** | **143** |

- **Não aplicados.** São os 5 itens de caixa: v01-s084, v02-s020, v10-s085, v31-s001 e v32-s004. A caixa da palavra seguinte não se aplicava, e o motivo de cada um, visto na imagem, está em `pontuacao-aplicacao-tomoN.json`. Pela V24, ficam como estão.
- **Reconferência.** O responsável decidiu 12 itens depois de reconferidos na imagem:
  - 8 passaram a «texto» (intactos);
  - 2 passaram a «ilegível» (intactos);
  - 2 passaram a «outra», com outra leitura de 1883, e foram aplicados.
- **Intactos «texto».** Os 372 incluem os 8 da reconferência.

## 7. Fechamento (1C3)

| tarefa | o que fez | mudanças no texto |
|---|---|---|
| 1C3-01 | inventário das 1.103 notas de 1893: fonte 960, informação 53, comentário 64, glosa 14, texto atribuído 12. A nota de v21 (V10) já estava aplicada | nenhuma |
| 1C3-02 | notas sem chamada dos tomos 1 a 3: chamadas postas em v19 e v36, no lugar impresso na transcrição de 1893; v52 preservada sem chamada | 30 trocas em 2 sermões |
| 1C3-03 | paragrafação conferida com 1883: 263 pontos vistos na imagem; 143 junções, 40 separações, 1 separação de número, 3 números deslocados, 72 sem mudança, 4 mantidos pela V24 | 884 trocas em 58 sermões; 1.305 → 1.203 parágrafos nesses 58 sermões |
| 1C3-04 | hífens no meio da palavra (V16) e V24: 95 casos vistos na imagem; 77 hífens tirados, 2 da V24, 1 indeterminado, 17 registrados; 24 dos inéditos registrados | 79 trocas em 26 sermões |
| 1C3-05 | algarismos no lugar de letras: 13 pela letra de 1883, 3 pela V22; 16 ordinais e 3 notas sem prova registrados; v74 registrado | 16 trocas em 15 sermões |
| 1C3-06 | casos nomeados pelas V21, V23 e V24: 9 vistos na imagem e aplicados | 9 trocas em 8 sermões |
| 1C3-07 | medida do tomo 4 refeita (seção 8) e este relatório | nenhuma |
| 1C3-08 | correção de v70 autorizada pelo responsável ao aprovar a Etapa 1: «M F.» → «M. F.», vista na imagem (seção 11) | 1 troca em 1 sermão |

Cada tarefa tem registro próprio em `revisao-1883/` (os nomes estão em `etapa1-consolidado.json`, «tarefas_1C3») e uma ferramenta com o comando `conferir`. As camadas posteriores à V13 estão em `camadas-posteriores.json`:

- V13-doc: linha `@conferencia` de 77 sermões;
- 1C3-02, 1C3-03, 1C3-04, 1C3-05, 1C3-06 e 1C3-08.

## 8. Medida do tomo 4 refeita depois da V13

A medida da 1C2-13 foi feita antes da V13. Nesta tarefa, o mesmo levantamento (mesma ferramenta, mesmos dois OCR) foi refeito duas vezes:

- **sobre o texto de antes da V13** (`ba887e9`): dá, item por item, as mesmas 980 diferenças da 1C2-13. Isso prova que a medida é reproduzível;
- **sobre o texto de agora**: dá 580 diferenças.

Registro: `revisao-1883/medida-tomo4-final.json`; ferramenta: `medida_final_1883.py` (`conferir`).

- **Pareamento.** Cada uma das 580 tem par numa das 980. Nenhuma diferença é nova, e nenhuma está sem explicação.
- **As 400 que sumiram** têm todas decisão registrada:
  - 393 trocas de pontuação de 1883 da V13;
  - 6 trocas de caixa da V13;
  - o número de seção de v66 (1C3-06, D08).

| classe | diferenças | o que quer dizer |
|---|---:|---|
| conferida na imagem | 170 | vista na imagem: o texto está de acordo com 1883 (a diferença é do OCR), ou ficou por decisão tomada diante da imagem |
| por regra, sem imagem | 393 | regra aprovada que não restaura a forma de 1883 (V11: ortografia 144; V11 e V14: hífens de palavras compostas 85), ou o segundo OCR lê como o texto (V18: 164) |
| preservada | 12 | vista na imagem e preservada por decisão: 11 erros evidentes de 1883 (V5) e v64 «(Note du Saint.)» (V17, V24) |
| sem solução documental | 5 | vista na imagem sem leitura segura (os 5 ilegíveis da V13 no tomo 4) |

- **Vistas na imagem: 187.** Por tarefa:
  - 1C2-03: 8;
  - 1C2-05: 39;
  - 1C2-06: 30;
  - 1C2-09: 19;
  - 1C2-13: 5;
  - V13: 86.
- **Por categoria, agora:**
  - estrutura: 6;
  - hífens: 145;
  - ortografia: 230;
  - palavras: 94;
  - pontuação: 86;
  - rodapé lido no corpo: 19.
- **Item v64-007.** A explicação registrada na 1C2-13 («pendência V17, sem decisão») foi atualizada para a decisão tomada depois (V17, decisao_v64; V24). A explicação antiga fica no item, como histórico.
- **Item v70-001 (1C3-08).** A medida foi refeita sobre o texto corrigido: o levantamento é o mesmo, item por item, fora o trecho de v70-001, que passou a ter «M. F.». O item continua contado, porque o OCR 1 não lê a linha da capitular; a explicação foi atualizada e a anterior fica no item, como histórico. As contagens desta seção não mudam.

## 9. Notas e variantes

| | |
|---|---|
| notas com chamada e sem chamada | 1.252 (1 sem chamada: v52) |
| de 1883 | 144 |
| de 1893 | 1.103 |
| do projeto | 5 |

- **Notas de 1883.** Têm o texto de 1883 (V3). A redação de 1893 fica como variante em `notas-tomoN.json`.
- **Notas só de 1893** (V10). Ficam no rodapé, marcadas `@nota N 1893`.
- **v21.** Foi retirado o comentário polêmico sobre o «Miracle des Billettes»; fica «Ce célèbre prodige est connu sous le nom de Miracle des Billettes.». O texto completo e o trecho retirado estão em `notas-tomo1.json`.
- **Ressalva de redação.** 36 notas de 1893 chamam Vianney de «le/du Saint»: 16 nos tomos 1 a 3 e 20 em v64–v85. Estão registradas sob a ressalva da 1C2-12. Outras 4 notas de 1893, dos tomos 2 e 3, dizem «le Vénérable» (fato anotado, sem decisão).
- **Notas com aparência de texto do autor.** São 12, 11 delas com «(Note du Saint)»: v27-6, v80-11, v80-14, v80-15, v80-16, v81-5, v81-10, v83-1, v83-4, v83-6, v84-9 e v84-13. Só v27-6 está num sermão de 1883, e a correspondência com 1883 não foi demonstrada. Estão preservadas como notas de 1893.
- **Notas do projeto.** As 5 são as 4 dos parênteses sem par (V11) e a de v35 (V8).
- **Variantes de 1893** registradas sem decisão sobre qual está correta:
  - v24, «trois» e «cinq» (V7);
  - v30 e v41, referências de Rodriguez (V9);
  - v11, «Ubi» e «Ibi» (V2);
  - as notas de 1883 com a redação de 1893.

## 10. Classificação do que a Etapa 1 fez

### 10.1 Conferido na imagem de 1883

Cada um destes itens foi visto na página impressa e decidido diante dela:

- **Revisão das palavras:** 2.304 diferenças.
  - 1.897 trocadas;
  - 51 hífens tirados no tomo 4;
  - 234 mantidas;
  - 119 resolvidas junto com outra.
- **V11:** 1.435 parênteses.
- **V13:** 4.963 sinais de pontuação.
- **Tomo 4:**
  - notas de 1883 (1C2-09);
  - cabeçalhos (1C2-10);
  - chamadas (1C2-11);
  - epígrafes (1C2-06);
  - os 8 algarismos da 1C2-15.
- **1C3:**
  - 263 pontos de paragrafação;
  - 95 hífens;
  - 14 algarismos;
  - os 9 casos da 1C3-06;
  - v70 «M. F.», na 1C3-08.

### 10.2 Decidido por regra, sem ver cada item na imagem

- 393 diferenças que restam no tomo 4 (seção 8):
  - ortografia que a V11 não restaura;
  - hífens de compostos (V11, V14);
  - itens descartados porque o segundo OCR lê como o texto (V18, que registra expressamente que esses itens não foram conferidos um a um na imagem).
- 857 notas de 1893 classificadas como indicação de fonte pela regra da 1C3-01, varridas por busca de frases dos editores. As outras 246 e mais 6 foram lidas uma a uma.
- 16 ordinais («1er», «2e», «22e», «Hom. 1a»…), registrados sem mudança (1C3-05).
- 24 hífens no meio da palavra nos inéditos, só registrados: sem imagem de 1883 (V16, V1).
- Compostos e inversões que 1883 imprime com espaço («Notre Seigneur», «au devant»…): diferença ortográfica fora do escopo (V11).

### 10.3 Corrigido mecanicamente

São correções de erro de caractere ou de sinal, autorizadas expressamente e pontuais. Não autorizam normalização geral:

- **V22:** «I1» → «Il» em v82 (nota 6, de 1893), v84 e v85. É a única correção de texto sem imagem de 1883, por serem inéditos.
- **V24:**
  - v78 «Dieu’ !» → «Dieu !» (apóstrofo solto);
  - v19 «nuit. ” ” Allez» → «nuit. ” “ Allez» (direção da aspa, vista na imagem);
  - v13 «lui : même» → «lui-même»;
  - v38 «coupez -le» → «coupez-le».
- **Catálogo:** o campo «palavras» desatualizado desde a 1C3-04 em 25 sermões foi corrigido na 1C3-05. Não mexe no texto.

### 10.4 Preservado por decisão

- **v64 «(Note du Saint.)»** (V17, decisao_v64; V24). Fica exatamente onde está: hoje o §17, entre «… Saint Jean» (§16) e «Chrysostome …» (§18).
  - Não foi movido, excluído, reclassificado nem atribuído a uma nota.
  - A semelhança com «(Note du Vénérable.)» de 1883 não prova a origem, e 1883 imprime «Saint Jean Chrysostome» como frase contínua (p. 26 do PDF do tomo 4).
  - A origem do fragmento não foi demonstrada. Só prova documental nova reabre o caso.
- **v65 «chaos».** 1883 imprime «cahos»; a V11 não restaura ortografia.
- **Os 5 itens de caixa da V13** não aplicados (seção 6).
- **Os 10 itens intactos por decisão** do responsável na reconferência da V13 (8 «texto» e 2 «ilegível»).
- **Erros evidentes de 1883 não reproduzidos** (V5): 143 sinais de pontuação na V13 e as ações M da revisão das palavras.
- **Leituras mantidas com 1883 como variante:**
  - v11 «Ibi» (V2);
  - v24 «trois» (V7);
  - v35 «saint .....», com nota (V8);
  - as referências de v30 e v41 (V9).
- **Os 4 parênteses sem par** de 1883, com nota do projeto (V11).
- **v52 «MATTH. XV, 25.»**, nota de 1893 sem chamada. O lugar provável fica registrado como hipótese, não aplicada (1C3-02).
- **Pontos da V24 mantidos com a quebra de parágrafo** (1C3-03): v02 «même :» / «La» e v10 «menteur.» / «Voyons».

### 10.5 Sem solução documental

O texto fica como está e a pendência fica registrada:

- **10 sinais ilegíveis na V13:** v30-s030, v44-s019, v46-s029, v47-s019, v58-s016, v64-s024, v64-s036, v66-s018, v69-s010 e v72-s013.
- **v12 «mal-embouché»** (1C3-04, H002). Em 1883, o corte da página cai no lugar do hífen.
- **Três notas de 1893 com letra no lugar de algarismo** (1C3-05). 1883 não imprime essas notas e não há imagem de 1893:
  - v47 «ROM. XIII, 9-1O.»;
  - v49 «PS. LXXXIII, 1l.»;
  - v51 «au 3O septembre».
- **v64 «(Note du Saint.)»:** origem (acima).
- **V9:** a obra de Rodriguez, na edição citada, não foi consultada.
- **Os 8 inéditos:** sem digitalização da edição de 1893 nem das reedições (V1).
- **O prefácio de 1925** (seção 12).

## 11. Divergências que nenhuma decisão cobre (texto não alterado)

Seguindo a regra da 1C3, estes casos não foram alterados. Cada um está registrado com a evidência e conferido no texto de agora por `etapa1_consolidado.py conferir`:

| sermão | no texto | em 1883 | origem do registro |
|---|---|---|---|
| v74 | «malheur à moi 1 ” Le pape» | «moi ! »» (p. 197 do PDF do tomo 4) | algarismo no lugar de sinal (1C2-11, 1C2-15, 1C3-05); fora do levantamento da V13 |
| v02 | «plaisirs ; Il fait» | «il» (p. 45 do PDF do tomo 1) | caixa depois de junção de parágrafos (1C3-03, P007) |
| v06 | «le Sauveur : “ Voulez-vous» | «voulez-vous» (p. 142 do PDF do tomo 1) | caixa depois de junção de parágrafos (1C3-03, P050) |
| v74 | «déchirants ? Hélas !» | «hélas!» | caixa depois de junção de parágrafos (1C3-03, P252) |

Outros casos fora do escopo das decisões, registrados nas tarefas:

- **Hífen entre duas palavras** (1C3-04; leitura de 1883 entre parênteses):
  - v09 «pour-les» («pour les»);
  - v16 «la-sainte» («la sainte»);
  - v20 «mon-Dieu» («mon Dieu»);
  - v46 «jamais-le» («jamais le»);
  - v56 «verrez-auquel» («verrez auquel») e «ont-fait» («ont fait»);
  - v57 «Mon-Dieu», «sont-nombreux» e «et-dès» (sem hífen);
  - v59 «au-contraire» («au contraire»);
  - v60 «croyez-peut-être» («croyez peut-être»), «connaissance-bien» e «même-temps» (sem hífen);
  - nos inéditos, v84 «seriez-damné».
- **Espaço junto ao hífen** (1C3-04):
  - v10 «mettez-vous- entre»;
  - v22 «nous- même»;
  - nos inéditos, v83 «Jésus- Christ».
- **Palavras diferentes de 1883** (1C3-03):
  - v28 «En troisième lieu, dans ce monde» (1883 «3° Dans ce monde»);
  - v29 «Oh ! que ce jour» (1883 «O que ce jour»).
- **Letra a menos** (1C3-04): v80 «Sain-Esprit», inédito.

Corrigir qualquer um desses casos depende de decisão do responsável.

### Divergência identificada e corrigida no fechamento (v70)

O relatório da 1C3-07 listava v70 nesta seção, como divergência não coberta. Ao aprovar a Etapa 1 (19/12/2026), o responsável decidiu corrigi-la, e a correção foi feita na tarefa 1C3-08:

| sermão e lugar | forma anterior | forma adotada | em 1883 |
|---|---|---|---|
| v70, §1 (primeira linha do sermão, depois da epígrafe) | «Quelle bonté, M F., quelle» | «Quelle bonté, M. F., quelle» | «QUELLE bonté, M. F., quelle tendresse de la», com capitular ornada (p. 123 do PDF do tomo 4), vista na imagem |

- **Por que ficou fora da V13.** O levantamento da V13 foi feito sobre o OCR 1 (a camada de texto do PDF), que não lê a linha da capitular ornada: o trecho não teve com que ser comparado. O caso foi anotado na 1C2-03 e na medida da 1C2-13 (v70-001). A V13 não foi reaberta.
- **Forma anterior preservada.** «M F.» é a forma da camada de 1893 recebida (o texto de trabalho). Fica como variante em `revisao-1883/correcao-final-1c3.json` («variantes_1893»), com a decisão, a leitura de 1883 e a evidência. Como não há digitalização da edição de 1893 (V1), não se afirma que ela imprima assim.
- **Só esse ponto mudou:** o ponto depois de «M». Palavras, vírgulas, espaços, notas, chamadas, parágrafos e os outros 84 sermões ficaram como estavam. A mudança é a camada 1C3-08, depois da 1C3-06.

## 12. Prefácio de 1925: 80 sermões; 77 encontrados em 1883

- **O que diz o prefácio.** O prefácio da edição de 1925 (datado de Roma, 22 de abril de 1925) diz da primeira edição: «Cette première édition se composait de 80 sermons.». Fonte: a transcrição do site livres-mystiques.com, já citada no registro editorial («fontes»), página «Préface» do tomo 1, consultada em 17/12/2026.
- **O que se encontra em 1883.** Os quatro volumes de 1883 trazem 77 sermões: 20, 22, 19 e 16.
- **As tabelas dos volumes.** Foram vistas na imagem: tomo 1, p. 433–434 do PDF; tomo 2, p. 479–480; tomo 3, p. 419–420; tomo 4, p. 305–306. Listam 19, 22, 19 e 16 sermões, 76 ao todo.
  - A tabela do tomo 1 tem uma só entrada «Pour le jour de Noël. — Sur le Mystère», com a p. 109, que é a do segundo sermão de Natal (v06, «(Deuxième Sermon)»).
  - O primeiro sermão de Natal (v05, «POUR LE JOUR DE NOËL. Sur le Mystère.», p. 88 impressa, 106 do PDF) está no volume, mas não tem entrada na tabela.
- **O que não se afirma.** Não se sabe a que contagem o prefácio de 1925 se refere. Nenhuma explicação para a diferença entre 80 e 77 foi encontrada nos documentos do projeto. A anotação antiga das pendências, que sugeria outra forma de contar (os «fragments»), fica registrada como hipótese não verificada.

## 13. Contagens finais e verificação

| | |
|---|---|
| sermões | 85 (77 de 1883 e 8 inéditos) |
| parágrafos | 1.813 |
| palavras | 547.554 |
| notas | 1.252 (1883: 144; 1893: 1.103; projeto: 5; 1 sem chamada) |

Ferramentas `conferir`, todas com 0 erro no estado final:

- chamadas_1c3;
- inventario_notas_1893;
- pontuacao_1883;
- auditoria_tomo4;
- chamadas_1883;
- notas_1883;
- origem_notas;
- medida_1883;
- paragrafos_1c3;
- hifens_1c3;
- algarismos_1c3;
- divergencias_1c3;
- correcao_final_1c3;
- medida_final_1883;
- etapa1_consolidado.

A suíte de testes do repositório (`node --test ferramentas/testes/*.test.mjs`) passa inteira. O teste «1C3-07» confere:

- a medida final e o consolidado;
- as divergências não cobertas, ainda no texto;
- a preservação de v64 e de v65;
- a ausência de mudança nos sermões nesta tarefa.

O teste «1C3-08» confere a correção de v70 no lugar, a forma anterior registrada como variante, a decisão documentada, v70 fora das divergências não cobertas e nenhum outro sermão mudado.

## 14. O que vem depois

- **Pendências que só uma prova documental nova resolve** (seção 10.5):
  - os 10 ilegíveis;
  - v12;
  - as três notas de v47, v49 e v51;
  - v64;
  - Rodriguez;
  - os inéditos;
  - o prefácio de 1925.
- **Divergências não cobertas** (seção 11): corrigir qualquer uma depende de decisão do responsável.
- **Merge em `main` e publicação.** Dependem de autorização expressa do responsável; a aprovação da Etapa 1 e a tarefa 1C3-08 não os autorizam.
- **Revisão humana do site.** O site precisa de revisão humana, como etapa separada, depois da publicação autorizada.

## 15. Correção depois do encerramento (tarefa 2-19)

Esta seção foi acrescentada em 23/12/2026. As seções 1 a 14 ficam como no
encerramento, e o relatório consolidado (`etapa1-consolidado.json`) também.

Na revisão da tradução do v04 (tarefa 2-18, G-19 e R-v04-29), o revisor viu
na imagem de 1883 uma leitura que nenhuma tarefa da Etapa 1 tratava:

| Sermão | Lugar | Forma anterior | Forma adotada | Imagem de 1883 |
|---|---|---|---|---|
| v04 | §22 | «il y a !OO jours» | «il y a 100 jours» | p. 102 do PDF do tomo 1 |

- **Leitura:** o «1» dessa fonte parece um «!», e «OO» são a letra «O» no
  lugar do zero. A camada de texto do PDF lê «400». Na mesma página, a imagem
  confirma o «200 jours» do texto.
- **Por que ficou fora:** a V13 conferiu a pontuação e não registrou o «!»
  desse número; a 1C3-05 tratou dos algarismos no lugar de letras, não do
  contrário.
- **Autorização:** «Corrigir para 100» (responsável, 23/12/2026).
- **Aplicação:** camada «2-19», depois da «1C3-08», em
  `revisao-1883/correcao-pos-etapa1.json`. A forma anterior fica em
  «variantes_1893». Só esse número muda; os outros sermões, as notas e as
  chamadas ficam como estavam.
- **Contagens:** «palavras» do catálogo de v04 passa de 7.092 a 7.091; as
  contagens da seção 13 são as do encerramento.

O teste «2-19» confere a troca no lugar, a forma anterior registrada como
variante e nenhum outro sermão mudado.

## 16. Correção depois da publicação (tarefa 3-04)

Esta seção foi acrescentada em 23/12/2026. As seções 1 a 15 ficam como
estavam, e o relatório consolidado (`etapa1-consolidado.json`) também.

Na prévia do site (tarefa 3-03), apareceu na epígrafe latina do v80 um hífen
que a V19 e a 1C3-04 tinham mantido por falta de imagem:

| Sermão | Lugar | Forma anterior | Forma adotada | Imagem de 1883 |
|---|---|---|---|---|
| v80 | epígrafe | «misericordiam conse-quetur» | «misericordiam consequetur» | não há (inédito de 1893, V1) |

- **Leitura:** o hífen é o do corte de linha da transcrição: a epígrafe
  estava partida no @cabecalho em «CONSE-/QUETUR» (V19). A palavra é
  «consequetur» (Pr 28,13 na Vulgata).
- **Por que ficou fora:** a V19 e a 1C3-04 (V16) mantiveram os hífens dos
  inéditos à espera de uma digitalização da edição de 1893.
- **Autorização:** «Corrigir hífen v80» (responsável, 23/12/2026), só para
  este caso.
- **Aplicação:** camada «3-04», depois da «2-19», em
  `revisao-1883/correcao-hifen-v80.json`. A forma anterior fica em
  «variantes_1893». Só o hífen sai; o «ascondit» da mesma epígrafe, os outros
  23 hífens dos inéditos, os outros sermões, as notas e as chamadas ficam como
  estavam. A tradução traz a mesma correção no latim da epígrafe, e a sua
  conferência foi registrada de novo.
- **Contagens:** «palavras» do catálogo conta só os parágrafos e não muda.

O teste «3-04» confere a troca no lugar, a forma anterior registrada como
variante e nenhum outro sermão mudado.
