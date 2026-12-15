# Levantamento das diferenças do tomo 4 (Etapa 1C2, tarefa 1C2-02)

Feito em 12/12/2026, com autorização do responsável para as tarefas 1C2-01 e 1C2-02. **O texto de trabalho não foi alterado** e nada foi publicado. Dados: `levantamento-tomo4.json`; ferramenta: `ferramentas/homilias/vianney/levantamento_1883.py`.

## Método

Os 16 sermões de 1883 do tomo 4 (v64–v79) foram alinhados palavra por palavra com duas leituras independentes da digitalização de 1883: o OCR 1 (a camada de texto do PDF, a mesma das passadas dos tomos 1 a 3) e o OCR 2 (tesseract, o mesmo da passada V11). Cada diferença que o OCR 1 mostra recebe uma triagem:

- **confirmada**: o OCR 2 lê o mesmo que o OCR 1;
- **indeterminada**: o OCR 2 lê outra coisa ou não leu o trecho;
- **ruído**: o OCR 2 lê como o texto de trabalho (erro de leitura do OCR 1).

A triagem não decide nada: só ordena a conferência. Cada diferença será vista na imagem da página antes de qualquer decisão (1C2-03 em diante). «A conferir» = confirmadas + indeterminadas.

As palavras usam as passadas a e b de `revisao_1883.py`, com os mesmos ids (vNN-NNN, vNN-bNNN) que a 1C2-03 e a 1C2-05 vão decidir. As outras categorias são novas: pontuação (vNN-sNNN), hífens (vNN-hNNN), ortografia (vNN-oNNN), estrutura (vNN-eNNN), chamadas de nota (vNN-nNNN) e acentos que distinguem palavras ou formas (vNN-aNNN, contados em palavras). Cada diferença entra numa só categoria.

## Números

| categoria | achadas pelo OCR 1 | confirmadas | indeterminadas | ruído | a conferir |
|---|---:|---:|---:|---:|---:|
| palavras | 194 | 120 | 26 | 48 | **146** |
| estrutura | 12 | 6 | 4 | 2 | **10** |
| chamadas de nota | 2 | 2 | 0 | 0 | **2** |
| pontuação | 474 | 375 | 43 | 56 | **418** |
| hífens | 197 | 119 | 31 | 47 | **150** |
| ortografia | 216 | 137 | 11 | 68 | **148** |
| **total** | 1095 | 759 | 115 | 221 | **874** |

Mais 19 rodapés de 1883 que o OCR 1 leu no corpo da página: não são diferenças do texto (ficam para as tarefas de notas).

A conferir, por sermão:

| sermão | palavras | estrutura | chamadas | pontuação | hífens | ortografia | total |
|---|---:|---:|---:|---:|---:|---:|---:|
| v64 | 9 | 1 | 1 | 51 | 15 | 7 | **84** |
| v65 | 13 | 0 | 0 | 30 | 8 | 15 | **66** |
| v66 | 10 | 0 | 0 | 22 | 14 | 7 | **53** |
| v67 | 6 | 2 | 0 | 19 | 5 | 5 | **37** |
| v68 | 7 | 1 | 0 | 32 | 7 | 4 | **51** |
| v69 | 10 | 1 | 0 | 16 | 8 | 9 | **44** |
| v70 | 11 | 0 | 0 | 26 | 12 | 8 | **57** |
| v71 | 4 | 1 | 0 | 16 | 7 | 10 | **38** |
| v72 | 5 | 1 | 1 | 20 | 9 | 7 | **43** |
| v73 | 10 | 0 | 0 | 21 | 15 | 25 | **71** |
| v74 | 8 | 0 | 0 | 19 | 8 | 5 | **40** |
| v75 | 7 | 1 | 0 | 35 | 11 | 7 | **61** |
| v76 | 21 | 1 | 0 | 37 | 6 | 19 | **84** |
| v77 | 7 | 0 | 0 | 22 | 10 | 5 | **44** |
| v78 | 6 | 0 | 0 | 21 | 4 | 5 | **36** |
| v79 | 12 | 1 | 0 | 31 | 11 | 10 | **65** |
| **tomo 4** | 146 | 10 | 2 | 418 | 150 | 148 | **874** |

Por tipo (confirmadas / indeterminadas / ruído):

