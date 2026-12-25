# Catena Aurea, Marcos — Relatório da Etapa 2 (tradução portuguesa)

Etapa autorizada pelo responsável em 24/12/2026 («Autorizar Etapa 2») e fechada
em 25/12/2026 (tarefa 2-04, «Autorizar fecho Etapa 2»). Este relatório resume o
que foi feito, o que garante o texto e o que fica para a Etapa 3. Os detalhes
estão nos registros citados em cada seção.

## 1. Resultado

Os 17 textos de Marcos estão traduzidos do latim de trabalho (Etapa 1) para o
português, em `portugues/`: o prólogo (`mc00`, carta dedicatória e prefácio) e
os 16 capítulos (`mc01` a `mc16`).

| | |
|---|---|
| Blocos traduzidos e conferidos | 1756 |
| Palavras do latim de trabalho | 99.002 |
| Palavras da tradução | 127.770 |
| Dúvidas de tradução registradas | 838 |
| Correções do revisor nos ciclos | 399 |
| Mudanças do fecho (uniformização) | 141 |
| Erros de impressão de Parma (tabela D5) | 162 (137 certos, 25 prováveis) |

Cada texto tem a conferência gravada em `revisao-traducao/mcNN.json`, presa ao
latim e à tradução pelo sha256 dos dois arquivos, e uma entrada no diário
oficial (`DIARIO-DA-TRADUCAO.md`) com as escolhas e o porquê de cada uma. A
verificação final (`traducao.py conferir`) dá 17 capítulos conferidos, 0 erros.

## 2. Como a tradução foi feita

1. **Critérios e piloto (2-01).** `TRADUCAO.md` fixou a base, a pontuação, as
   referências, os autores (D3), as indicações das fontes, o glossário e as
   fórmulas. O piloto (mc00 inteiro e mc01, seções 1 a 4) foi aprovado em
   24/12/2026 («Aprovar piloto Catena»).
2. **Oficina (2-02).** O tradutor trabalha em `oficina/` (rascunho,
   especificação e diário de trabalho), segundo `oficina/INSTRUCOES-TRADUTOR.md`;
   o revisor lê ao lado do latim, aplica as correções, fecha os capítulos e
   escreve as lições de cada ciclo em `oficina/revisao.md`.
3. **Cinco ciclos (2-03).** Cada um autorizado e aprovado pelo responsável:

| Ciclo | Capítulos | Correções do revisor | Aprovação |
|---|---|---|---|
| 1 | mc01 (seções 5 a 13) e mc02 | 95 | 24/12/2026 |
| 2 | mc03 a mc06 | 84 | 24/12/2026 |
| 3 | mc07 a mc10 | 56 | 24/12/2026 |
| 4 | mc11 a mc14 | 100 | 25/12/2026 |
| 5 | mc15 e mc16 | 64 | 25/12/2026 |

   Cada correção (`R-mcNN-NN`) tem o antes, o depois e o motivo, na revisão do
   ciclo e na conferência do capítulo. As perguntas do tradutor (parte G do seu
   diário) foram todas respondidas na revisão.
4. **Fecho (2-04).** Uniformização dos 17 textos, seção 5.

## 3. O que garante a tradução

- **Estrutura igual à do latim.** A ferramenta (`ferramentas/homilias/catena/traducao.py`)
  confere bloco a bloco: as mesmas seções, Evangelhos, trechos e ligações, o
  autor de cada trecho na forma portuguesa (D3) e a indicação da fonte na forma
  da tabela de `TRADUCAO.md`. Avisa das fórmulas fixas e das medidas fora do
  comum, e cada aviso tem exame registrado.
- **Erros de Parma pela tabela.** Cada erro de impressão do capítulo (D5) está
  registrado na conferência com a leitura que a tradução segue.
- **Segunda leitura com o latim.** Feita pelo revisor em todos os capítulos,
  com as leituras duvidosas conferidas na imagem de Parma (archive.org).
