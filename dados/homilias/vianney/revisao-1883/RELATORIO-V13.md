# V13 — Pontuação dos quatro tomos: levantamento e conferência na imagem de 1883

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