- **palavras**: acento que distingue palavras ou formas (a/à, fit/fît…) 19/2/25; falta-em-1883 1/0/0; palavra-trocada 75/11/8; primeira linha em letras espaçadas ou capitular (o OCR 1 lê mal) 0/3/2; trecho-divergente 0/4/0; variante 15/5/8; variante-pequena 10/1/5
- **estrutura**: enumeração estragada no texto de trabalho («!°») 1/2/0; número de seção ou enumeração 5/2/2
- **chamadas de nota**: chamada de 1883 sem chamada no texto neste ponto 2/0/0
- **pontuação**: outro sinal a mais no texto 5/3/7; outro sinal a mais no texto (fim de parágrafo) 0/0/4; outro sinal a menos no texto 32/2/7; outro sinal a menos no texto (fim de parágrafo) 1/1/0; sinal trocado 106/16/33; sinal trocado (fim de parágrafo) 3/5/0; travessão só em 1883 1/0/1; travessão só no texto 23/0/0; vírgula a mais no texto 76/6/1; vírgula a menos no texto 128/10/3
- **hífens**: duas palavras no texto, uma em 1883 3/8/28; hífen em 1883, não no texto 58/6/11; hífen em 1883, não no texto (no fim da linha em 1883) 8/0/1; hífen no meio da palavra só no texto 37/14/0; hífen no texto, não em 1883 11/2/0; uma palavra no texto, duas em 1883 2/1/7
- **ortografia**: acento em maiúscula 15/3/19; acentos 10/5/45; ligadura (œ, æ) 23/0/2; maiúscula e acento 0/2/0; maiúscula/minúscula 89/1/2

## Fora da contagem

- aspas (convenção “ ” do texto de trabalho): 589
- chamadas no mesmo ponto em 1883 e no texto: 23
- chamadas só no texto de trabalho (notas de 1893 ou do projeto): 170
- corte de palavra no fim da linha em 1883 (a mesma palavra): 36
- hífen de palavra composta que o OCR 1 juntou (c’est-à-dire…): 2
- números de seção e enumerações iguais: 86
- parenteses: sinais iguais no texto e no OCR 1: 216
- travessão depois do número de seção (convenção do texto de trabalho): 20

## Parênteses da decisão V11

Os 99 parênteses repostos na V11 e os 13 que já estavam continuam no texto (112 de 112). O levantamento tira os parênteses antes de comparar; nos trechos comparados, os 216 sinais de parênteses do texto coincidem com os do OCR 1. Seis diferenças de pontuação ficam junto de um parêntese (marcadas `junto_a_parentese_V11`): são vírgulas ou pontos fora ou dentro do parêntese, não o parêntese.

## Para onde vai cada grupo (plano da 1C2)

- **1C2-03**: palavras da primeira passada (37 a conferir).
- **1C2-05**: trocas curtas entre palavras (88), acentos que mudam a palavra ou a forma, como fit/fît e la/là (21), palavras juntas ou separadas, como «parles» × «par les» (14).
- **1C2-06**: números de seção e enumerações (10), incluindo três «!°» do texto de trabalho onde 1883 tem «1°»; estrutura já conhecida de v64 §16 («(Note du Saint.)» no meio da frase) e v74 §9/§10 (trecho que 1883 não tem).
- **1C2-07**: v71 (decisão V12, epígrafe no cabeçalho do texto de trabalho), v76 «oh !» × «ô» (v76-b016) e v77 «voisin, se» (v77-s018).
- **1C2-11**: duas chamadas de 1883 sem chamada no texto (v64-n001 e v72-n001, depois de «mort»).
- **Decisão do responsável**: pontuação (418) e hífen no meio da palavra (51).
- **Só registro, pela regra aprovada (não restaurar hífens, maiúsculas nem particularidades ortográficas)**: hífens de palavras compostas (85: très-bien, non-seulement, sur-le-champ; Notre-Seigneur só no texto) e ortografia (148: maiúsculas como Messe × messe, acentos, oe × œ).

## Observações

- **Pontuação**: nos tomos 1 a 3 a pontuação só foi comparada dentro e junto dos parênteses (V11 e opção 1). No tomo 4 o texto de trabalho difere de 1883 em vírgulas (204 confirmadas), sinais trocados (109), travessões de diálogo que só o texto tem (23) e alguns erros evidentes («Je crois en, Dieu», «recevons. c’est»).
- **Hífen no meio da palavra**: o texto de trabalho tem palavras partidas por um hífen de corte de linha («con-frérie», «com-bien», «pé-nitente»). Uma contagem automática aproximada, sem conferência, acha mais uns 54 no tomo 2, 1 no tomo 1, 2 no tomo 3 e 17 nos inéditos.
- **Limites**: só se compara o que fica entre duas palavras que o texto e o OCR 1 têm seguidas; a primeira linha dos sermões (letras espaçadas) e as capitulares o OCR 1 lê mal. Os dois OCR confundem às vezes 1 e 4 e o circunflexo do i.
- **Folhas de conferência**: 91 folhas (PNG), geradas pela ferramenta com os recortes das páginas; não ficam no repositório, que guarda os dados para gerá-las de novo.


## Depois do levantamento (12/12/2026)

O texto acima descreve o levantamento como foi apresentado. As duas decisões pedidas foram tomadas pelo responsável:

- **Pontuação (V13)**: os 418 itens ficam fora da 1C2-03; a pontuação dos quatro tomos terá uma passada própria depois da 1C2, com critério uniforme. A pontuação do tomo 4 não muda agora.
- **Hífen no meio da palavra (V14)**: os 51 casos entram na 1C2-03, conferidos um a um na imagem.