- **Conferência presa ao texto.** Se o latim ou a tradução mudarem, o sha256
  deixa de bater e a conferência tem de ser refeita; os testes do site
  (`ferramentas/testes/catena.test.mjs`) cobram isso.

## 4. O latim corrigido durante a Etapa 2

Ler o latim frase a frase achou falhas que a Etapa 1 não tinha visto. Pela regra
D6 (aprovada com o ciclo 2), o revisor as corrigiu, cada uma vista na imagem de
Parma, e as relatou na revisão do ciclo:

- **Tarefa 1-07 (ciclo 2):** dezesseis falhas de mc03 a mc06 (leituras dos OCRs,
  dois erros de impressão que a votação tinha perdido, a divisão no fim das
  seções, S16 a S22).
- **Ciclo 3:** 39 leituras do OCR, 47 erros de impressão na tabela D5 e as
  correções S23 a S25 da divisão.
- **Ciclo 4:** 46 leituras do OCR, 13 erros de impressão, a correção S26 e as
  palavras repostas P24 e P25.
- **Ciclo 5:** 9 leituras do OCR, 7 erros de impressão (um deles, a falta de
  «non» em Mc 16,16, comum às três edições) e as palavras repostas P26 e P27.

O registro editorial (`../registro-editorial.json`, etapa 2, tarefa 2-03) tem a
descrição de cada ciclo, e o relatório da Etapa 1 (seção 11) a da tarefa 1-07.

## 5. O fecho: uniformização dos 17 textos (2-04)

Os 17 textos foram varridos bloco a bloco ao lado do latim: fórmulas fixas,
glossário (palavra latina por palavra latina), autores, indicações e os
precedentes das lições. Autores e indicações já estavam uniformes. Entraram só
formas com regra já decidida que se afastavam dela sem motivo registrado no
diário: 141 mudanças em 15 capítulos.

| Regra | Mudanças |
|---|---|
| «por isso se segue» (as seis do piloto, mc01) | 6 |
| «Ou então,» para «Vel» no começo do trecho | 71 |
| A Lei de Moisés com maiúscula (26 ocorrências) | 23 |
| «commemorare» → «mencionar» | 26 |
| «dilectio» → «dileção» | 7 |
| Advérbios do Evangelho («protinus», «continuo») | 7 |
| «denuntiare» → «declarar» | 1 |

O que tinha motivo registrado ficou como estava, e o diário diz por quê: a lei
natural e a lei de Cristo com minúscula, «logo» por «continuo» no comentário, o
«castelo» de Maqueronte (a fortaleza de Josefo, e não o povoado do Evangelho),
entre outros. A lista completa, com o antes e o depois de cada mudança, está no
diário oficial, «Fecho da Etapa 2»; cada mudança está também na conferência do
capítulo, com o motivo. Nenhum caso sem regra decidida pediu decisão do
responsável.

## 6. Limites

- A tradução é do projeto, feita do latim de trabalho, revista pelo revisor do
  projeto. Não passou por revisão humana especializada; o site precisa dela.
- Onde o latim de Parma tem um erro de impressão, a tradução segue a leitura da
  tabela D5, e o latim fica como Parma o imprime. Onde uma leitura ficou com
  limitação (por exemplo, «nunc ipse Marcus commemoravit», mc16, em que o
  argumento parece pedir uma negação que nenhuma das três edições traz), a
  limitação está no diário.
- As referências da Escritura e das obras citadas ficam como a edição as dá; o
  que não foi conferido diz «não conferido». A tradução inglesa de Oxford foi
  só consulta (D4); nada dela foi copiado.

## 7. Próximo passo

A Etapa 3 põe Marcos no site, num cartão da Catena separado das homilias, nos
dias cujo Evangelho é de Marcos (D2). Pede a autorização do responsável, e a
publicação pede autorização própria. Depois de Marcos, João, pelo mesmo
processo (D7).
