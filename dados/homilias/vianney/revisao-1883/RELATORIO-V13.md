# V13 — Pontuação dos quatro tomos: levantamento e conferência na imagem de 1883

> As seções 1 a 6 registram a fase de levantamento e conferência, como foram apresentadas ao responsável. A aplicação, autorizada depois, está na seção 7. As seções 7.1 a 7.10 descrevem a aplicação como foi apresentada; a decisão do responsável sobre os 17 não aplicados e o estado final estão na seção 7.11.

**Estado:** levantamento, conferência e registro das decisões concluídos em 2026-12-16, nos quatro tomos.
**Nada foi aplicado ao texto oficial.** A aplicação depende de autorização separada do responsável
(autorização do início: 1C2-16, 2026-12-15, `registro-editorial.json`, `etapas.etapa_1.passada_de_pontuacao`).

## 1. Método

- **Levantamento.** Mesma ferramenta e mesmo método nos quatro tomos (`ferramentas/homilias/vianney/levantamento_1883.py`
  sobre o texto atual, categoria pontuação). Cada item é uma diferença de pontuação entre o texto de trabalho e a camada
  de texto do PDF de 1883 (OCR 1). Os sinais contados são , ; : . ! ? …, e o travessão entre duas palavras.
  - **Tomo 4:** o ponto de partida são as 421 diferenças da medida final (1C2-13). A elas se somam 57 itens de
    pontuação que o segundo OCR lia como o texto e que a medida não tinha visto na imagem (V18), e 2 itens já tratados
    na 1C2-06. Total: 480 itens.
  - **Tomos 1 a 3:** levantamento novo, comparável ao do tomo 4.
- **Conferência.** Cada item foi visto na imagem da página de 1883, em 131 folhas de conferência (64, 30, 24 e 13 por
  tomo). As folhas ficam fora do repositório. Nos casos duvidosos, a imagem foi ampliada no próprio sinal.
  - A concordância entre os dois OCR **não** foi tomada como prova da leitura de 1883.
  - O sinal do OCR 2 serviu só como informação.
- **Registro.** As decisões estão em `pontuacao-decisoes-tomoN.tsv`, com uma linha por exceção e uma linha `folha NNN`
  por folha vista. O registro completo de cada item fica em `pontuacao-tomoN.json`
  (`ferramentas/homilias/vianney/pontuacao_1883.py decidir`).
- **Decisões possíveis:**
  - **1883:** a imagem mostra o sinal lido pelo OCR 1, e a pontuação de 1883 difere da do texto.
  - **outra:** a imagem mostra uma terceira leitura.
  - **texto:** a imagem mostra o sinal do texto, ou seja, não há diferença (erro de leitura do OCR).
  - **erro1883:** erro evidente da edição de 1883, registrado à parte e não corrigido em silêncio.
  - **ilegível:** a imagem não permite confirmar. Fica como pendência e nada muda.
  - **fora:** não é pontuação (hífen, numeração, estrutura).
- **Limites respeitados.** Nenhuma palavra, chamada de nota, numeração ou estrutura entrou na contagem. Hífens de
  composição e de quebra de linha ficaram fora da V13 (decisão «fora»). A camada de 1893 continua guardada como
  variante.

## 2. Resultado

| Tomo | Sermões | Itens | 1883 | outra | texto | erro1883 | ilegível | fora |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 2434 | 2315 | 7 | 69 | 38 | 0 | 5 |
| 2 | 22 | 1137 | 954 | 9 | 107 | 61 | 2 | 4 |
| 3 | 19 | 912 | 746 | 9 | 122 | 33 | 1 | 1 |
| 4 | 16 | 480 | 393 | 2 | 66 | 11 | 5 | 3 |
| **Total** | **77** | **4963** | **4408** | **27** | **364** | **143** | **8** | **13** |

Todos os 4963 itens foram vistos na imagem, e nenhum ficou sem decisão.

- **4435 itens (1883 + outra) são diferenças reais em que 1883 diverge do texto.** São as mudanças que a aplicação
  faria, se autorizada. A distribuição por tomo é 2322, 963, 755 e 395.