**1C2-03 (primeira passada)**: os 88 itens (37 palavras da passada a e 51 hífens) foram conferidos na imagem e decididos em `decisoes-tomo4.tsv`.

- Palavras: 23 leituras de 1883, 12 mantidos (o texto já está de acordo com 1883) e 2 remetidos à 1C2-06 (estrutura de v64 §16 e de v74 §9/§10).
- Hífens: os 51 saem. Em 33 a palavra está inteira na linha em 1883, e em 18 está partida só no fim da linha.
- Nenhum item ficou em dúvida.

A aplicação é a 1C2-04; até lá o texto de trabalho não muda. Detalhes em `registro-editorial.json` (1C2.tarefas.andamento).

**Fechamento da 1C2-03 (12/12/2026)**: um limite do levantamento apareceu na auditoria. As epígrafes do tomo 4 estão dentro do `@cabecalho`, em maiúsculas (forma da transcrição de 1893), e não num bloco `@epigrafe` como nos tomos 1 a 3. Como o levantamento só compara epígrafe e parágrafos, as 16 epígrafes do tomo 4 não foram comparadas com 1883 (há referências estragadas, como «(JOB., IX, 2L.)» em v74). A forma delas e a tarefa que as confere ainda dependem de decisão do responsável (`registro-editorial.json`, 1C2.revisao_do_plano).

**Fechamento editorial (12/12/2026)**: decisões do responsável sobre o que o levantamento deixou em aberto, sem aplicação ainda.

- **Epígrafes (V15)**: as 16 epígrafes de 1883 passam a bloco próprio na 1C2-06, com palavras e pontuação de 1883 e as maiúsculas do padrão dos tomos 1 a 3; v71 com a V12. A forma original e a transformação ficam registradas. As epígrafes dos 6 inéditos (v80–v85) têm a mesma forma e não estão na decisão: pendência aberta.
- **Ruído (V18)**: os 221 itens que a triagem classificou como ruído (palavras 48, estrutura 2, pontuação 56, hífens 47, ortografia 68) não foram vistos na imagem. A medida final da 1C2-13 separa os itens conferidos na imagem dos descartados só pela comparação dos OCR; concordância entre OCR não é confirmação documental.
- **Hífen no meio da palavra nos outros tomos (V16)**: os números da observação acima são estimativa, não contagem definitiva; o tratamento é da 1C3, com conferência na imagem de 1883 (nos inéditos não há 1883).

**1C2-05 (segunda passada), fase de conferência e decisão (13/12/2026)**: os 123 itens da 1C2-05 foram conferidos um a um na imagem de 1883 e decididos em `decisoes-tomo4-b.tsv`; o registro por item (sermão, bloco, página do PDF e página impressa, leitura atual, leitura de 1883, decisão, justificativa e caixas do recorte) está em `conferencia-tomo4-b.json`. A aplicação depende de autorização específica; até lá o texto de trabalho não muda.

- Escopo: 88 palavras da passada b (87 trocas curtas e v76-b016, reservado à 1C2-07), 21 acentos que distinguem palavras ou formas e 14 palavras juntas ou separadas. Pontuação, hífens de palavras compostas, ortografia e ruído ficam fora.
- Resultado: 78 leituras de 1883, 4 leituras de 1883 tiradas da imagem (a proposta do OCR estava errada ou levava pontuação), 39 mantidos (13 por erro evidente de 1883, decisão V5), 1 pendência (v66-b008) e 1 remetido à 1C2-07 (v76-b016).
- Se aplicadas, as decisões mudam 82 trechos, só palavras: a simulação numa cópia não mudou nenhum sinal de pontuação, hífen, parêntese, aspa, chamada de nota, nota ou cabeçalho.
- Páginas: no tomo 4 a página impressa é a do PDF menos 8 (conferido no cabeçalho de 89 das 94 páginas usadas; as outras 5 abrem um sermão e não têm número).

**1C2-05, aplicação (13/12/2026)**: v66-b008 foi decidido pelo responsável (trecho inteiro trocado por «ne l’avaient pas chassé.», com a aspa do texto). As 83 alterações (78 leituras de 1883, 4 tiradas da imagem e v66-b008) foram aplicadas; os 39 mantidos e v76-b016 (1C2-07) não mudaram. O resultado é idêntico à simulação; pontuação, hífens, parênteses, aspas, chamadas de nota e notas ficaram iguais. Registro item a item: `registro-tomo4-b.json`.

**1C2-06, conferência e decisão (14/12/2026)**: números de seção, enumerações, estrutura e epígrafes, conferidos na imagem de 1883. Nada foi aplicado; a aplicação depende de autorização específica.

