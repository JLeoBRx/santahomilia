# Catena Aurea de Santo Tomás de Aquino

Comentário contínuo aos quatro Evangelhos, feito de trechos dos Padres,
compilado por Santo Tomás de Aquino. **Marcos está publicado no site** desde
25/12/2026, com autorização expressa do responsável. O trabalho começou por
Marcos, como piloto, com aprovação do responsável em 23/12/2026.
O segundo livro é João (decisão D7): a Etapa 0 (levantamento) foi autorizada
pelo responsável em 25/12/2026 e está feita. Ele a avaliou e autorizou, no
mesmo dia, a Etapa 1 (o texto latino), com o OCR novo de Parma no lugar de
Turim, que não tem o volume de João. A Etapa 1 está feita e foi avaliada
pelo responsável, que autorizou a Etapa 2 (tradução) em 27/12/2026. O piloto
da tradução (o prefácio e Jo 1,1-2) foi aprovado no mesmo dia, com os
critérios de João e a nota de tradução sobre «era junto de Deus»; a oficina do
tradutor (tarefa 2-02) está pronta, com os capítulos na ordem do calendário, e
o ciclo 1 (o resto de Jo 1) depende de autorização. Os arquivos ficam em
`joao/`.

| Arquivo | O que é |
|---|---|
| [`ESTUDO-PRELIMINAR.md`](ESTUDO-PRELIMINAR.md) | o levantamento inicial: a obra, as fontes de domínio público, o tamanho, como entraria no site e as decisões propostas |
| [`registro-editorial.json`](registro-editorial.json) | as decisões do responsável (D1 a D8), as etapas, as tarefas e as observações fora do escopo |
| [`marcos/INVENTARIO-ETAPA0.md`](marcos/INVENTARIO-ETAPA0.md) | o inventário de Marcos (Etapa 0) e o plano proposto para a Etapa 1 |
| [`marcos/secoes.json`](marcos/secoes.json) | a tabela das 105 seções de Marcos, com os versículos na Vulgata e na numeração atual; feita na Etapa 0 e confirmada pelo texto na Etapa 1 |
| [`marcos/fontes/`](marcos/fontes/) | as fontes do texto latino (Etapa 1): a parte de Marcos dos OCRs do archive.org de Parma, Vivès e Turim, sem mudança, e o OCR novo das imagens de Parma, página por página; procedência e sha256 em `fontes.json` |
| [`marcos/latim/`](marcos/latim/) | o texto latino de trabalho (Etapa 1): `mc00.txt` (epístola dedicatória e prefácio) e `mc01.txt` a `mc16.txt`, com as seções, o Evangelho e os trechos com autor e indicação |
| [`marcos/revisao/`](marcos/revisao/) | a revisão do texto latino: as decisões tomadas na imagem de Parma (`decisoes.tsv`), os 162 erros de impressão de Parma mantidos no texto, com a leitura que a tradução segue (`erros-de-parma.tsv`, decisão D5), as notas dos editores tiradas (`notas-tiradas.tsv`), as dúvidas (`duvidas.json`), o relatório da colação (`colacao.json`), as correções da divisão em trechos feitas depois do encerramento (`segmentacao.json`, tarefa 1-05 e revisões da tradução) e as palavras perdidas na votação, repostas depois dele (`palavras-repostas.json`, tarefas 1-06 e 1-07 e revisões da tradução) |
| [`marcos/TRADUCAO.md`](marcos/TRADUCAO.md) | os critérios da tradução portuguesa (Etapa 2): base, pontuação, referências, autores, indicações, glossário e verificação |
| [`marcos/DIARIO-DA-TRADUCAO.md`](marcos/DIARIO-DA-TRADUCAO.md) | as escolhas de tradução de cada capítulo, com o porquê, e as formas do latim lidas pelo sentido |
| [`marcos/portugues/`](marcos/portugues/) | a tradução conferida, capítulo por capítulo; a conferência de cada um em [`marcos/revisao-traducao/`](marcos/revisao-traducao/) |
| [`marcos/oficina/`](marcos/oficina/) | os rascunhos e as especificações da conferência, antes de o capítulo ficar completo |
| [`marcos/RELATORIO-ETAPA1.md`](marcos/RELATORIO-ETAPA1.md) | o relatório da Etapa 1: como o texto foi feito, o que o garante, os limites e a lista dos erros de impressão de Parma para a decisão do responsável |
| [`marcos/RELATORIO-ETAPA2.md`](marcos/RELATORIO-ETAPA2.md) | o relatório da Etapa 2: como a tradução foi feita, o que a garante, o latim corrigido durante a tradução, a uniformização do fecho e os limites |
| [`joao/INVENTARIO-ETAPA0.md`](joao/INVENTARIO-ETAPA0.md) | o inventário de João (Etapa 0) e o plano proposto para a Etapa 1 |
| [`joao/secoes.json`](joao/secoes.json) | a tabela das 192 seções de João, com os versículos na Vulgata e na numeração atual; feita na Etapa 0, revista e conferida na imagem na Etapa 1 (a provisória fica em `joao/revisao/secoes-provisorias-etapa0.json`) |
| [`joao/fontes/`](joao/fontes/) | as fontes do texto latino (Etapa 1): a parte de João dos OCRs do archive.org de Parma e Vivès, sem mudança, e o OCR novo das imagens de Parma, página por página; procedência e sha256 em `fontes.json` |
| [`joao/latim/`](joao/latim/) | o texto latino de trabalho (Etapa 1): `jo00.txt` (prefácio) e `jo01.txt` a `jo21.txt`, com as seções, o Evangelho e os trechos com autor e indicação |
| [`joao/revisao/`](joao/revisao/) | a revisão do texto latino: as decisões tomadas na imagem de Parma (`decisoes.tsv`), os 211 erros de impressão de Parma mantidos no texto (um deles, «similitudinem», achado na tradução, tarefa 2-01), com a leitura que a tradução segue (`erros-de-parma.tsv`, decisão D5), as notas dos editores tiradas (`notas-tiradas.tsv`), as correções da divisão em trechos (`segmentacao.json`) e o relatório da colação (`colacao.json`) |
| [`joao/RELATORIO-ETAPA1.md`](joao/RELATORIO-ETAPA1.md) | o relatório da Etapa 1 de João: como o texto foi feito, a conferência com o Corpus Thomisticum (D8), o que o garante, a tabela das seções, os erros de Parma e os limites |
| [`joao/TRADUCAO.md`](joao/TRADUCAO.md) | os critérios da tradução portuguesa de João (Etapa 2): os de Marcos, com o que João acrescenta (o verbo do prólogo, Verbo e verbo, autores, indicações e glossário) |
| [`joao/portugues/`](joao/portugues/) | a tradução portuguesa de João, capítulo por capítulo (Etapa 2): `jo00.txt`, o prefácio, traduzido no piloto (tarefa 2-01) |
| [`joao/revisao-traducao/`](joao/revisao-traducao/) | a conferência de cada capítulo traduzido de João (segunda leitura com o latim, dúvidas, erros de Parma, avisos examinados, sha256 dos dois textos) |
| [`joao/DIARIO-DA-TRADUCAO.md`](joao/DIARIO-DA-TRADUCAO.md) | as escolhas de tradução de João, capítulo por capítulo, com o porquê |
| [`joao/oficina/`](joao/oficina/) | a oficina da tradução de João (tarefa 2-02): as instruções para o tradutor (`INSTRUCOES-TRADUTOR.md`), o diário de trabalho do tradutor (`diario-do-tradutor.md`), o caderno do revisor com o plano dos lotes e as lições (`revisao.md`), os rascunhos (`rascunhos/`, a começar pelo piloto de `jo01`, seções 1 a 4) e as especificações das conferências (`especificacoes/`) |
| [`indice.json`](indice.json) | o índice próprio que o site lê (Etapa 3, decisão D2), separado do índice das homilias: as seções com os autores e os dias, e os Evangelhos de Marcos do índice das leituras com as seções que leem ao menos um versículo deles. **Gerado:** não edite à mão; rode `node ferramentas/homilias/catena/indice_site.mjs gerar` (os testes falham se estiver desatualizado). O estado de cada livro (`previa` ou `publicada`) fica em `ESTADO`, no começo da ferramenta; Marcos está `publicada` |