- **364 itens (texto)** eram erros de leitura do OCR. Em 72 deles a diferença está só na forma das reticências
  (1883 imprime de 2 a 7 pontos, o texto usa três). Pelo critério já seguido nos tomos, isso conta como a mesma
  pontuação.
- **Travessões.** Em 282 dos 4435 itens a mudança põe ou tira um travessão: 131, 52, 72 e 27 por tomo. Na maioria
  dos casos sai o travessão de diálogo que o texto tem e 1883 não tem.

## 3. Questões para decidir antes da aplicação

### 3.1 Caixa da palavra seguinte: 229 itens (`pontuacao-caixa.json`)

Nesses lugares, a camada de 1893 mudou ao mesmo tempo o sinal e a caixa da palavra seguinte. Exemplos:

| Item | Texto de trabalho | 1883 |
|---|---|---|
| v01-s005 | «firmament ; à» | «firmament. A» |
| v02-s021 | «ici-bas. Mais» | «ici-bas; mais» |

Se só o sinal de 1883 for aplicado, a frase fica incoerente («firmament. à», «ici-bas ; Mais»). A V11 diz que não se
restaura maiúscula *automaticamente*.

| | Itens |
|---|---:|
| Minúscula no texto, maiúscula em 1883 | 112 |
| Maiúscula no texto, minúscula em 1883 | 117 |
| Por tomo (1, 2, 3, 4) | 177, 36, 10, 6 |

A caixa de 1883 foi lida no OCR 1. Ela precisa ser conferida na imagem antes de qualquer mudança.

**Opções:**

- **(a) Recomendada.** Aplicar o sinal de 1883 junto com a caixa de 1883 da palavra seguinte, só nesses 229
  lugares. A caixa de cada um é conferida antes na imagem. Não há restauração automática: cada caso é visto, e a
  caixa ali faz parte do mesmo limite de frase que o sinal.
- **(b)** Aplicar só o sinal e manter a caixa do texto. Segue a letra da V11, mas deixa as frases incoerentes acima.
- **(c)** Deixar os 229 lugares como estão no texto e registrá-los como divergência.

### 3.2 Erros evidentes de 1883: 143 itens (V5)

| Tipo | T1 | T2 | T3 | T4 |
|---|---:|---:|---:|---:|
| Marca solta da composição, sem função na frase (inclui sinal duplo com uma marca solta) | 34 | 57 | 31 | 11 |
| Falta de sinal (ponto final, ponto de abreviatura) | 0 | 2 | 2 | 0 |
| Ponto no meio da frase, talvez vírgula de cauda apagada | 2 | 2 | 0 | 0 |
| Vírgula no lugar de ponto (v05-s088 «M, F.», v16-s023 «mônes,» no fim do parágrafo) | 2 | 0 | 0 | 0 |

**Recomendação:** manter, nos 143, o sinal do texto de trabalho. Pela V5, isso corrige o erro evidente. A leitura de
1883 fica registrada no item (`leitura_1883` e `nota`). Em todos os 143 o sinal do texto é a correção natural: sem
sinal onde 1883 tem uma marca solta, e o sinal que falta onde 1883 o omite.

### 3.3 Forma das reticências

1883 imprime reticências de 2 a 7 pontos, e o texto usa três. **Recomendação:** quando o sinal de 1883 aplicado tiver
reticências (por exemplo, v42-s023 «.....» onde o texto tem «.»), aplicá-las na forma do texto, com três pontos. Isso
segue o mesmo critério das 72 decisões «texto» de reticências e o critério do espaçamento tipográfico do projeto (V11).

Sobre o espaçamento: o projeto mantém o seu próprio (por exemplo «enfant ; mais»). Isso já é critério aprovado, não
questão nova.

## 4. Demais registros

### 4.1 Ilegíveis: 8 itens

Nada muda nesses itens; ficam como pendência.

- v30-s030
- v44-s019 (margem cortada na digitalização)
- v47-s019
- v64-s024
- v64-s036
- v66-s018
- v69-s010
- v72-s013

### 4.2 Fora da V13: 13 itens

**Numeração de seção (4):** v01-s016, v05-s017, v66-s002, v68-s028.