- Estrutura (12 itens, registro completo em `estrutura-tomo4.json`): os 10 itens de estrutura do levantamento (6 números de seção e enumerações e os 4 algarismos soltos da passada a) e os 2 itens da V17. Três «!°» do texto de trabalho viram «1°», como em 1883 (v67-e002, v68-e001, v71-e001); v64-e001, v67-e001 e v72-e001 já estão de acordo com 1883. Os algarismos soltos de v69, v75, v76 e v79 são restos das chamadas das notas sem chamada desses sermões (camada de 1893; em 1883 não há nada nesses pontos) e vão para a 1C2-11.
- v74-002: o §9 é o fim da nota 9, que reproduz a nota K do fim do volume de 1883 (pp. 291–293); o trecho volta, sem mudança, para a nota, e a frase «assure que leurs peines», contínua em 1883 (p. 188), volta a ser um parágrafo só. v64-007: «(Note du Saint.)» não está em 1883 e não há prova de onde vinha; fica como pendência (V17), sem mudança.
- Epígrafes (registro em `epigrafes-tomo4.json`): as 16 de 1883 (V15), com palavras e pontuação de 1883 e as maiúsculas do padrão dos tomos 1 a 3, e as 5 dos inéditos v80–v84 (V19), só com maiúsculas e linhas; v85 não tem epígrafe; a referência de v71 fica para a 1C2-07 (V12). Ligaduras e acentos que não distinguem palavras ficam como no texto de trabalho (V11).
- As trocas de estrutura estão em `decisoes-tomo4-c.tsv` (comando `manual` de `revisao_1883.py`); as epígrafes, em `epigrafes-tomo4.json` (`epigrafes_1883.py conferir` e `simular`). A simulação numa cópia mudou só v64–v84, e só no que foi decidido; as ferramentas reconhecem os blocos @epigrafe do tomo 4.

**1C2-06, aplicação (14/12/2026)**: por autorização específica do responsável, aplicadas só as decisões da fase de conferência.

- O que mudou: os três «!°» → «1°» (v67, v68, v71); as 16 epígrafes de 1883 (V15) e as 5 dos inéditos v80–v84 (V19) em bloco @epigrafe, logo depois do @cabecalho; em v74, o trecho do antigo §9 voltou inteiro ao fim da @nota 9 (nota K de 1883) e a frase «assure que leurs peines» ficou contínua, como em 1883, com 14 parágrafos em vez de 16 (também no catálogo; o resto do catálogo fica para a 1C2-13).
- Comandos: `revisao_1883.py manual 4 revisao-1883/decisoes-tomo4-c.tsv` (grava `registro-tomo4-c.json`) e `epigrafes_1883.py aplicar` (só grava se todas as conferências passarem; idempotente). Os 87 arquivos de `frances/` saíram idênticos, byte a byte, aos da simulação aprovada.
- Sem mudança: v64 «(Note du Saint.)» (pendência V17), a referência de v71 (V12, 1C2-07), os algarismos soltos de v69, v75, v76 e v79 (1C2-11) e v85, que não tem epígrafe.

**1C2-07 (14/12/2026)**: as três divergências adiadas da V11, conferidas na imagem de 1883 e aplicadas (`decisoes-tomo4-d.tsv`, registro em `registro-tomo4-d.json`).

- v71-d001: a referência da epígrafe passa de «(LÉVIT., XIXX, 2.)» a «(Lévit., xix, 2.)», como em 1883 (p. 135), pela V12.
- v76-b016: «(divine), oh ! qu’elle» passa a «(divine), ô qu’elle», como em 1883 (p. 231), pela V11.
- v77-s018: «d’un voisin se prêtera» passa a «d’un voisin, se prêtera», com a vírgula de 1883 (p. 243), pela V11; este item não entra na passada de pontuação (V13).
- O resultado é idêntico à simulação; só esses três trechos mudaram.

**1C2-08, fase de revisão (14/12/2026)**: revisão das 165 alterações aplicadas da 1C2-04 à 1C2-07, à procura de leituras do OCR aplicadas por engano. Nenhum texto foi alterado.

- Triagem automática (`revisao_registros_1883.py triar`, critérios A a F): 40 alterações sinalizadas, 125 sem nenhum critério acionado; as 165 leituras aplicadas estão no texto atual.
- As 40 sinalizadas foram vistas de novo na imagem de 1883, ampliada: 40 confirmadas, nenhum erro, nenhuma inconclusiva. Registro item a item em `revisao-registros-tomo4.json`.
- Observações fora do escopo: o «:» de «moyens: se servait-il» (v64), que 1883 não imprime (passada de pontuação, V13); «an mystère» e «de foi enseignées» no trecho devolvido à nota 9 de v74, onde 1883 imprime «au mystère» e «de foi, enseignées» (1C2-09); formas com hífen interno em v38, v39, v43, v82 e v83 (1C3, V16).

**1C2-09, fase de conferência e decisão (14/12/2026)**: notas de 1883 do tomo 4, sem aplicação. Nada mudou em `frances/` nem no catálogo.

