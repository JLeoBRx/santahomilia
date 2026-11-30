# Revisão do tomo 1 pela edição de 1883 (Etapa 1A)

Concluída em 30/11/2026, no ramo de trabalho; nada foi publicado. Falta a aprovação do responsável antes do tomo 2 (Etapa 1B).

## O que foi feito

O texto de trabalho dos 20 sermões de 1883 do tomo 1 (v01–v22, menos os inéditos v14 e v17, que seguem a decisão V1) foi alinhado palavra por palavra com a digitalização de 1883. Para **cada** diferença que sobrou depois de descontado o ruído do OCR, a linha correspondente da página de 1883 foi recortada e conferida na imagem (folhas de conferência), e só então decidida. Não houve amostragem.

Foram três verificações:

1. **Primeira passada** (`decisoes-tomo1.tsv`, `registro-tomo1.json`): 1.011 diferenças — palavras ou trechos diferentes, a mais ou a menos.
2. **Segunda passada** (`decisoes-tomo1-b.tsv`, `registro-tomo1-b.json`): 310 trocas curtas entre palavras reais que a triagem da primeira tomava por ruído do OCR (nous/vous, le/les, notre/votre, singular/plural…).
3. **Terceira verificação** (`decisoes-tomo1-c.tsv`, `registro-tomo1-c.json`): números de seção (1°, 2°… / I., II.…) e as diferenças que ainda restavam: 4 correções.

Cada decisão tem uma das ações: **A** (leitura de 1883 aplicada), **T** (leitura de 1883 tirada da imagem, porque o OCR errou), **S** (trecho trocado pela leitura de 1883 com a pontuação de 1883), **M** (mantido: o texto de trabalho já está de acordo com 1883 e a diferença é erro do OCR, ou é erro tipográfico evidente de 1883), **X** (resolvido junto com outro item). Nenhum item ficou em dúvida. Nos registros, «antes» guarda a leitura do texto de trabalho (edição de 1893): é a variante de 1893 de cada troca.

## Números

| | |
|---|---:|
| diferenças conferidas na imagem | 1.325 |
| trocadas pela leitura de 1883 (A, T, S) | 1.194 |
| mantidas: erro do OCR ou erro tipográfico de 1883 (M) | 43 |
| resolvidas junto com outra (X) | 88 |
| em dúvida | 0 |
| diferenças reais com 1883 antes da revisão (medida automática) | 1.498 |
| depois da revisão | 48, todas explicadas: capitulares, itálicos e letras que o OCR leu mal, e erros evidentes de 1883 não reproduzidos |

Por sermão:

| sermão | título | conferidas | trocadas | mantidas | agrupadas | diferenças antes | depois |
|---|---|---:|---:|---:|---:|---:|---:|
| v01 | Sur le Jugement dernier | 106 | 101 | 2 | 3 | 119 | 2 |
| v02 | Sur les vérités éternelles | 118 | 117 | 1 | 0 | 130 | 1 |
| v03 | Sur le respect humain | 101 | 94 | 2 | 5 | 123 | 1 |
| v04 | Sur la Satisfaction | 110 | 108 | 1 | 1 | 122 | 3 |
| v05 | Sur le Mystère | 77 | 66 | 5 | 6 | 89 | 6 |
| v06 | Sur le Mystère | 51 | 51 | 0 | 0 | 59 | 0 |
| v07 | Sur la Sanctification du Chrétien | 59 | 59 | 0 | 0 | 63 | 0 |
| v08 | Sur les Rois Mages | 59 | 52 | 2 | 5 | 77 | 2 |
| v09 | Sur le Mariage | 99 | 88 | 2 | 9 | 107 | 2 |
| v10 | Sur la prière d’un pécheur qui ne veut pas quitter le péché | 66 | 53 | 3 | 10 | 80 | 3 |
| v11 | Sur l’enfer des Chrétiens | 70 | 65 | 0 | 5 | 84 | 1 |
| v12 | Sur les ennemis de notre salut | 68 | 62 | 1 | 5 | 74 | 1 |
| v13 | Sur la parole de Dieu | 112 | 85 | 3 | 24 | 121 | 4 |
| v15 | Sur les tentations | 42 | 37 | 2 | 3 | 43 | 2 |
| v16 | Sur les Indulgences. | 47 | 43 | 4 | 0 | 53 | 4 |
| v18 | Sur la mort du pécheur | 13 | 10 | 3 | 0 | 12 | 3 |
| v19 | Délai de la Conversion | 28 | 19 | 8 | 1 | 30 | 8 |
| v20 | Sur la Contrition | 34 | 26 | 4 | 4 | 42 | 5 |
| v21 | JEUDI SAINT | 45 | 38 | 0 | 7 | 48 | 0 |
| v22 | Le péché renouvelle la passion de Jésus-Christ | 20 | 20 | 0 | 0 | 22 | 0 |