**Hífen de palavra composta (9):**

- v04-s013 «c’est-à-dire»
- v08-s060 e v35-s006 «Jésus - Christ»
- v24-s034 «s’écrie-t-il»
- v37-s034 «tarderas-tu»
- v38-s052 «coupez -le»
- v48-s020 e v79-s005 «l’Extrême - Onction»
- v13-s078: o texto tem «lui : même», 1883 tem «lui-même». É erro de transcrição de palavra composta e fica
  indicado para a 1C3.

### 4.3 Parênteses e aspas

- **Parênteses:** 57 itens têm sinal junto de parênteses (8, 25, 17 e 7 por tomo). Foram decididos pelo mesmo
  critério da V11, que segue 1883 dentro dos parênteses.
- **Aspas:** não foram comparadas. A forma « » / “ ” é tipográfica e fica fora da V13.

### 4.4 Triagem do OCR contra a imagem

A triagem do OCR não substitui a imagem:

- **16 itens** que a triagem marcava como ruído (o OCR 2 concordava com o texto) eram diferenças reais na imagem:
  6, 1, 7 e 2 por tomo.
- **17 itens** que a triagem dava como confirmados eram, na imagem, o sinal do texto: 4, 5, 6 e 2 por tomo.

Isso confirma a V18 e o limite «não considerar a concordância entre OCRs como prova».

### 4.5 Harmonização feita na revisão final

- **v28-s040** passou de «outra» para «texto». Em 1883 está «!..», no texto «!...»: só muda o número de pontos, e o
  critério das reticências manda tratar isso como a mesma pontuação.
- **v19-s024** ficou em «outra» com a leitura «!…». 1883 tem exclamação em vez de interrogação, e as reticências
  ficam na forma do texto.

### 4.6 Item reservado v77-s018 da 1C2