- Na imagem de 1883: 32 rodapés com as suas 32 chamadas (contagem conferida com o segundo OCR) e as 12 partes das notas do fim do volume (A nº 1 a nº 3, B, C, J nº 1 e nº 2, K, L, L nº 2, N, O).
- 34 notas de 1883: 30 têm nota no texto de trabalho (24 com diferenças, a receber o texto de 1883 pela V3; 6 já iguais) e 4 não têm (inclusão proposta em v65, v72, v73 e v77). As outras 183 notas de v64–v79 não são de 1883.
- Duas dúvidas, com opção recomendada: o texto da nota a acrescentar em v72 (rodapé «Voir note A, à la fin du volume.») e a correspondência da nota 3 de v75 com a nota L nº 2.
- Registro item a item em `notas-tomo4.json`; conferência e simulação numa cópia com `notas_1883.py conferir` e `simular`.
- Duas diferenças do corpo que este levantamento não acusou, anotadas para a medida final (1C2-13): em v77, «(sermon sur le martyr des Machabées)», que é a forma de 1893 do rodapé «Trait déjà cité, p. 46.» (tratada na 1C2-09, item v77-1883-3); em v65, «cahos» (1883) × «chaos» (texto), fora do escopo, sem mudança.

**1C2-09, dúvidas decididas (14/12/2026, V20)**: só as decisões editoriais; a aplicação não foi autorizada e nada mudou em `frances/`.

- v72: a nota a acrescentar recebe o texto da nota A nº 3, a que remete o rodapé de 1883 «Voir note A, à la fin du volume.»; a leitura «p. 88» da nota 13, confirmada na imagem, é a que vale.
- v75: a nota 3 fica com a redação atual; a nota L nº 2 entra como nota independente, com a redação de 1883, logo depois da nota 3; a correspondência entre as duas fica registrada como provável, sem as declarar a mesma nota.
- Contagem depois da V20: 23 notas a receber o texto de 1883, 6 já iguais, 5 inclusões (v65, v72, v73, v75, v77); 184 notas de v64–v79 não são de 1883.

**1C2-09, aplicação (14/12/2026)**: por autorização específica do responsável, aplicadas as decisões da conferência e a V20 (`notas_1883.py aplicar`; registro em `registro-notas-tomo4.json`).

- 23 notas passam ao texto de 1883 (a redação de 1893 fica no registro como variante); 6 ficam como estavam (já iguais a 1883); 5 notas acrescentadas: v65, v72 (nota A nº 3), v73, v75 (nota L nº 2, nota 4, logo depois da nota 3, que não muda) e v77 (o parêntese de 1893 sai do corpo e fica como variante).
- Os 16 sermões saíram idênticos à simulação aprovada; o corpo só mudou nos pontos das inclusões; cabeçalhos, epígrafes e parágrafos iguais. As notas renumeradas (v65, v72, v73, v75) têm o número novo no registro.
- Sem mudança: «(Note du Saint.)» de v64 (V17) e o catálogo (as contagens de notas de v65, v72, v73, v75 e v77 ficam para a 1C2-13).

**1C2-10 (14/12/2026)**: cabeçalhos de 1883 (V4) nos 16 sermões de 1883, conferidos na imagem da primeira página de cada um (`cabecalhos-tomo4.json`; `cabecalhos_1883.py`).

- Mudados (9): v64 «Sur la Croix» em caixa baixa; v66 e v71 um só espaço depois de «1er»; v67 e v68 «SAINTE VIERGE» por extenso (v67 sem o ponto final do título); v71 e v73 sem «(PREMIER SERMON)»; v76 «POUR» / «LA FÊTE DE LA DÉDICACE» nas linhas de 1883; v77 sem «SERMON»; v78 o título numa linha, sem ponto final.
- Já iguais a 1883 (7): v65, v69, v70, v72, v74, v75, v79.
- Só os blocos @cabecalho mudaram. O cabeçalho de 1893 fica no registro e no catálogo; o campo `cabecalho_1893` do catálogo fica para a 1C2-13.

**Aprovação (14/12/2026)**: a 1C2-09 e a 1C2-10 foram aprovadas pelo responsável (pontos de controle b9cf3ff e 503b7f9).

**1C2-11, fase de conferência e decisão (14/12/2026)**: chamadas de nota de v64–v79, sem aplicação. Nada mudou em `frances/` nem no catálogo.