## Outras correções

- **Caracteres nulos**: 188 caracteres sem correspondência Unicode no texto de trabalho (o glifo do ordinal depois de números) foram lidos como «°» depois de algarismo e «e» depois de numeral romano. A extração foi corrigida para não repetir o defeito.
- **v13**: a epígrafe tinha erros de digitação («Beau qui audiunt verbum Pei») e ficou como em 1883 («Beati qui audiunt verbum Dei»).
- **v16**: 1883 abre um ponto novo («En troisième lieu, nous disons qu’il faut être véritablement repentant…») que o texto de trabalho não tinha; o sermão passou de 22 para 23 parágrafos.
- **Numeração das seções**: v02 «4°» → «3°», v04 «5°» → «4°», v20 sem o «3°» antes de «Troisième condition», como em 1883.

## Notas de 1883

As notas editoriais do fim do tomo 1 de 1883 («Notes», notas A, D, G, H, I, M, N, O e R) foram conferidas uma a uma (`notas-tomo1.json`). Todas já estavam no texto de trabalho como notas de rodapé, na redação de 1893, exceto a **nota M nº 2** (v13: «Ces paroles, que le Vénérable attribue à saint Thomas, sont de saint Paul…»), que foi acrescentada e marcada «Note de l’édition de 1883».

## Para o responsável decidir

1. **Epígrafe de v11**: 1883 imprime «Ubi erit fletus et stridor dentium»; a Vulgata e o texto de trabalho, «Ibi». Ficou «Ibi» até a decisão.
2. **Redação das notas**: nas notas, 1883 diz «le Vénérable» e «Note du Vén.»; o texto de trabalho (1893) diz «le Saint» e «Note du Saint». Restaurar a redação de 1883 ou manter a de 1893?
3. **Cabeçalhos**: 1893 acrescenta «(PREMIER SERMON)» onde há dois sermões no mesmo dia e os subtítulos «Sur la Sanctification du Chrétien» (v07) e «Sur les Rois Mages» (v08), que 1883 não tem. Manter no texto francês ou seguir 1883 (usando os subtítulos só no catálogo)?
4. **Erros evidentes de 1883**: não foram reproduzidos (ficou a forma correta e o caso está registrado como M): «n’aie» por «n’ait» (2 vezes, v09), «ils commença» (v18), «veux-tu reste» (v19), «représentant» por «représentent» (v20), palavras repetidas na quebra de linha («dans dans», «de de»). Confirmar o critério para os tomos 2 a 4.

## Como refazer

```
python3 ferramentas/homilias/vianney/revisao_1883.py preparar 1 <pasta>      # itens e folhas de conferência
python3 ferramentas/homilias/vianney/revisao_1883.py preparar 1 <pasta> b    # segunda passada
python3 ferramentas/homilias/vianney/revisao_1883.py aplicar 1 <pasta> dados/homilias/vianney/revisao-1883/decisoes-tomo1.tsv
python3 ferramentas/homilias/vianney/revisao_1883.py catalogo 1
```

As decisões valem para o texto em que foram tomadas: a primeira passada, para o texto anterior à revisão; a segunda, para o texto depois da primeira; a terceira, para o texto depois da segunda.