O id «v77-s018» do registro da V13 é numeração própria da V13 («chrétien, (je»). O item reservado da 1C2 com o mesmo
id («d’un voisin, se prêtera»), aplicado na 1C2-07, **não** está entre os itens da V13 e não é contado de novo
(`passada_de_pontuacao.nao_inclui`).

## 5. Integridade

- `pontuacao_1883.py conferir`: 0 erros. Os 77 arquivos de sermão têm o mesmo sha256 do levantamento (nada
  aplicado), cada decisão é válida e as contagens batem.
- Testes do repositório: 546 de 546 passam. Um deles é novo e confere os registros da V13: as decisões são
  válidas, as contagens batem com o registro editorial, os sermões continuam iguais aos do levantamento e a lista de
  caixa está consistente.
- Arquivos da V13 em `revisao-1883/`:
  - `pontuacao-tomo1.json` a `pontuacao-tomo4.json`
  - `pontuacao-decisoes-tomo1.tsv` a `pontuacao-decisoes-tomo4.tsv`
  - `pontuacao-caixa.json`
  - este relatório
- Ferramenta: `ferramentas/homilias/vianney/pontuacao_1883.py`.

## 6. Próximo passo

Aguardar a avaliação do responsável e a autorização específica para a aplicação, com as decisões 3.1 (caixa),
3.2 (erros de 1883) e 3.3 (forma das reticências).

## 7. Aplicação (16/12/2026)

Autorização do responsável: «V13 — Aplicação das decisões de pontuação nos quatro tomos». Comando:
`pontuacao_1883.py aplicar TOMO`, na ordem 1, 2, 3 e 4. Depois de cada tomo, rodaram `pontuacao_1883.py conferir` e
os testes. Ponto de partida: `ba887e9`, descendente de `e1355bc` só com a preparação (registros e ferramenta, sem
mudança nos sermões).

### 7.1 Como cada troca foi feita

- O trecho de cada item é procurado no texto pelo contexto do levantamento. Ele precisa aparecer uma vez só e ser
  igual ao registrado; se não for, o item não é aplicado, sem substituição aproximada. Nenhum item falhou nessa
  verificação.
- Cada troca muda só sinais, travessões e espaços. Nos itens de caixa muda também a primeira letra da palavra
  seguinte, conferida na imagem. A ferramenta recusa qualquer troca que mude outra coisa.
- O espaçamento do projeto foi mantido: espaço antes de `; : ! ?`, «°» colado ao número («4°, Nous»).
- Cada troca está registrada em `pontuacao-aplicacao-tomoN.json` com:
  - «antes»: a forma da camada de 1893 recebida, guardada como variante;
  - «depois»;
  - as posições antes e depois;
  - a leitura de 1883;
  - a página, a folha de conferência, a decisão e o motivo.
- Quando dois itens dividem uma palavra e o primeiro muda a caixa dela, o segundo registra a letra nova em
  «primeira_letra» (7 casos, todos no tomo 1).
- Desfazendo as trocas da última para a primeira, cada arquivo volta ao sha256 do levantamento. O `conferir` exige
  isso.

### 7.2 Resultado por tomo

| Tomo | Aplicados | 1883 | outra | Com caixa (letra mudada) | Reticências | V5 mantidos | Não aplicados | Sermões |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2315 | 2308 | 7 | 174 (172) | 9 | 38 | 7 | 20 |
| 2 | 960 | 951 | 9 | 34 (34) | 13 | 61 | 3 | 22 |
| 3 | 748 | 739 | 9 | 10 (9) | 22 | 33 | 7 | 19 |
| 4 | 395 | 393 | 2 | 6 (6) | 12 | 11 | 0 | 16 |
| **Total** | **4418** | **4391** | **27** | **224 (221)** | **56** | **143** | **17** | **77** |

4418 aplicados + 17 não aplicados = 4435, as diferenças reais da conferência.

### 7.3 Caixa da palavra seguinte: os 229 lugares

Cada lugar foi visto na imagem de 1883: primeiro o sinal, depois a primeira letra da palavra seguinte. A leitura
vista está em `pontuacao-caixa-conferencia.tsv`. O OCR 1 serviu só para localizar o lugar.

- **224 confirmados e aplicados**, com o sinal e a letra de 1883 juntos, sem formas híbridas (exemplo: «firmament.
  A»).
  - Em 3 deles (v03-s079 «M», v09-s031 «V» e v52-s042 «q»), a imagem mostra a mesma caixa do texto: o OCR 1 tinha
    lido errado, e só o sinal mudou.
  - 1883 imprime a maiúscula sem acento em v01-s005 e v06-s062 («A»), e é o que fica.
  - Em v12-s037/38/39 fica a minúscula com acento «à», e em v13-s060/61 «ô», como a imagem mostra.
- **5 não aplicados** (texto inalterado):
  - **v01-s084**: em 1883, «donnés ou les», sem sinal e com «ou» sem acento. Aplicar o sinal e a caixa daria
    «donnés où les», uma forma híbrida, e a diferença «ou»/«où» é de palavra, fora da V13.
  - **v02-s020** e **v10-s085**: em 1883 a frase continua na mesma linha («de même; la», «menteur; voyons»). No texto,
    a palavra abre um parágrafo novo (11 e 15). A caixa só mudaria junto com a estrutura de parágrafos, que não pode
    mudar.
  - **v31-s001** e **v32-s004**: na epígrafe, 1883 tem «(S. Luc, xv, 1.)». A diferença de caixa é o algarismo romano
    inteiro e não depende do sinal; as epígrafes dos tomos 1 a 3 usam algarismos maiúsculos.

### 7.4 Reconferência antes de aplicar (12 não aplicados)

Uma busca por formas híbridas no texto simulado achou duas decisões que a imagem não confirma: v59-s048 «où. vos» e
v60-s005 «laissent. pour». Por isso, antes de aplicar, revi na imagem as **206** decisões «1883» que vieram do padrão
da folha e em que os dois OCR leem sinais diferentes. O resultado está em `pontuacao-reconferencia.tsv`.

- **194** confirmadas.
- **10** erradas. A imagem não mostra o sinal decidido, e nada foi aplicado:
  - Em 8, 1883 tem o mesmo sinal do texto: v06-s036, v11-s050, v15-s093, v21-s108, v51-s019, v54-s048, v57-s035 e
    v59-s048. A vírgula no fim da linha, afastada da palavra, é a causa mais comum da leitura errada.
  - Em 2, 1883 tem um terceiro sinal:
    - v27-s026: 1883 «;», o texto «:», a decisão era «,»;
    - v60-s005: 1883 «...,», a decisão era «.».
- **2** inconclusivas, não aplicadas: v46-s029 («nous. le») e v58-s016 («que. de»). Há uma marca baixa sem cauda
  visível, que pode ser vírgula ou ponto solto da composição.

Os arquivos de decisão aprovados (`pontuacao-decisoes-tomoN.tsv`) não foram alterados. A nova classificação
proposta para esses 12 (8 para «texto», v27-s026 e v60-s005 para «outra», os 2 inconclusivos para «ilegivel») é
decisão do responsável.

**Limite:** as decisões «1883» do padrão em que os dois OCR leem o mesmo sinal não foram revistas uma segunda vez
nesta fase. Foram vistas na conferência, na folha de cada página. A concordância dos OCR não prova a leitura de 1883
(V18).

### 7.5 Erros evidentes de 1883 (V5), reticências e itens intactos

- **V5:** os 143 erros evidentes de 1883 ficaram com a pontuação do texto. Cada um está em «mantidos_v5», com o que
  1883 imprime, o trecho mantido, a página, a folha e o motivo. Nenhum outro item foi tratado como erro de 1883 na
  aplicação.
- **Reticências:** ficou a forma do texto de trabalho, três pontos (ou o «…» que o texto já tinha no lugar), em 56
  trocas. A contagem de pontos de 1883 (de dois a sete) não foi reproduzida. É o critério editorial adotado, não uma
  afirmação de que 1883 imprime três pontos. v28-s040 continua «texto».
- **Intactos** (listados em «intactos» de cada registro e conferidos no lugar pelos testes):
  - os 364 «texto»;
  - os 8 ilegíveis;
  - os 13 «fora» (4 números de seção e 9 hífens de palavra composta). v13-s078, «lui : même», fica para a 1C3.
- O v77-s018 reservado da 1C2 («d’un voisin, se prêtera») não foi tocado. O v77-s018 da V13 é outro lugar: a vírgula
  antes de «(je», que 1883 não tem.

### 7.6 Diferenças entre antes e depois

- 77 arquivos de sermão mudaram, em 4418 lugares.
- Tamanho dos arquivos dos sermões mudados, em caracteres:

  | Tomo | Antes | Depois |
  |---|---:|---:|
  | 1 | 729 771 | 728 393 |
  | 2 | 829 815 | 829 800 |
  | 3 | 736 186 | 736 040 |
  | 4 | 514 864 | 514 949 |

- Trocas mais frequentes (sinal do texto → sinal de 1883; ∅ = sem sinal):

  | Troca | Quantidade |
  |---|---:|
  | «,» → ∅ | 1454 |
  | ∅ → «,» | 831 |
  | «;» → «,» | 325 |
  | «,» → «;» | 199 |
  | «.–» → «.» | 144 |
  | «!» → «.» | 134 |
  | «?» → «.» | 103 |
  | «:» → «.» | 100 |
  | «?–» → «?» | 69 |
  | «;» → «:» | 66 |
  | «;» → «.» | 62 |
  | «:» → «;» | 62 |
  | ∅ → «:» | 60 |

- O travessão de diálogo saiu em 261 lugares e entrou em 21, sempre conforme a imagem. Na conferência, o travessão
  entre duas palavras fazia parte da pontuação da V13.
- Iguais antes e depois, em cada sermão:
  - as chamadas de nota;
  - as linhas de estrutura (`@cabecalho`, `@epigrafe`, `@paragrafo`, `@nota` etc.);
  - o número de blocos;
  - a sequência de palavras, comparada sem caixa e sem acento. Só mudam as 221 letras de caixa conferidas.

### 7.7 Observações para a 1C3 (fora da V13, nada alterado)

- **v78-s001**, «Dieu’ ! comment»: o apóstrofo solto vem da digitação de 1893 e ficou.
- **v19-s037**, «nuit. ” ” Allez»: retirado o travessão conforme a decisão, ficam as aspas com a direção trocada.

### 7.8 Ferramentas e testes

- `pontuacao_1883.py`:
  - comando `aplicar` (recusa aplicar duas vezes, fora de ordem ou sobre texto diferente do levantamento);
  - `conferir` estendido. Ele confere os sha256 antes e depois e se desfazer as trocas devolve o levantamento. Refaz
    o cálculo e compara com o registro e os arquivos. Confere também que cada troca é só pontuação e a cobertura da
    conferência de caixa e da reconferência.
- `auditoria_tomo4.py`: a V13 do tomo 4 entrou nas correções posteriores, com 395 trocas aplicadas pela posição
  registrada. A auditoria foi refeita: 0 erros.
- `medida_1883.py` e `chamadas_1883.py`: a conferência da 1C2-13 e da 1C2-11 lê o texto revisto pela 1C2, isto é,
  sem as trocas da V13, desfeitas pela posição. O registro da medida não muda.
  - 5 trechos de parênteses da V11 no tomo 4 receberam pontuação de 1883 do lado de fora: v68-p003, v72-p003,
    v77-p001, v77-p007 e v78-p012. A V11 tinha deixado essa pontuação para a V13.
  - A chamada c10 de v70 ficou com «poisson creva[^10]» (v70-s007).
- Testes:
  - O teste da V13 foi separado em dois. O de levantamento e conferência continua como era. O de aplicação confere
    os limites positivos e negativos.
  - Os testes da V11, 1C2-05 e 1C2-13 conferem os seus trechos no texto de antes da V13, ou aceitam a pontuação de
    1883 aplicada: v23 «suivre, le» (v23-s020, p. 12) e v51 «Charles-Quint (mourut)» (v51-s018, p. 161). Isso é
    pontuação de fora dos parênteses, que a V11 não decidiu.
  - A lista de correções da auditoria do tomo 4 passou a incluir a V13.
- Uma prova negativa (um sinal mudado num item «texto» de v70) faz os testes falharem. O arquivo foi restaurado.
- `epigrafes_1883.py conferir` dá a mesma saída antes e depois da V13, com avisos de forma recebida que são
  anteriores a ela.

### 7.9 Integridade

- `pontuacao_1883.py conferir`: 0 erros.
- `auditoria_tomo4.py conferir`, `medida_1883.py conferir`, `chamadas_1883.py conferir`, `cabecalhos_1883.py conferir`,
  `notas_1883.py conferir` e `origem_notas.py conferir`: 0 erros em todos.
- Testes do repositório: 547 de 547.

### 7.10 Para decisão do responsável (decidido: seção 7.11)

Os 17 itens não aplicados:

| Grupo | Quantidade | Itens |
|---|---:|---|
| Caixa | 5 | v01-s084, v02-s020, v10-s085, v31-s001, v32-s004 |
| Reconferência, decisão errada | 10 | v06-s036, v11-s050, v15-s093, v21-s108, v51-s019, v54-s048, v57-s035, v59-s048, v27-s026, v60-s005 |
| Reconferência, inconclusiva | 2 | v46-s029, v58-s016 |

O texto deles ficou como estava. A conclusão da aplicação não equivale à aprovação final da V13 nem ao encerramento
consolidado da Etapa 1. A 1C3 não foi iniciada.

### 7.11 Decisão do responsável sobre os 17 e estado final (16/12/2026)

Resposta do responsável à proposta da seção 7.10: «Aceitar as propostas». As decisões estão em
`pontuacao-decisoes-responsavel.tsv`. Os arquivos da conferência (`pontuacao-tomoN.json`, `pontuacao-decisoes-tomoN.tsv`
e `pontuacao-reconferencia.tsv`) não mudaram. A aplicação usa a decisão do responsável no lugar da decisão da folha, e
cada registro de aplicação a guarda em «decisoes_do_responsavel», com:
- a decisão da conferência;
- o resultado da reconferência;
- a decisão final;
- o efeito.

| Decisão | Itens | Efeito |
|---|---|---|
| «texto» (1883 tem o sinal do texto) | v06-s036, v11-s050, v15-s093, v21-s108, v51-s019, v54-s048, v57-s035, v59-s048 | intactos |
| «outra» | v27-s026: «miséricorde : c’est» → «miséricorde ; c’est» (p. 95 do PDF do tomo 2) | aplicado |
| «outra» | v60-s005: «laissent... pour» → «laissent..., pour» (p. 340 do PDF do tomo 3; reticências na forma do texto, com a vírgula de 1883) | aplicado |
| «ilegivel» | v46-s029, v58-s016 | intactos |
| caixa, ficam como estão | v01-s084, v02-s020, v10-s085, v31-s001, v32-s004 | não aplicados, registrados |

Como foi aplicado: `pontuacao_1883.py aplicar N --refazer`, na ordem 1 a 4. O comando:
- confere que o arquivo é o da aplicação;
- desfaz as trocas registradas;
- confere que o texto voltou exatamente ao do levantamento;
- aplica de novo com as decisões finais.

Dos sermões, só v27 e v60 mudaram, e só nos dois sinais. Os registros dos quatro tomos foram regravados. As trocas
anteriores ficaram iguais; mudaram as posições em v27 e v60 depois das trocas novas, as listas de intactos e de não
aplicados, e o resumo.

**Estado final**

| Tomo | Aplicados | 1883 | outra | Não aplicados | Decisões do responsável | «texto» intactos | Ilegíveis | «fora» | V5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2315 | 2308 | 7 | 3 | 4 | 73 | 0 | 5 | 38 |
| 2 | 961 | 951 | 10 | 2 | 1 | 107 | 2 | 4 | 61 |
| 3 | 749 | 739 | 10 | 0 | 7 | 126 | 3 | 1 | 33 |
| 4 | 395 | 393 | 2 | 0 | 0 | 66 | 5 | 3 | 11 |
| **Total** | **4420** | **4391** | **29** | **5** | **12** | **372** | **10** | **13** | **143** |

- As 4435 diferenças da conferência ficam assim: 4420 aplicadas, 5 não aplicadas e registradas (caixa), e 10
  intactas por decisão do responsável.
- Reticências na forma do texto: 57 trocas.
- Caixa: sem mudança em relação à seção 7.3 (224 aplicados; 221 com a letra mudada).

**Verificações:**
- `pontuacao_1883.py conferir`: 0 erros. Confere também as decisões do responsável:
  - cada uma é sobre um item que a reconferência não confirmou;
  - «errado» leva a «texto» ou «outra», com a leitura vista; «duvida» leva a «ilegivel»;
  - não resta item não confirmado sem decisão.
- `auditoria_tomo4.py`, `medida_1883.py` e `chamadas_1883.py conferir`: 0 erros. O tomo 4 não teve mudança de texto.
- Testes do repositório: 547 de 547. O teste da aplicação confere as decisões do responsável e o efeito de cada uma.
  Confere também que aplicados + não aplicados + intactos por decisão somam 4435.

### 7.12 Aprovação e documentação (16/12/2026)

O responsável aprovou a V13 («Vianney — Aprovação da V13, atualização documental e execução da 1C3»). Antes de
registrar a aprovação, conferi:
- os commits `ce9dba2` e `f5d3475`;
- este relatório;
- os registros individuais: 4963 itens, que dão 4435 diferenças reais;
- `pontuacao_1883.py conferir`: 0 erros;
- os testes;
- o ramo.

Não houve divergência entre o relatório e o repositório. A V13 está registrada como aprovada e encerrada.

Documentação (`pontuacao_1883.py documentar`, registro `linha-conferencia-v13.json`):
- A linha `@conferencia` dos 77 sermões de 1883 passou a dizer «pontuação de 1883 conferida na imagem e aplicada
  (V13, aprovada; revisao-1883/pontuacao-aplicacao-tomoN.json)».
  - No tomo 4, a frase entrou no lugar de «pontuação pendente (V13)».
  - Nos tomos 1 a 3, foi acrescentada no fim da linha.
- O catálogo ganhou o registro da V13 em `revisao_1883.registros`.
- O texto dos sermões e os inéditos não mudaram.

Esta é a primeira camada posterior à V13 (`camadas-posteriores.json`). As conferências desfazem as camadas
posteriores antes de comparar o texto com os registros da V13.