- As 32 chamadas de 1883 vistas na imagem ampliada: 29 no mesmo ponto do texto de trabalho; 1 ausente com vestígio (v64 «Tout-Puissant 3.», nota A nº 1); 1 deslocada (v64, nota A nº 3: 1883 em «un mort (1) qui», o texto em «marcher»); 1 chamada única de 1883 para as duas partes da nota L de v75.
- No texto de trabalho: 213 chamadas e 218 notas examinadas; 5 notas sem chamada (v64, nota A nº 1; v69, v75, v76 e v79, de 1893), todas com vestígio no ponto; nenhuma nota emendada em outra.
- Decisões propostas: 6 que alteram o texto (v64-k01, v64-k02, v69-k01, v75-k01, v76-k01, v79-k01) e 3 de manter (v64-m01, nota A nº 2 em «abîmes»; v75-m01, nota L em «souffrir», provável; v75-m02, nota L nº 2, V20). Correspondências: 31 confirmadas na imagem, 4 pelo vestígio, 2 prováveis, 0 inconclusivas.
- Registro item a item em `chamadas-tomo4.json`; conferência e simulação numa cópia com `chamadas_1883.py conferir` e `simular` (0 erros; só 7 trechos do corpo mudariam, além dos números das chamadas).
- Fora do escopo, anotados sem mudança: espaços soltos junto da pontuação e de chamadas e v74 «moi 1 ”» (V13); algarismos por letras na transcrição, que este levantamento não acusou (1C2-13); v64 «(Note du Saint.)» (V17).

**1C2-11, aplicação (14/12/2026)**: fase de conferência aprovada; por autorização específica do responsável, aplicadas só as seis decisões que alteram o texto (`chamadas_1883.py aplicar`; registro em `registro-chamadas-tomo4.json`).

- v64: a chamada da nota A nº 1 entra em «Tout-Puissant», no lugar do vestígio «3.» (v64-k01); a da nota A nº 3 sai de «marcher» e vai para «un mort», onde 1883 a imprime (v64-k02).
- v69, v75, v76 e v79: o algarismo solto vira a chamada da nota de 1893 que estava sem chamada (v69-k01, v75-k01, v76-k01, v79-k01).
- As notas desses cinco sermões foram renumeradas na ordem das chamadas, com o mesmo texto; nenhuma ficou sem chamada. Os 5 arquivos saíram idênticos à simulação aprovada.
- Sem mudança: v64-m01 (nota A nº 2 em «abîmes»), v75-m01 (nota L em «souffrir»), v75-m02 (nota L nº 2, V20), v64 «(Note du Saint.)» (V17) e o catálogo (contagens de notas na 1C2-13).

**Aprovação (15/12/2026)**: a aplicação da 1C2-11 foi aprovada pelo responsável (ponto de controle 6954317).

**1C2-12, fase de levantamento, conferência e decisão (15/12/2026)**: origem documental de cada nota de v64–v85 (V10), sem aplicação. Nenhuma marca de origem foi posta nos arquivos; nada mudou em `frances/` nem no catálogo.

- 314 notas examinadas: 34 de 1883, 280 de 1893, 0 do projeto, 0 inconclusivas. Registro nota a nota, com a evidência, em `origem-notas-tomo4.json` (`origem_notas.py levantar`, `conferir`, `simular`).
- 1883: as notas do inventário feito na imagem na 1C2-09, com página e identificação; 29 também estão na transcrição de 1893; 5 foram acrescentadas pela 1C2-09 (v65, v72 nota A nº 3, v73, v75 nota L nº 2, v77).
- 1893: não basta a ausência em 1883. Cada uma tem o texto recebido na importação e aparece como rodapé numerado da transcrição de 1893 dentro das páginas do seu sermão; 96 delas são dos inéditos v80–v85 (V1).
- Origem e redação são coisas distintas: a nota de 1883 que recebeu o texto de 1883 (V3) é de 1883 por estar impressa em 1883; a redação de 1893 fica como variante. A transcrição troca «Vénérable» por «Saint» (provado em 13 notas de 1883); 20 notas de 1893 que trazem esse «Saint» ficam com origem 1893 e ressalva de redação.
- Casos de atenção sem mudança de decisão: v64 nota 7 (antes 6, «(Note du Vénérable.)», 1883) não decide a V17; v74 nota 9 é a nota K; v75 notas 3 (1893) e 4 (L nº 2, 1883) distintas (V20); v77 nota 6 com a variante de 1893 no registro.
- Comentários alheios à obra (plano da 1C2-12): 7 notas de 1893 achadas por termos ou por tamanho e lidas inteiras; todas ligadas à obra; nenhuma comparável à de v21.
- Simulação das marcas numa cópia: 0 erros; só as 314 linhas `@nota` mudam (34 com « 1883», 280 com « 1893»).
- Fora do escopo, anotados: a fórmula «(Note du Saint.)» da transcrição corresponde a «(Note du Vénérable.)» de 1883, fato útil à V17 sem decidi-la; a mesma ressalva de redação nas notas de 1893 dos tomos 1 a 3 (1C3); `notas_por_origem` do catálogo (1C2-13).

**1C2-12, aplicação (15/12/2026)**: fase de conferência aprovada; por autorização do responsável, as marcas de origem decididas postas nos 22 sermões v64–v85 (`origem_notas.py aplicar`; registro em `origem-notas-tomo4.json`, campo `aplicacao`).