Situação: Etapas 0 e 1 concluídas. Os erros de impressão de Parma ficam no
texto latino como Parma os imprime (D5). A divisão em trechos foi corrigida
depois do encerramento, com autorização do responsável (tarefa 1-05), e nove palavras
perdidas na votação foram repostas, vistas na imagem de Parma (tarefa 1-06). Na tarefa 1-07, as falhas do latim
achadas na tradução e numa busca em todo o Marcos foram vistas na imagem e corrigidas (relatório da Etapa 1, seção 11); as que a revisão de cada ciclo da tradução acha seguem a regra D6 e são relatadas nessa revisão (`marcos/oficina/revisao.md`). A Etapa 2 (tradução) foi autorizada
pelo responsável em 24/12/2026, e o piloto (o prólogo e Mc 1,1-11), aprovado
no mesmo dia; os capítulos seguintes vão em lotes pela oficina do tradutor
(`marcos/oficina/`); o ciclo 1 (o resto de Mc 1 e Mc 2) está traduzido,
revisto e aprovado, assim como os ciclos 2 (Mc 3 a 6), 3 (Mc 7 a 10) e 4 (Mc 11 a 14); o ciclo 5 (Mc 15 e 16), o último, também foi aprovado. Com ele, os 17 textos de Marcos estão traduzidos e conferidos. O fecho da Etapa 2 (tarefa 2-04, autorizado pelo responsável) os uniformizou: 141 mudanças, só onde a regra já estava decidida, com a conferência refeita (`marcos/RELATORIO-ETAPA2.md`), e o responsável o aprovou em 25/12/2026, autorizando a Etapa 3. Na Etapa 3 (tarefa 3-01), Marcos entrou no site em prévia: um cartão «Catena Aurea» em todo dia cujo Evangelho é de Marcos, separado das homilias, que abre os trechos das seções que leem ao menos um versículo do Evangelho do dia; no catálogo das homilias, Marcos por capítulo; a nota sobre o método e a autoria (D3) na fonte de cada página. O responsável aprovou a prévia e autorizou a publicação em 25/12/2026 (tarefa 3-02). Pela decisão D7, o próximo livro é João, a começar pela Etapa 0, com autorização do responsável. A tradução é do projeto, feita do latim, e o site precisará de
revisão humana.