- 314 cabeçalhos de nota marcados: 34 `@nota N 1883` e 280 `@nota N 1893`; nenhuma nota sem marca.
- Os 22 arquivos saíram idênticos à simulação aprovada; só as linhas `@nota` mudaram. Corpo, textos das notas, chamadas e numeração iguais.
- Sem mudança: o catálogo (`notas_por_origem` e contagens na 1C2-13) e v64 «(Note du Saint.)» (V17).
- Achado fora do escopo: `notas_1883.py conferir`, da 1C2-09, acusa 44 diferenças desde a renumeração da 1C2-11 (só nos sermões renumerados; nenhuma de texto). Fica para a 1C2-14.

**Aprovação (15/12/2026)**: a aplicação da 1C2-12 foi aprovada pelo responsável (ponto de controle 65b6cbd).

**1C2-13, catálogo e medida final (15/12/2026)**: por autorização do responsável, numa só execução (conferência e aplicação). Nenhum texto de sermão, nota, chamada, cabeçalho ou epígrafe mudou.

- Medida final em `medida-tomo4.json` (`medida_1883.py medir` e `conferir`). Antes: o levantamento da 1C2-02 (1114 diferenças; refeito com a ferramenta atual sobre o texto de b1b5139, o resultado é o mesmo, item a item). Depois: o mesmo levantamento, com os mesmos dois OCR, sobre o texto revisto: 982 diferenças, todas com explicação; nenhuma ficou sem explicação.
- Separação pedida pela V18: 103 vistas na imagem (1C2-03 8, 1C2-05 39, 1C2-06 32, 1C2-09 19, 1C2-13 5) e 879 não vistas: 422 de pontuação (V13), 150 de ortografia e 85 de hífen de palavra composta ou palavra junta ou separada sem mudança de palavra (V11, fora do escopo da 1C2) e 222 em que o segundo OCR lê como o texto (V18). A concordância dos OCR não foi tratada como confirmação.
- 173 diferenças de antes desapareceram, cada uma ligada à decisão que a resolveu (1C2-03, 1C2-05, 1C2-06, 1C2-07, 1C2-11); 941 continuam (pareadas com as de antes) e 41 são novas: 28 nas epígrafes, comparadas desde que a 1C2-06 as pôs em bloco próprio (explicadas pelo registro das epígrafes), 5 primeiras linhas com capitular ornada (v67, v68, v70, v74, v75), vistas na imagem nesta tarefa, e as outras de pontuação, ortografia ou ruído expostas por trocas vizinhas.
- Quinta classe da V18 (fora da contagem do levantamento): cada mudança de contador entre antes e depois foi localizada e explicada (chamadas da 1C2-09 e da 1C2-11, «1°» da 1C2-06, parênteses das referências das epígrafes, três aspas alinhadas depois de trocas decididas, e em v77 o «(» da referência da epígrafe que o OCR 1 lê «{»). Os 112 parênteses da V11 continuam no texto; 5 trechos foram mudados por decisões posteriores e estão registrados.
- Catálogo dos 22 sermões do tomo 4, a partir dos arquivos aprovados: `cabecalho` (forma de 1883 nos 16 de 1883; nos inéditos, sem a epígrafe), `cabecalho_1893` (v64–v79, a forma recebida com a epígrafe), `titulo` e `ocasiao` recalculados como nos tomos 1 a 3 (em sete sermões o título era a referência da epígrafe), contagens de parágrafos, notas e palavras, `notas_por_origem` e `revisao_1883` (v64–v79). Os inéditos v80–v85 ficam como v14 e v17.
- Linha `@conferencia` de v64–v79: «revisto pela edição de 1883 (tarefas 1C2-03 a 1C2-12)…», com os registros, a pontuação pendente (V13) e as diferenças não vistas (V18). Só essa linha mudou nos arquivos.
- Fora do escopo: pontuação (V13), ortografia e hífens de palavras compostas (V11; hífens internos dos outros tomos na 1C3, V16), v64 «(Note du Saint.)» (V17) e `notas_1883.py conferir` (1C2-14).

**Aprovação (15/12/2026)**: a 1C2-13 foi aprovada pelo responsável (ponto de controle 235ed4d).

**1C2-14, testes e diffs (15/12/2026)**: por autorização do responsável, junto com a 1C2-15 («Sim pode fazer elas juntas»). Nenhum texto de sermão, nota, chamada, cabeçalho, epígrafe ou catálogo mudou.

- Auditoria dos diffs em `auditoria-tomo4.json` (`auditoria_tomo4.py auditar` e `conferir`). Os 9 commits que mudaram v64–v85 desde b1b5139 (1C2-04, 05, 06, 07, 09, 10, 11, 12 e 13; a 1C2-08 não mudou texto) foram refeitos, cada sermão a partir do arquivo do commit anterior, só com o registro da tarefa do commit: 198 comparações (9 × 22), todas iguais letra por letra. Nenhum arquivo dos outros tomos mudou desde b1b5139.
- Camada de 1893: as 61 formas que saíram do texto (21 epígrafes recebidas, 23 notas e o parêntese de v77 da 1C2-09, 16 cabeçalhos) estão guardadas nos registros e são iguais ao texto que estava no arquivo.
- Contagens de cada sermão antes e depois (parênteses do corpo e das notas, chamadas, notas, parágrafos), cada mudança atribuída à sua tarefa; os 112 parênteses da V11 continuam no texto; os inéditos só mudaram na epígrafe (V19) e nas marcas de origem.
- Nenhuma mudança sem decisão; nada a corrigir no texto; a condição de parada antes do relatório não se aplicou.
- `notas_1883.py conferir` ajustada à renumeração da 1C2-11 (compõe as renumerações da 1C2-09 e da 1C2-11): 218 notas, 0 erros (antes, 44 diferenças, nenhuma de texto). Só a ferramenta mudou.
- Testes estendidos ao tomo 4 (decisões e registros, remetidas resolvidas, V3, V4, V10, estado da revisão no catálogo) e à auditoria; 542 de 542 passam; sete provas negativas numa cópia, todas acusadas.

**1C2-15, parada e correção dos 8 algarismos (15/12/2026)**: ao rever as pendências para o relatório, apareceram oito algarismos no lugar de letras no texto do tomo 4, anotados na 1C2-11 para a medida final e não tratados na 1C2-13; o levantamento não os acusa, por isso não estavam na medida. Pela condição da autorização, o relatório parou e o caso foi ao responsável, que decidiu «Corrigir os 8 casos».

| Decisão | Página de 1883 (PDF) | Antes | Depois |
|---|---|---|---|
| v64-f001 | 16 | «Sauveur ?... 0 mon Dieu !» | «Sauveur ?... O mon Dieu !» |
| v64-f002 | 17 | «péché ? 0 mon Dieu,» | «péché ? O mon Dieu,» |
| v64-f003 | 24 | «toute 1a cour» | «toute la cour» |
| v65-f001 | 45 | «a tracé 1e chemin» | «a tracé le chemin» |
| v69-f001 | 119 | «découpée ! 0 mon Dieu,» | «découpée ! O mon Dieu,» |
| v73-f001 | 175 | «“ 0 mon Dieu, s’écrie» | «“ O mon Dieu, s’écrie» |
| v73-f002 | 186 | «Fils. 0 Père éternel» | «Fils. O Père éternel» |
| v75-f001 | 211 | «comme i1 l’a fait» | «comme il l’a fait» |

- Os oito conferidos na imagem de 1883 (recortes ampliados): 1883 imprime a letra. Decisões S em `decisoes-tomo4-e.tsv`, registro em `registro-tomo4-e.json`; aplicadas com `revisao_1883.py manual`, depois de simulação idêntica numa cópia. Só o algarismo mudou; a pontuação e o espaçamento do texto de trabalho ficam (V11, V13).
- Só 8 linhas de corpo mudaram em v64, v65, v69, v73 e v75; notas, chamadas, marcas de origem, cabeçalhos, epígrafes e parágrafos iguais; nenhum outro sermão mudou. Nenhum algarismo no lugar de letra continua no corpo de v64–v79 (o «1» de «moi 1 ”», v74, é da V13).
- Medida refeita sobre o texto corrigido: 982 → 980 diferenças restantes (103 vistas na imagem, 877 não vistas: V13 421, V18 221, V11 150, V11/V14 85), todas explicadas. Deixam de ser acusadas a pontuação junto do «0» em v64 (v64-s016) e em v73 (v73-s022); uma aspa de v73 deixa de alinhar com o OCR 1, explicado.
- Catálogo: palavras de v64, v69 e v73; contagens da revisão de v64, v65, v69, v73 e v75; `registro-tomo4-e.json` nos registros dos 16 sermões. A linha `@conferencia` não mudou (continua a citar as tarefas 1C2-03 a 1C2-12).
- Auditoria: o texto de agora é o do commit 235ed4d com só as trocas registradas da correção (`correcoes_posteriores`, `sha256_atual`).
- O mesmo erro nos tomos 1 a 3 (corpo e notas de 1893) e nos inéditos fica para a 1C3.
- Testes: 543 de 543; quatro provas negativas numa cópia, todas acusadas.

**1C2-15, relatório (15/12/2026)**: `RELATORIO-TOMO4.md`, nos moldes do tomo 3, com os números de todos os registros, a correção dos 8 algarismos, a medida final (V18), a auditoria, a situação de cada tarefa e as pendências (V17, V13, V18, 1C3, V1). A página com os recortes de 1883 das 173 alterações do corpo e das folhas de epígrafes, cabeçalhos, rodapés e chamadas foi enviada ao responsável, fora do repositório. Teste novo; 544 de 544. Parada para a avaliação do responsável (1C2-16).
