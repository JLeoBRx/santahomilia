# Revisão (oficina de tradução, Etapa 2)

Este arquivo é do **revisor**. O tradutor lê, mas não altera. Aqui ficam:

- a próxima tarefa;
- a revisão de cada entrega: as decisões G, as correções e as lições;
- o fechamento de cada sermão.

As regras do trabalho estão em `INSTRUCOES-SONNET.md`.

**Desde o ciclo 4** (decisão do responsável em 2026-12-22: «o que acha dele
traduzir os lotes de 10, depois vc recebe, vc altera com as correções, vc
sobe. Ele fica apenas traduzindo.»; «Ajustar o fluxo»), o tradutor só traduz.
A revisão de cada lote tem, por sermão:

- **Decisões G:** a resposta a cada pergunta do tradutor. Quando a decisão
  muda o texto, ela vira também uma correção.
- **Correções aplicadas pelo revisor:** itens `R-vNN-xx`, cada um com o
  bloco, o antes e o depois literais e o motivo. O revisor os aplica de uma vez
  com `traducao.py aplicar-revisao`, que grava cada correção no rascunho e na
  especificação (motivo «R-vNN-xx (revisor): …») e não grava nada se uma
  delas não se aplicar.
- **Lições:** o que se repetiu no lote e vale para o lote seguinte. O
  tradutor as lê antes de começar.

Depois das correções, o revisor fecha cada sermão. As linhas do log do
tradutor continuam a citar o texto entregue; a correção está na
especificação, com o «antes» literal, e aqui.

**Vereditos:**

- **APROVADO PARA FECHAMENTO:** com as correções aplicadas, o revisor passa o
  rascunho para `portugues/`, registra a conferência, escreve a entrada no
  diário oficial e atualiza o registro editorial.
- **DEVOLVIDO:** exceção, para problema grande demais para o revisor corrigir
  (um parágrafo omitido, um trecho inteiro mal entendido). O tradutor
  responde no seu diário, seção «Resposta à revisão» (instruções, seção 9).

Até o ciclo 3, o tradutor respondia a cada revisão e aplicava ele mesmo os
itens; as revisões desses ciclos, abaixo, seguem esse formato.

## Estado

| Ciclo | Sermão | Situação |
|---|---|---|
| 1 | v27 | aprovado na revisão 2 e fechado (2026-12-21): `portugues/v27.txt`, `revisao-traducao/v27.json`, entrada no diário oficial; aprovado pelo responsável em 2026-12-21 |
| 2 | v28 | aprovado na revisão 2 e fechado (2026-12-22): `portugues/v28.txt`, `revisao-traducao/v28.json`, entrada no diário oficial; aprovado pelo responsável em 2026-12-22 («Aprovar v28 e seguir») |
| 3 | v29 a v38 (lote de 10) | autorizado pelo responsável em 2026-12-22; entregue pelo tradutor; revisão 1 do lote (2026-12-22): DEVOLVIDO, os dez; resposta entregue; revisão 2 do lote (2026-12-22): APROVADO PARA FECHAMENTO, nove; o v33 DEVOLVIDO na revisão 2 do v33 (duas respostas G não aplicadas), resposta conferida e APROVADO PARA FECHAMENTO; os dez fechados pelo revisor em 2026-12-22, um sermão por commit; aprovado pelo responsável em 2026-12-22 |
| 4 | v39 a v48 (lote de 10, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-22 («Aprovar e seguir»); entregue pelo tradutor; revisão do lote (2026-12-22): APROVADO PARA FECHAMENTO, os dez, com 252 correções aplicadas pelo revisor; mais três no fechamento (R-v41-26, R-v44-35, R-v44-36); os dez fechados pelo revisor em 2026-12-22, um sermão por commit; aprovado pelo responsável em 2026-12-22 («Claro, bom trabalho») |
| 5 | v49 a v58 (lote de 10, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-22 («Claro, bom trabalho»); entregue pelo tradutor; revisão do lote (2026-12-22): APROVADO PARA FECHAMENTO, os dez, com 186 correções aplicadas pelo revisor; os dez fechados pelo revisor em 2026-12-22, um sermão por commit; aprovado pelo responsável em 2026-12-22 («Aprovar e seguir ciclo 6») |
| 6 | v59 a v68 (lote de 10, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-22 («Aprovar e seguir ciclo 6»); entregue pelo tradutor; revisão do lote (2026-12-22): APROVADO PARA FECHAMENTO, os dez, com 178 correções aplicadas pelo revisor; os dez fechados pelo revisor em 2026-12-22, um sermão por commit; aprovado pelo responsável em 2026-12-22 («Aprovar ciclo 7») |
| 7 | v69 a v78 (lote de 10, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-22 («Aprovar ciclo 7»); entregue pelo tradutor; revisão do lote (2026-12-22): APROVADO PARA FECHAMENTO, os dez, com 126 correções aplicadas pelo revisor; os dez fechados pelo revisor em 2026-12-22, um sermão por commit; aprovado pelo responsável em 2026-12-22 («Aprovar ciclo 8») |
| 8 | v79 a v85 (lote de 7, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-22 («Aprovar ciclo 8»); entregue pelo tradutor; revisão do lote (2026-12-23): APROVADO PARA FECHAMENTO, os sete, com 79 correções aplicadas pelo revisor; os sete fechados pelo revisor em 2026-12-23 (`portugues/`, `revisao-traducao/`, entradas no diário oficial), um sermão por commit; aprovado pelo responsável em 2026-12-23 («Aprovar ciclo 9») |
| 9 | v01 a v04 e os dois textos de abertura da edição de 1893 (lote de 6, fluxo novo) | preparado e autorizado pelo responsável em 2026-12-23 («Aprovar ciclo 9»); entregue pelo tradutor; revisão do lote (2026-12-23): APROVADO PARA FECHAMENTO, os seis, com 103 correções aplicadas pelo revisor; os seis fechados pelo revisor em 2026-12-23 (`portugues/`, `revisao-traducao/`, entradas no diário oficial), um texto por commit; aprovado pelo responsável em 2026-12-23 («Aprovar ciclo 9», junto com a correção do francês de v04, tarefa 2-19) |

## Próxima tarefa

Nenhuma. A tradução está completa: os 85 sermões e os dois textos de
abertura da edição de 1893, todos fechados e aprovados pelo responsável
(ciclo 9 aprovado em 2026-12-23). Não há lote para o tradutor: se for
chamado agora, não traduza nada e não mude nenhum arquivo. A integração ao
site (2-02) e a distribuição no calendário (Etapa 3) dependem da
autorização do responsável.

## Ciclos concluídos

### Ciclo 1 (concluído) — v27, «Sobre as Rogações, as Procissões, a Abstinência e as Quatro Têmporas»

- **Sermão:** tomo 2, ordem 5. Cerca de 5.860 palavras, 19 parágrafos e 10
  notas (5 de 1883 e 5 de 1893).
- **Tarefa no registro editorial:** 2-10. O revisor a registra no fechamento;
  o tradutor não mexe no registro.
- **Entregas:**
  - `oficina/rascunhos/v27.txt`;
  - `oficina/especificacoes/v27.json`;
  - a seção `## v27` no `diariologSonnet.md`, com as partes A a H das
    instruções (seção 8).

**Pontos que pedem atenção neste sermão.** Não são decisões prontas. São
lugares em que o revisor vai olhar com cuidado, e cada um deve ter as suas
linhas no log.

1. **Cabeçalho sem linha de ocasião.**
   - As duas linhas do cabeçalho são o título («SUR LES ROGATIONS, LES
     PROCESSIONS, / L’Abstinence et les Quatre-Temps»).
   - Ficam duas linhas, com as maiúsculas da edição em cada uma.
2. **Referência da epígrafe.**
   - A referência é «(II Liv. des Rois, VI, 2).», com o ponto fora do
     parêntese.
   - Na tradução, a última linha tem de ser só o parêntese (instruções,
     seções 5 e 6.8; a regra dos livros dos Reis está nas «Escolhas gerais»
     do diário oficial).
   - O nome do livro nas Bíblias de hoje se registra no log e na entrada
     **somente se for conferido**.
3. **«Quatre-Temps».** O precedente é v16: «jeûnes des Quatre-Temps» →
   «jejuns das Quatro Têmporas». Procure, com grep, as outras palavras do
   título («Rogations», «processions», «abstinence») nas traduções já feitas
   antes de fixá-las.
4. **Parênteses.**
   - Há cerca de duas dezenas de parênteses no francês. Uma parte são palavras
     supridas pelo editor de 1883.
   - Cada parêntese tem uma linha no log, dizendo se é palavra suprida ou
     parêntese do autor e onde ficou no português.
   - A contagem de «(» e «)» por bloco tem de bater (a ferramenta confere).
5. **Interjeições e «M.F.».**
   - São 37 «M.F.», 11 «Hélas» e 2 «Eh bien».
   - Cada interjeição juntada à frase seguinte entra no log e no exame dos
     avisos de frases.
6. **Notas.**
   - As de 1893 e as de 1883 se traduzem.
   - Nas notas, os títulos de livros e os nomes de autores ficam como estão.
   - As referências bíblicas vão para o padrão brasileiro.

### Ciclo 2 (concluído) — v28, «Para o dia da Ascensão»

**Autorizado pelo responsável em 2026-12-21 («Aprovar e seguir v28»).**

- **Sermão:** tomo 2, ordem 6. Cerca de 6.500 palavras, 19 parágrafos e 1
  nota (de 1883, do próprio Vianney).
- **Tarefa no registro editorial:** 2-11, registrada pelo revisor no
  fechamento.
- **Entregas:** as mesmas do ciclo 1 (`oficina/rascunhos/v28.txt`,
  `oficina/especificacoes/v28.json` e a seção `## v28` no diário de
  trabalho).

**Lições do ciclo 1 (valem desde a primeira entrega):**

1. **Citações copiadas do arquivo, nunca de memória.** Rode
   `verificar-diario v28` antes de entregar; tem de dar 0.
2. **Guarde o «antes» de cada mudança da segunda leitura** no momento em que
   a fizer. Sem ele, a mudança não entra na conferência.
3. **Exame de aviso só com a causa verificada.** Conte as frases dos dois
   lados; não deduza.
4. **«Erro da edição»** só para erro de impressão lido pelo sentido; o resto
   é «como a edição dá».
5. **Tratamento:** o «tu» depende de uma marca de singular no francês
   (R-v27-01). Uma palavra que serve aos dois números («malheureux») não
   basta; um plural («ingrats») devolve ao «vós».

**Pontos que pedem atenção neste sermão:**

1. **«mon ami» aparece 18 vezes.** Cada trecho em «tu» precisa de uma linha
   no log com o começo e o fim, e a marca de singular que o justifica.
2. **64 parênteses no francês.** Cada um tem a sua linha no log: palavra
   suprida por 1883 ou parêntese do autor, e onde ficou no português.
   **Correção do revisor (revisão 1):** são 61 parênteses no texto. Os 64
   contavam também os 3 do cabeçalho de metadados.
3. **Epígrafe em quatro linhas.** A tradução do francês ocupa duas linhas
   («…vous est promise / dans le ciel.»). A quebra fica no ponto
   correspondente, como em v26.
4. **Nota 1, do próprio Vianney.** É uma frase do sermão, não uma
   referência: traduz-se inteira, com «(Nota do Venerável.)».
5. **Latim fora da epígrafe.** Há uma citação latina no corpo: fica letra por
   letra, com a pontuação brasileira.
   **Correção do revisor (revisão 1, G-13):** este ponto estava errado. O
   corpo do sermão não tem latim; o único latim é o da epígrafe.

### Ciclo 3 (concluído) — lote de dez sermões, v29 a v38

**Autorizado pelo responsável em 2026-12-22.** O processo continua o mesmo;
muda o tamanho do ciclo. O tradutor faz dez sermões seguidos, e o revisor
revisa os dez de uma vez. O modo de trabalho está na seção 11 das instruções.

- **Antes do lote:** responda à revisão 1 do v28 (seção 9 das instruções),
  com commit e push. Não pare depois dela: siga para o v29. A revisão 2 do
  v28 sai junto com a revisão do lote.
  - **Atualização do revisor (2026-12-22):** a resposta chegou antes do lote.
    O v28 foi aprovado na revisão 2 e fechado, então o lote começa direto
    pelo v29.
- **Tarefa no registro editorial:** 2-12, registrada pelo revisor no
  fechamento.
- **Entregas:** para cada sermão, as mesmas do ciclo 1, com um commit por
  sermão.

**Os dez sermões** (tomo 2; dados contados nos arquivos, palavras do texto e
das notas):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v29 | Fête-Dieu | 5.841 | 22 | 24 (23 de 1893, 1 de 1883) | 3 | 31 |
| v30 | 2º domingo depois de Pentecostes — Sur la sainte Messe | 8.149 | 25 | 20 (14 de 1893, 6 de 1883) | 0 | 29 |
| v31 | 3º domingo depois de Pentecostes — Sur la miséricorde de Dieu | 6.056 | 22 | 23 (1893) | 0 | 27 |
| v32 | 3º domingo depois de Pentecostes — Sur la miséricorde de Dieu envers le Pécheur | 3.891 | 16 | 20 (1893) | 0 | 9 |
| v33 | 4º domingo depois de Pentecostes — Sur l’Espérance | 7.336 | 21 | 13 (12 de 1893, 1 de 1883) | 1 | 22 |
| v34 | 5º domingo depois de Pentecostes — Sur le deuxième Commandement de Dieu | 7.549 | 28 | 9 (6 de 1893, 3 de 1883) | 4 | 47 |
| v35 | 6º domingo depois de Pentecostes — Sur la Communion | 7.697 | 23 | 16 (15 de 1893, 1 do projeto) | 0 | 28 |
| v36 | 7º domingo depois de Pentecostes — Sur la fausse et vraie Vertu | 7.525 | 26 | 10 (9 de 1893, 1 de 1883) | 7 | 22 |
| v37 | 7º domingo depois de Pentecostes — Sur le Mensonge | 6.847 | 23 | 17 (16 de 1893, 1 de 1883) | 1 | 25 |
| v38 | 7º domingo depois de Pentecostes — Sur la nécessité de faire de bonnes œuvres | 7.706 | 22 | 20 (1893) | 0 | 27 |

**Lições dos ciclos 1 e 2 (valem para os dez):**

1. Citações copiadas do arquivo, nunca de memória; `verificar-diario` em 0.
2. O «antes» de cada mudança é guardado quando a mudança é feita.
3. Exame de aviso só com a causa verificada.
4. «Erro da edição» só para erro de impressão.
5. «tu» só com marca de singular; o plural devolve o «vós» (R-v27-01).
6. O fiel que fala ao pregador usa «o senhor» (R-v28-01).
7. A vírgula depois do adjunto anteposto fica (R-v28-02; seção 6.4).
8. «il ne faut pas» e «il ne faudrait pas» de proibição não são «não é
   preciso»: «não se deve», «não deverias» ou «seria preciso não…»
   (R-v28-03).
9. Falsos amigos já vistos:
   - «seul» antes do nome é «só» (R-v28-04);
   - «fâché» de arrependimento é «pesaroso» (R-v28-07);
   - «déranger» de conduta é «desencaminhar» (R-v28-06).
10. O parêntese marca só a palavra que 1883 supriu (R-v28-08).
11. Releia cada frase contra o francês, atrás de palavra omitida (R-v28-05).

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Notas de 1893.** São 158 nos dez sermões, quase todas referências
   bíblicas («CANT. V, 8.»). Siga a seção 6.8, que agora traz os Salmos na
   numeração da Vulgata.
2. **v34, epígrafe.** É um verso dos mandamentos rimados franceses:
   «“ Dieu en vain tu ne jureras ni autre chose pareillement. ”».
   - Não há precedente nos sermões traduzidos, e o mesmo tipo volta em v45,
     v46 e v48.
   - Traduza ao pé da letra, com o «tu» do mandamento e as aspas.
   - Ponha a escolha em G: o revisor decide, e a decisão vale para os
     outros três.

   **Correção do revisor (revisão 1 do lote):** este ponto estava errado. O
   verso não volta em v45, v46 e v48, que têm epígrafes bíblicas; a decisão
   de G-01 vale só para o v34.
3. **v35, nota 11.** É uma «Nota do projeto», já em português: copia-se como
   está (seção 6.8; v23, v26).
4. **v31 e v32** tratam do mesmo tema, a misericórdia de Deus. O vocabulário
   dos dois tem de bater.
5. **Tratamento.** «mon ami» aparece no v29 (3), v33 (1), v34 (4), v36 (7,
   e mais 1 «mon frère») e v37 (1). Cada trecho em «tu» tem começo, fim e
   marca de singular no log.
6. **Latim no corpo.** Uma busca por palavras latinas comuns não achou citação
   latina no corpo dos dez. Se achar, fica letra por letra e se registra.

**No fim:** commit «Vianney 2-12 (oficina): lote v29 a v38 entregue para
revisão», push, e pare. O responsável avisa o revisor.

**Atualização do revisor (2026-12-22):** o lote foi entregue e revisado. A
revisão 1 do lote, no fim deste arquivo, devolve os dez. A próxima tarefa do
tradutor é a resposta, sermão por sermão, como diz «Para a resposta» dessa
revisão.

### Ciclo 4 (concluído) — lote de dez sermões, v39 a v48 (fluxo novo)

**Autorizado pelo responsável em 2026-12-22** («Aprovar e seguir»). Comece
pelo v39.

**Situação (2026-12-22):** entregue pelo tradutor, revisado e fechado: os
dez estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v39 a v48)», no
fim deste arquivo, com as lições para o ciclo 5. O ciclo 5 depende da
autorização do responsável.

**Atualização do revisor (2026-12-22):** o lote foi aprovado pelo
responsável («Claro, bom trabalho»), que autorizou o ciclo 5 (v49 a v58).

**O que muda (instruções, seções 1, 2, 9 e 11):** você traduz os dez,
sermão por sermão, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os sermões. Você não responde à revisão. Só há resposta se um sermão for
devolvido, o que fica para problema grande.

- **Tarefa no registro editorial:** 2-13, registrada pelo revisor.
- **Entregas:** para cada sermão, as mesmas dos ciclos anteriores
  (rascunho, especificação, seção do diário com as partes A a H), com um
  commit por sermão; `medir-rascunho` sem erro e sem aviso de fórmula,
  `verificar-espec` e `verificar-diario` em 0, testes com `fail 0`.

**Os dez sermões** (tomos 2 e 3; dados contados nos arquivos, palavras dos
parágrafos e das notas):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v39 | 8º domingo depois de Pentecostes — Sur le jugement particulier | 5.560 | 16 | 7 (4 de 1893, 3 de 1883) | 2 | 32 |
| v40 | 9º domingo depois de Pentecostes — Sur les larmes de Jésus-Christ | 7.497 | 23 | 11 (10 de 1893, 1 de 1883) | 1 | 44 |
| v41 | 10º domingo depois de Pentecostes — Sur l’Orgueil | 6.432 | 28 | 28 (24 de 1893, 4 de 1883) | 3 | 24 |
| v42 | 11º domingo depois de Pentecostes — Sur le Jugement téméraire | 6.860 | 24 | 17 (16 de 1893, 1 de 1883) | 1 | 37 |
| v43 | 11º domingo depois de Pentecostes — Sur la Médisance | 6.063 | 23 | 16 (12 de 1893, 4 de 1883) | 5 | 27 |
| v44 | 11º domingo depois de Pentecostes — Sur les péchés cachés en confession | 7.944 | 25 | 3 (2 de 1893, 1 de 1883) | 9 | 85 |
| v45 | 12º domingo depois de Pentecostes — Sur le premier Commandement de Dieu | 7.068 | 25 | 45 (43 de 1893, 1 de 1883, 1 do projeto) | 1 | 29 |
| v46 | 12º domingo depois de Pentecostes — Sur le premier Commandement de Dieu (Deuxième Sermon) | 7.773 | 30 | 30 (29 de 1893, 1 de 1883) | 0 | 33 |
| v47 | 12º domingo depois de Pentecostes (Troisième Sermon) — Sur l’amour du prochain | 6.845 | 22 | 16 (1893) | 8 | 17 |
| v48 | 13º domingo depois de Pentecostes — Sur l’Absolution | 6.689 | 19 | 17 (14 de 1893, 2 de 1883, 1 do projeto) | 7 | 31 |

**Lições do ciclo 3 (valem para os dez; o detalhe está na revisão 1 do lote
v29 a v38, abaixo):**

1. **«tu» nas falas dos relatos** (R-L3-01; seção 6.2): personagem que fala
   a uma só pessoa usa «tu», como Jesus a Zaqueu e a Madalena, Natã a Davi,
   Isabel a Maria, o demônio ao solitário. O «mon ami» do pregador também é
   marca de singular. A deferência continua «o senhor» (o fiel ao pregador, o
   camponês ao nobre).
2. **Fórmulas fixas** (R-L3-02; seção 6.3): o `medir-rascunho` acusa as que
   faltam; não entregue com aviso de fórmula.
3. **Pergunta negativa que 1883 fecha com ponto** (R-L3-03; seção 6.4):
   sentido afirmativo, com o ponto de 1883 («Vede se não…», «Certamente…»,
   «bem»).
4. **Respostas G:** quando o revisor decide uma forma, é ele quem a aplica.
   Na pergunta, dê a opção escolhida e a alternativa com o trecho literal.
5. **Sentidos já vistos:** «de ce que» causal → «porque» (R-v33-04);
   «remettre un péché» → «perdoar» (R-v33-04); «en imposer à» → «iludir»
   (R-v37-04); «finement» → «com astúcia» e «s’y prendre» → «proceder»
   (R-v38-03); «diable de» é locução invariável (R-v34-07).
6. **Plural da fala ao auditório** (seção 6.2): «estais obrigados», «vós
   mesmos», «sois tentados» (R-v34-04, R-v37-06).
7. **Nota de 1883 que explica uma palavra francesa:** o texto guarda a
   palavra explicada, senão a nota repete o texto («as mostras[^12]»,
   R-v33-05, como R-v30-04).
8. **Gramática:** mesóclise com o futuro («Dir-lhe-eis», R-v34-06); o
   subjuntivo depois de «talvez» («talvez me digais», R-v35-06).
9. **Primeira Carta de Pedro:** «1Pd» (R-v37-07).

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Epígrafes.** A linha portuguesa traduz a linha francesa, com o
   tratamento que ela dá: «Vous aimerez le Seigneur votre Dieu» → «Amareis o
   Senhor vosso Deus» (v33). Vale para v45, v46 e v47 («Allez, et faites de
   même»). O latim fica letra por letra, inclusive «fevit» (v40) e «coeteri»
   (v42).
2. **v46 e v47, cabeçalhos.** «(Deuxième Sermon)» e «(Troisième Sermon)»
   são linhas do cabeçalho; ficam no lugar, traduzidas.
3. **v44.** São 85 parênteses de 1883 e 9 «mon ami»: confira os
   parênteses um a um com o `medir-rascunho`.
4. **v45 e v48.** Cada um tem uma nota do projeto, já em português, sobre um
   parêntese de 1883 sem par: no v45 a edição fecha um parêntese que não abriu
   (nota 24); no v48 abre um e não o fecha (nota 15). Copie a nota sem traduzir
   e reproduza o parêntese sozinho, no mesmo ponto da frase.

### Ciclo 5 (concluído) — lote de dez sermões, v49 a v58 (fluxo novo)

**Autorizado pelo responsável em 2026-12-22** («Claro, bom trabalho», em
resposta à pergunta «O senhor aprova o lote v39 a v48 e autoriza o ciclo 5
(v49 a v58)?»). Comece pelo v49.

**Situação (2026-12-22):** entregue pelo tradutor, revisado e fechado: os
dez estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v49 a v58)», no
fim deste arquivo, com as lições para o ciclo 6. O ciclo 6 depende da
autorização do responsável.

**Atualização do revisor (2026-12-22):** o lote foi aprovado pelo
responsável («Aprovar e seguir ciclo 6»), que autorizou o ciclo 6 (v59 a
v68).

**Como no ciclo 4** (instruções, seções 1, 2, 9 e 11): você traduz os dez,
sermão por sermão, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os sermões. Você não responde à revisão.

- **Tarefa no registro editorial:** 2-14, registrada pelo revisor.
- **Entregas:** para cada sermão, as mesmas do ciclo 4 (rascunho,
  especificação, seção do diário com as partes A a H), com um commit por
  sermão; `medir-rascunho` sem erro e sem aviso de fórmula, `verificar-espec`
  e `verificar-diario` em 0, testes com `fail 0`.
- **Fim do lote:** commit «Vianney 2-14 (oficina): lote v49 a v58 entregue
  para revisão», push, e pare (instruções, seção 11.8).

**Os dez sermões** (tomo 3; dados contados nos arquivos: palavras dos
parágrafos e das notas; parênteses dos parágrafos):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v49 | 14º domingo depois de Pentecostes — Sur le service de Dieu | 6.968 | 20 | 23 (21 de 1893, 2 de 1883) | 2 | 22 |
| v50 | 14º domingo depois de Pentecostes — Sur le Monde | 7.093 | 16 | 11 (10 de 1893, 1 de 1883) | 3 | 36 |
| v51 | 15º domingo depois de Pentecostes — Sur la pensée de la mort | 6.643 | 23 | 18 (1893) | 4 | 33 |
| v52 | 16º domingo depois de Pentecostes — Sur l’Humilité | 5.482 | 19 | 38 (35 de 1893, 3 de 1883) e 1 sem chamada (1893) | 1 | 25 |
| v53 | 17º domingo depois de Pentecostes — Sur l’amour de Dieu | 6.184 | 23 | 15 (1893) | 0 | 28 |
| v54 | 17º domingo depois de Pentecostes — Sur la Charité (Fragments) | 6.408 | 32 | 21 (18 de 1893, 3 de 1883) | 1 | 26 |
| v55 | 17º domingo depois de Pentecostes — Sur la pureté | 6.447 | 25 | 21 (1893) | 1 | 31 |
| v56 | 18º domingo depois de Pentecostes — Sur la Tiédeur | 6.347 | 23 | 3 (1 de 1893, 2 de 1883) | 1 | 14 |
| v57 | 18º domingo depois de Pentecostes — Sur l’Envie | 6.642 | 27 | 32 (31 de 1893, 1 de 1883) | 1 | 8 |
| v58 | 19º domingo depois de Pentecostes — Sur l’Impureté | 6.304 | 28 | 20 (1893) | 0 | 3 |

**Lições do ciclo 4:** leia antes de começar as «Lições para o lote
seguinte», na revisão do lote v39 a v48, no fim deste arquivo. Valem para os
dez. As que mais pesaram:

1. **Pergunta negativa que afirma** (R-L3-03; 6.4): escapou cinco vezes.
2. **Formas da casa:** «dir-me-eis», «Ei-lo», «dar esmola», «patrões e
   patroas», «tomar em boa / má parte», «Conta X que», «Como,». Antes de
   escrever «precedente: nenhum», procure com `grep` em `portugues/`.
3. **Decalques:** «ter por dever», «em vez de», «outra coisa senão»,
   «dignar-se», «só X» (não «X só»).
4. **«il ne faut pas» é proibição:** «não se deve», «não nos devemos
   contentar» (R-v42-10, R-v44-35). «Não é preciso» diz outra coisa.
5. **Tratamento:** o predicado no singular («un hypocrite», «malheureux») é
   marca de singular; numa frase em «vós», o particípio vai para o plural.
6. **Notas:** o título da obra fica como está; o resto da nota se traduz,
   também o nome do santo que segue o título («São Macário do Egito»,
   R-v41-26).

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Epígrafes.** A linha portuguesa traduz a linha francesa, com o
   tratamento que ela dá:
   - v56 está em «tu» (Ap 3,16: «Mais parce que tu es tiède… je vais te
     vomir de ma bouche»), e a tradução também;
   - v53 é a mesma linha do v46: «Amareis o Senhor vosso Deus.»;
   - v54, «Vous aimerez le Seigneur de tout votre cœur», em «vós».

   O latim fica letra por letra, inclusive «prinaum» (v49), «portæ», «suæ»
   e «hæc» (v51) e o espaço antes de «:» e de «?» (v51, v57, v58). No v51 a
   linha francesa tem um parêntese de 1883, «(de Naïm,)», que fica no mesmo
   lugar, com a vírgula dentro. No v51 e no v58 o latim e a linha francesa
   ocupam duas linhas cada; a tradução fica com o mesmo número de linhas (o
   `medir-rascunho` confere).
2. **v54, cabeçalho.** Três linhas: «Sur la Charité» e «(Fragments)». A
   terceira fica no lugar, traduzida, como «(Deuxième Sermon)» no v46.
3. **v52, nota sem chamada.** Depois da nota 38 vem um bloco
   «@nota-sem-chamada 1893» («MATTH. XV, 25.»). A Etapa 1 decidiu
   preservá-lo assim, porque o lugar da chamada não está impresso (decisão
   v52-sc, 1C3-02). Copie o cabeçalho do bloco como está, traduza só a
   referência («Mt 15,25.») e não crie chamada no texto.
4. **v56, notas 1 e 2 de 1883.** Explicam duas expressões do texto: «Il a
   passé[^1]» (nota: «Passer, absoudre.») e «Je ne vois les heures[^2]
   d’être établie» (nota: «Il me tarde.»). O texto guarda a expressão que a
   nota explica, senão a nota repete o texto (lição 7 do ciclo 3; G-05 do
   v46); a nota se traduz.
5. **Ribadeneira.** Muitas notas de 1893 o citam (v49, v50, v51, v53, v54,
   v55, v58). Nos sermões fechados:
   - a referência sem verbo, só o nome e a data, fica como está, em francês:
     «RIBADENEIRA, au 21 janvier.» (v37 G-08; v46 G-07);
   - a frase com verbo se traduz, com a data: «Voir Ribadéneira, au 30
     novembre.» → «Ver Ribadéneira, em 30 de novembro.», como «Ver em
     Ribadeneira a vida de Santa Regina, virgem e mártir, em 7 de setembro.»
     (v45 nota 19);
   - na nota que junta as duas coisas (v53 nota 10: «Ribadeneira au 20
     septembre. L’histoire de Sainte Eustache…»), a referência fica e a
     frase se traduz;
   - o nome fica com a grafia de cada nota (Ribadéneira, Ribadénéira,
     RIBADÉNÉRIA, RIBADENERIA).
6. **Vie des Pères du désert.** O título fica em francês, como a edição o
   imprime, também onde falta o «s» («Vie des Père du désert», v52 nota 18
   e v57 nota 13: registre em «O que ficou como a edição dá»). «t. Ier» →
   «t. I» (v45 nota 18). O resto da nota se traduz: «Saint Zozime et Saint
   Marie Egyptienne» (v51 nota 17, com «Saint» por «Sainte» na edição),
   «saint Sérapion le Sédonite» (v54 nota 11).
7. **Padre Lejeune (v58 nota 7).** A nota se traduz, e o título do sermão
   citado também, como no v46 nota 23 («Citado pelo Padre Lejeune, t. III,
   Sermão XLV, Do amor de Deus.») e no v48 nota 6.

### Ciclo 6 (concluído) — lote de dez sermões, v59 a v68 (fluxo novo)

**Autorizado pelo responsável em 2026-12-22** («Aprovar e seguir ciclo 6»,
em resposta à pergunta «O senhor aprova o lote v49 a v58 e autoriza o ciclo
6 (v59 a v68)?»). Comece pelo v59.

**Situação (2026-12-22):** entregue pelo tradutor, revisado e fechado: os
dez estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v59 a v68)», no
fim deste arquivo, com as lições para o ciclo 7. O ciclo 7 depende da
autorização do responsável.

**Como nos ciclos 4 e 5** (instruções, seções 1, 2, 9 e 11): você traduz os
dez, sermão por sermão, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os sermões. Você não responde à revisão.

- **Tarefa no registro editorial:** 2-15, registrada pelo revisor.
- **Entregas:** para cada sermão, as mesmas dos ciclos 4 e 5 (rascunho,
  especificação, seção do diário com as partes A a H), com um commit por
  sermão; `medir-rascunho` sem erro e sem aviso de fórmula, `verificar-espec`
  e `verificar-diario` em 0, testes com `fail 0`.
- **Fim do lote:** commit «Vianney 2-15 (oficina): lote v59 a v68 entregue
  para revisão», push, e pare (instruções, seção 11.8).

**Os dez sermões** (v59 a v63, fim do tomo 3; v64 a v68, começo do tomo 4,
as festas do ano; dados contados nos arquivos: palavras dos parágrafos e das
notas; parênteses dos parágrafos):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v59 | 20º domingo depois de Pentecostes — Devoir des parents envers les enfants | 7.001 | 26 | 7 (1893) | 5 | 1 |
| v60 | 20º domingo depois de Pentecostes — Sur l’Ivrognerie | 6.542 | 23 | 18 (14 de 1893, 4 de 1883) | 4 | 3 |
| v61 | 21º domingo depois de Pentecostes — Sur la Colère | 6.632 | 23 | 31 (28 de 1893, 3 de 1883) | 2 | 8 |
| v62 | 22º domingo depois de Pentecostes — Sur la Restitution | 6.167 | 20 | 23 (10 de 1893, 13 de 1883) | 9 | 0 |
| v63 | 23º domingo depois de Pentecostes — Sur la mort du juste | 5.286 | 17 | 29 (26 de 1893, 3 de 1883) | 1 | 4 |
| v64 | 3 de maio, Invenção da Santa Cruz — Sur la Croix | 6.223 | 20 | 13 (8 de 1893, 5 de 1883) | 1 | 3 |
| v65 | 24 de junho, Festa de São João Batista | 6.605 | 18 | 23 (21 de 1893, 2 de 1883) | 0 | 0 |
| v66 | 1º de agosto, Sobre o martírio dos Macabeus | 5.817 | 14 | 7 (5 de 1893, 2 de 1883) | 0 | 8 |
| v67 | 15 de agosto, Festa da Assunção — Sur les grandeurs de Marie | 5.125 | 16 | 4 (1893) | 2 | 5 |
| v68 | 8 de setembro, Festa da Natividade da Santa Virgem | 5.449 | 12 | 11 (1893) | 0 | 5 |

**Lições do ciclo 5:** leia antes de começar as «Lições para o lote
seguinte», na revisão do lote v49 a v58, no fim deste arquivo. Valem para os
dez, com as do ciclo 4. As que mais pesaram:

1. **Tratamento entre personagens** (R-L3-01): o «vous» a uma só pessoa
   dentro de um relato é «tu». Escapou em sete sermões: o santo ao juiz, à
   mulher que o tenta, Deus ou o profeta a uma pessoa, entre reis e amigos.
   «o senhor» fica só nas deferências da lista da seção 6.2.
2. **Número no «vós» ao auditório:** o adjetivo ou particípio que só
   concorda com o «vous» («fâché», «fatigué», «esclave», «vous-même») vai
   para o plural; o predicado nominal no singular e o vocativo marcam o
   singular.
3. **Formas da casa** que escaparam de novo: «em vez de» (sete vezes),
   «Ei-lo/Ei-la» (seis), «se vos apraz», «dar esmola», «prestar atenção».
4. **Sem o «se» indeterminado com pronome oblíquo:** «os instruíam», «o
   encontramos».
5. **Perguntas de 1883:** a negativa fechada com ponto afirma; a positiva
   fechada com ponto nega; o «?» de 1883 numa exclamação fica.

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Cabeçalhos do tomo 4 (v64 a v68).** Começam pela data da festa, que
   não tem precedente nos sermões fechados. Traduza a data, em maiúsculas
   como a edição, com o ordinal brasileiro para o dia 1: «3 DE MAIO», «24
   DE JUNHO», «1º DE AGOSTO», «15 DE AGOSTO», «8 DE SETEMBRO». A festa e o
   título seguem nas linhas seguintes, como a edição: «INVENÇÃO DA SANTA
   CRUZ» e «Sobre a Cruz» (v64); «FESTA DE SÃO JOÃO BATISTA» (v65); «SOBRE
   O MARTÍRIO DOS MACABEUS[^1]» (v66); «FESTA DA ASSUNÇÃO DA SANTA VIRGEM»
   e «Sobre as grandezas de Maria[^1]» (v67); «FESTA DA NATIVIDADE DA SANTA
   VIRGEM» (v68). «sainte Vierge» → «Santa Virgem», a forma dos sermões
   fechados; «très sainte Vierge» → «Santíssima Virgem».
2. **Chamada de nota no cabeçalho (v66, v67).** Fica no mesmo lugar, como
   «(Segundo Sermão)[^1]» no v06. As duas notas são de 1893 e se traduzem
   (v66: a festa dos Macabeus na diocese de Belley; v67: «Voir Ribadénéria,
   au 15 août.» → «Ver Ribadénéria, em 15 de agosto.»).
3. **Epígrafes.** A linha portuguesa traduz a linha francesa, com o
   tratamento que ela dá:
   - v61 está em «tu» (o servo ao companheiro: «Rends-moi ce que tu
     dois»), e a tradução também, como no v56;
   - v66, «plutôt que de violer» → «em vez de violar» (forma da casa);
   - v68 traduz a linha francesa, que não é a letra do latim: «C’est de
     Marie qu’il nous est né un Sauveur.»

   Os salmos ficam com a numeração da edição (Vulgata), como «(PS. CXVIII,
   19.)» → «(Sl 118,19)» nos sermões fechados: v63 «(Sl 115,15)», v65 «(Sl
   67,36)». «II L. des Machabées» → «2Mc» (v66). O latim fica letra por
   letra, com o espaço antes de «;» e «:» onde a edição o põe (v61, v62).
4. **v64, o parágrafo «(Note du Saint.)».** No arquivo, o §16 termina em
   «Saint Jean», o §17 é só «(Note du Saint.)» e o §18 começa em
   «Chrysostome». A Etapa 1 decidiu preservar essa forma como está, sem
   mover, apagar nem juntar os parágrafos (decisão v64, 1C2-16; a origem do
   fragmento não foi demonstrada). Traduza os três como estão: o §16 termina
   em «São João», o §17 é «(Nota do Santo.)», como «(Nota do Santo)» no v27,
   e o §18 começa em «Crisóstomo». Registre em «O que ficou como a edição
   dá».
5. **Notas de 1883 que explicam uma palavra do texto** (v60, v62, v64,
   v65, v66; treze no v62). O texto guarda a palavra que a nota explica,
   vertida ao pé da letra ou pela palavra regional mais próxima, e a nota
   se traduz: «não se podia contentar[^5]» com a nota «Cansar-se.» (v26),
   «essas trufas[^5]» com «Trufas; batatas.» (v34), «Ele passou[^1]» com
   «Passar, absolver.» (v56). Senão a nota repete o texto. No v62 algumas
   palavras não têm equivalente português («bichets», «riote», «granger»,
   «ravière»): proponha uma forma e faça a pergunta G de cada uma.
6. **Assinaturas das notas.** «(Note du Vénérable.)» → «(Nota do
   Venerável.)», como nos sermões fechados; «(Note des éditeurs.)» →
   «(Nota dos editores.)» (v62 nota 16); «Voir note A du tome I» → «Ver nota
   A do tomo I» (v65 nota 8). As referências bíblicas das notas de 1883 se
   normalizam como as de 1893: «Psaume c, v. 8.» → «Sl 100,8.» (v61 nota
   5), «Ps. xxx, 10.» → «Sl 30,10.» (v63 nota 13). O Padre Le Jeune da nota
   24 do v61 fica com a grafia da nota («Lejeune» no corpo do mesmo sermão),
   e «page» → «página», como «tomo IV, página 620» nos sermões fechados.
7. **«mes enfants», «mes amis» (tomo 4).** São o auditório, no plural:
   «meus filhos», «meus amigos», com «vós», como nos sermões fechados.

### Ciclo 7 (concluído) — lote de dez sermões, v69 a v78 (fluxo novo)

**Autorizado pelo responsável em 2026-12-22** («Aprovar ciclo 7», em
resposta à pergunta «O senhor aprova o lote v59 a v68 e autoriza o ciclo 7
(v69 a v78)?»). Comece pelo v69.

**Situação (2026-12-22):** entregue pelo tradutor, revisado e fechado: os
dez estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v69 a v78)», no
fim deste arquivo, com as lições para o ciclo 8. O ciclo 8 depende da
autorização do responsável.

**Como nos ciclos 4 a 6** (instruções, seções 1, 2, 9 e 11): você traduz os
dez, sermão por sermão, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os sermões. Você não responde à revisão.

- **Tarefa no registro editorial:** 2-16, registrada pelo revisor.
- **Entregas:** para cada sermão, as mesmas dos ciclos 4 a 6 (rascunho,
  especificação, seção do diário com as partes A a H), com um commit por
  sermão; `medir-rascunho` sem erro e sem aviso de fórmula, `verificar-espec`
  e `verificar-diario` em 0, testes com `fail 0`.
- **Fim do lote:** commit «Vianney 2-16 (oficina): lote v69 a v78 entregue
  para revisão», push, e pare (instruções, seção 11.8).

**Os dez sermões** (tomo 4: as festas de outubro e novembro e os sermões
avulsos; dados contados nos arquivos: palavras dos parágrafos e das notas;
parênteses dos parágrafos):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v69 | 1º domingo de outubro, Festa do Santo Rosário | 5.626 | 19 | 9 (8 de 1893, 1 de 1883) | 3 | 10 |
| v70 | 2 de outubro, Festa dos Santos Anjos da Guarda | 6.263 | 22 | 34 (32 de 1893, 2 de 1883) | 0 | 5 |
| v71 | 1º de novembro, Festa de Todos os Santos — Sur la Sainteté | 4.026 | 14 | 14 (13 de 1893, 1 de 1883) | 0 | 4 |
| v72 | Segundo sermão para a festa de Todos os Santos — Sur le culte des Saints et des saintes Images | 3.934 | 12 | 16 (12 de 1893, 4 de 1883) | 2 | 7 |
| v73 | 2 de novembro, Comemoração dos Mortos | 6.118 | 18 | 18 (13 de 1893, 5 de 1883) | 3 | 2 |
| v74 | Outro sermão para o dia dos Mortos | 3.876 | 13 | 13 (11 de 1893, 2 de 1883) | 2 | 5 |
| v75 | Sermão para a festa do santo padroeiro | 6.207 | 19 | 16 (12 de 1893, 4 de 1883) | 1 | 13 |
| v76 | Sermão para a festa da Dedicação — Du respect que l’on doit avoir dans les églises | 6.158 | 20 | 14 (1893) | 0 | 14 |
| v77 | Sur la Religion | 4.402 | 17 | 6 (3 de 1893, 3 de 1883) | 1 | 11 |
| v78 | Sermão sobre a Confirmação — Dispositions qu’il faut avoir pour recevoir ce sacrement | 4.914 | 28 | 6 (5 de 1893, 1 de 1883) | 2 | 12 |

**Lições do ciclo 6:** leia antes de começar as «Lições para o lote
seguinte», na revisão do lote v59 a v68, no fim deste arquivo. Valem para os
dez, com as dos ciclos 4 e 5. As que mais pesaram:

1. **O «se» indeterminado** (R-v41-09): nunca com pronome oblíquo nem
   dobrado. Escapou em oito sermões (17 correções). Use a 1ª pessoa do
   plural («Podemos… irar-nos», «não nos devemos contentar») ou a 3ª do
   plural («que lhe falem», «que começavam a espalhar»).
2. **Notas de Ribadeneira** (ponto 5 do ciclo 5): a referência só de nome
   e data fica em francês, com a data («RIBADENERIA, au 4 août.»); a nota
   com verbo se traduz; o nome guarda a grafia de cada nota. Escapou em seis
   sermões (15 correções).
3. **Tratamento entre personagens** (6.2; R-L3-01): o «vous» a uma só
   pessoa dentro de um relato é «tu», também do profeta ao rei, dos filhos
   ao pai, do coro a um só e de Deus ou do Espírito Santo a uma criatura
   fora da oração. As parábolas ficam em «tu», como nas Bíblias.
4. **A apóstrofe que abre o «tu»:** o «mon ami», o «ma sœur», o «ma mère»
   abrem o «tu» até o «M.F.», um plural ou um imperativo ao auditório; sem
   nenhum deles, até o fim do parágrafo.
5. **Formas da casa e decalques:** «dir-me-eis», «se vos apraz», «prestai-me
   a vossa atenção», «dar a conhecer», «um Pai-Nosso e uma Ave-Maria»,
   «preferir X a Y»; «só» antes do artigo ou do possessivo («só a sua
   presença»); «diz-lhe» no relato no presente.

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Cabeçalhos.** Uma linha portuguesa por linha francesa, em maiúsculas
   como a edição, com o ordinal brasileiro para o dia 1 e as formas dos
   sermões fechados («(Segundo Sermão)» no v06; «PARA O DIA DA ASCENSÃO» no
   v28):
   - v69: «PRIMEIRO DOMINGO DE OUTUBRO» e «FESTA DO SANTO ROSÁRIO»;
   - v70: «2 DE OUTUBRO» e «FESTA DOS SANTOS ANJOS DA GUARDA»;
   - v71: «1º DE NOVEMBRO», «FESTA DE TODOS OS SANTOS» e «Sobre a
     Santidade»;
   - v72: «SEGUNDO SERMÃO», «PARA A», «FESTA DE TODOS OS SANTOS» e «Sobre o
     culto dos Santos e das santas Imagens»;
   - v73: «2 DE NOVEMBRO» e «COMEMORAÇÃO DOS MORTOS»;
   - v74: «OUTRO SERMÃO» e «PARA O DIA DOS MORTOS»;
   - v75: «SERMÃO» e «PARA A FESTA DO SANTO PADROEIRO»;
   - v76: «SERMÃO», «PARA», «A FESTA DA DEDICAÇÃO» e «Do respeito que se
     deve ter nas igrejas»;
   - v77: «SOBRE A RELIGIÃO»;
   - v78: «SERMÃO», «SOBRE A CONFIRMAÇÃO» e «Disposições que é preciso ter
     para receber este sacramento».
2. **Epígrafes.** A linha portuguesa traduz a linha francesa, com o
   tratamento que ela dá, mesmo a uma só pessoa, como no v39 («Prestai-me
   contas da vossa administração»):
   - v69, «Mon fils, voilà votre Mère» → em «vós», «a vossa Mãe»;
   - v71, «Soyez saint» no singular: 1883 imprime assim, na epígrafe e no §1
     (conferido na imagem na Etapa 1); traduza «Sede santo», nos dois
     lugares, e registre em «O que ficou como a edição dá»;
   - v74, «(Job., IX, 21.)» → «(Jó 9,21)», a referência da edição (corrigida
     de «2L.» na Etapa 1); o texto citado é de Jó 19,21, o que não foi
     conferido num texto bíblico: registre em «O que ficou como a edição
     dá».

   Os salmos ficam com a numeração da edição (Vulgata): v72 «(Sl 67,36)»,
   como no v65; v77 «(Sl 13,1)». «II. Cor.» → «2Cor» (v78). O latim fica
   letra por letra, com o espaço antes de «;» e «:» onde a edição o põe
   (v75, v77).
3. **Notas de Ribadeneira deste lote.** Só de nome e data, em francês: v69
   notas 6 e 8; v70 notas 11, 16, 17 e 27; v71 nota 4; v72 notas 4 e 13;
   v75 nota 16. Com uma frase depois da referência, a referência fica e a
   frase se traduz: v70 nota 13 («…, qui rapporte différemment le dernier
   détail.») e nota 32 («Saint Victor de Marseille.» → «São Vítor de
   Marselha.»), como no v63 nota 12 e no v68 nota 11. As grafias
   «RIBADEBERIA» (v71 nota 4) e «RIBADENARIA» (v72 nota 4) são da edição e
   foram preservadas na Etapa 1 (`revisao-1883/notas-tomo4.json`): ficam, e
   vão em «O que ficou como a edição dá».
4. **Obras citadas nas notas.** O título fica como a edição dá: «Vie des
   Pères du désert» (v70 notas 31 e 34; v71 nota 7; v72 notas 6 e 12; v75
   nota 7, «Vie des pères du desert»), «Vie de S. François de Sales, par M.
   Hamon» (v70 nota 12), «Patrologie latine» (v69 nota 7, dentro de uma
   frase que se traduz); «t. Ier» e «t. 1er» → «t. I». Os títulos do Padre
   Lejeune se traduzem (v73 nota 11, com «De le justice» lido «De la
   justice»; v74 nota 10), como no v46, no v48, no v58 e no v65. «Voyez
   Fleury, t. XI, an. 877.» → «Ver Fleury, t. XI, ano 877.» (v73 nota 17).
5. **Notas de 1883 que remetem a outro sermão da edição** (v71 nota 2; v72
   notas 14 e 15; v77 notas 5 e 6). Traduza; o sermão citado vai com o
   título do cabeçalho traduzido («Sermão para o 17º domingo depois de
   Pentecostes», «sermão para a festa da Natividade», «Sermão sobre o
   Martírio dos Macabeus») e as páginas ficam como a edição dá («tomo III,
   p. 217», «p. 88», «p. 44», «p. 46»): são da edição francesa.
6. **v72 nota 10 (1883)** repete, com pequenas diferenças, a nota 11 do v64,
   já fechada (a cruz de Cristo achada por Santa Helena). Use a mesma
   tradução onde o francês for igual, e siga o francês onde ele diferir; os
   historiadores com as formas do v64: «Eusébio, Teodoreto, Rufino,
   Sócrates, Sozomeno, Teófano». A nota 3 do v72 (1883) diz que as três
   notas entre parênteses são do Venerável: os parênteses do texto ficam.
7. **Notas que explicam uma palavra do texto ou o próprio texto:** v70 nota
   10 («Mourut.»), v75 nota 15 («Aller dans les fêtes.»), como no ciclo 6
   (ponto 5); v73 nota 14 (a nota marginal apagada) e v74 nota 13 (a segunda
   parte do sermão, que os editores não reproduzem) se traduzem inteiras.
8. **Notas com «Ibid.»** que seguem uma referência bíblica (v70 notas 6 e
   8; v72 nota 9; v76 notas 3 e 7): a referência se normaliza como no v65
   nota 10 («Ibid. III, 18» → «Ibid. 3,18»). Duas têm forma estranha e
   ficam como a edição dá, cada uma com a sua pergunta G: v70 nota 21
   («Ibid, 31. II, 9.») e v74 nota 6 («Ibid. XV.»), que segue uma nota de
   comentário com «II REG. XXIV» no meio.

### Ciclo 8 (concluído) — lote de sete sermões, v79 a v85 (fluxo novo)

**Autorizado pelo responsável em 2026-12-22** («Aprovar ciclo 8», em
resposta à pergunta «O senhor aprova o lote v69 a v78 e autoriza o ciclo 8
(v79 a v85)?»). Comece pelo v79.

**Situação (2026-12-23):** entregue pelo tradutor, revisado e fechado: os
sete estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v79 a v85)», no
fim deste arquivo, com as lições para o ciclo 9. Com o v85 fecham os 22
sermões do tomo 4. Faltam v01 a v04 e os dois textos de abertura da edição
de 1893; o ciclo 9 depende da autorização do responsável.

**Como nos ciclos 4 a 7** (instruções, seções 1, 2, 9 e 11): você traduz os
sete, sermão por sermão, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os sermões. Você não responde à revisão.

- **Tarefa no registro editorial:** 2-17, registrada pelo revisor.
- **Entregas:** para cada sermão, as mesmas dos ciclos 4 a 7 (rascunho,
  especificação, seção do diário com as partes A a H), com um commit por
  sermão; `medir-rascunho` sem erro e sem aviso de fórmula, `verificar-espec`
  e `verificar-diario` em 0, testes com `fail 0`.
- **Fim do lote:** commit «Vianney 2-17 (oficina): lote v79 a v85 entregue
  para revisão», push, e pare (instruções, seção 11.8).

**Os sete sermões** (fim do tomo 4: o último sermão revisto pela edição de
1883 e os seis inéditos de 1893; dados contados nos arquivos: palavras dos
parágrafos e das notas; parênteses dos parágrafos):

| Sermão | Título | Palavras | § | Notas | «mon ami» | Parênteses |
|---|---|---|---|---|---|---|
| v79 | Sermão sobre a Extrema-Unção | 5.929 | 29 | 14 (12 de 1893, 2 de 1883) | 2 | 7 |
| v80 | Sermões inéditos — Sermão sobre o Exame de Consciência | 7.382 | 34 | 16 (1893) | 0 | 0 |
| v81 | Sermão sobre as Qualidades da Confissão | 6.347 | 22 | 10 (1893) | 4 | 0 |
| v82 | Sermão sobre o Pecado Mortal | 6.526 | 20 | 22 (1893) | 2 | 0 |
| v83 | Sermão sobre a Comunhão Indigna | 6.892 | 16 | 14 (1893) | 9 | 0 |
| v84 | Sermão sobre os Deveres dos Pais | 8.220 | 24 | 14 (1893) | 6 | 0 |
| v85 | Sermão sobre as Indulgências (incompleto) | 3.548 | 15 | 20 (1893) | 0 | 0 |

**Lições do ciclo 7:** leia antes de começar as «Lições para o lote
seguinte», na revisão do lote v69 a v78, no fim deste arquivo. Valem para os
sete, com as dos ciclos 4 a 6. As que mais pesaram:

1. **A apóstrofe a um só ouvinte abre o «tu»**, não só o «mon ami»: também
   «ma sœur», «mon frère», «mon enfant», «pauvre âme», «jeune fille», «ma
   fille», «mon fils». O «vous» do francês depois da apóstrofe vira «tu», até
   o «M.F.», um plural ou um imperativo ao auditório, ou até o fim da fala.
   Escapou oito vezes no ciclo 7. Este lote tem muitas: no corpo, v84 tem
   dez «mon enfant», dois «ma fille» e oito «mon fils»; v83, nove «mon ami»
   e cinco «mon fils»; v81, quatro «mon ami» e quatro «pauvre âme».
   Confira cada uma: se o «mon fils» é de um pai num relato, é fala entre
   personagens, também em «tu».
2. **«empressement» é «empenho»**, nunca «pressa» (v79 duas vezes, v84).
3. **«talvez» antes do verbo pede o subjuntivo** (R-v49-03). «peut-être»
   aparece doze vezes no v81 e dez no v84.
4. **«seul» e «só»** (R-v63-03): o «só» vai antes do artigo, do possessivo,
   do demonstrativo ou do nome.
5. **«en vous-mêmes» é «em vós mesmos»**, nunca «entre vós» (v81).
6. **Tratamento:** o fiel ao padre, «o senhor» (R-v28-01); o «mon père» do
   leigo ao padre, «meu padre»; «l’abbé» diante do nome, «o padre» (v77
   G-07); «M. le curé», «o senhor pároco» (v79).

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Os seis inéditos (v80 a v85).** Não estão na edição de 1883: o francês
   foi conferido só com a transcrição (decisão V1). No cabeçalho de
   metadados, copie de `portugues/v14.txt` (ou `v17.txt`) a linha
   `@original` e a linha `@ressalva`, palavra por palavra, trocando só o
   número do sermão; o resto segue o modelo de sempre (seção 5). Os seis
   não têm parênteses nem notas de 1883. O que parece erro da transcrição e
   se lê pelo sentido vai em «Erros da edição lidos pelo sentido», como no
   v14 e no v17. O v79 é o último sermão revisto pela edição de 1883, com o
   `@original` de sempre.
2. **Cabeçalhos.** Uma linha portuguesa por linha francesa, em maiúsculas
   como a edição:
   - v79: «SERMÃO» e «SOBRE A EXTREMA-UNÇÃO»;
   - v80: «SERMÕES INÉDITOS[^1]», «SERMÃO» e «SOBRE O EXAME DE CONSCIÊNCIA»;
   - v81: «SERMÃO» e «SOBRE AS QUALIDADES DA CONFISSÃO»;
   - v82: «SERMÃO» e «SOBRE O PECADO MORTAL»;
   - v83: «SERMÃO» e «SOBRE A COMUNHÃO INDIGNA»;
   - v84: «SERMÃO» e «SOBRE OS DEVERES DOS PAIS»;
   - v85: «SERMÃO» e «SOBRE AS INDULGÊNCIAS[^1]».

   A chamada de nota fica no cabeçalho, na mesma linha, como no v14 («Sobre
   a Penitência[^1]») e no v17.
3. **Epígrafes.** O latim fica letra por letra; a linha portuguesa traduz a
   linha francesa, com o tratamento que ela dá (ponto 2 do ciclo 7); os
   salmos com a numeração da edição (Vulgata):
   - v79, «(Ps. XL, 4.)» → «(Sl 40,4)»; «vous avez, ô Dieu, changé» é
     oração a Deus, em «vós»;
   - v80, «ascondit» e o hífen de «conse-quetur» ficam como estão: a
     decisão V19 da Etapa 1 os manteve e registrou. Registre em «O que ficou
     como a edição dá». «(Prov. XXVIII, 13.)» → «(Pr 28,13)»;
   - v81, «(S. Luc, XV, 18.)» → «(Lc 15,18)»; «Mon père, j’ai péché contre
     le ciel et contre vous» em «vós», como a linha francesa dá, como no v39;
   - v82, «Vœ» fica (V19); «(Lament. V, 16.)» → «(Lm 5,16)»;
   - v83, «(Ez. XVIII, 6.)» → «(Ez 18,6)», como a edição dá. O texto citado
     é o de Ez 18,4 e 18,20, o que não foi conferido num texto bíblico:
     registre em «O que ficou como a edição dá»;
   - v84, «(Eph., VI, 6.)» → «(Ef 6,6)», como a edição dá. O texto citado é
     o de Ef 6,4, o que também não foi conferido; «correctione» fica letra
     por letra;
   - v85 não tem epígrafe: o bloco não existe no francês e não existe no
     português.
4. **Notas do editor no cabeçalho** (1893), traduzidas inteiras:
   - v80 nota 1: os dois sermões inéditos do tomo 1 vão com os títulos já
     traduzidos, «Sobre a Penitência» (v14) e «Sobre a esmola» (v17);
   - v85 nota 1: «Sur la Satisfaction, t. Ier, et Sur les Indulgences,
     ibid.» → «Sobre a Satisfação, t. I, e Sobre as Indulgências, ibid.»
     (v04 e v16, ambos do tomo 1).
5. **Notas que remetem a outro sermão ou a outro tomo** (1893): v83 nota 3
   («Trait déjà rapporté au t. II.»), nota 7 e nota 14 («le Sermon Sur les
   Péchés cachés en confession, t.II»). Traduza; o sermão citado vai com o
   título traduzido do v44, «Sobre os pecados escondidos na confissão», e o
   «t.II» fica como a edição dá. «Trait» → «Traço», como no v72 e no v77.
6. **Notas que explicam uma palavra do texto:** v79 nota 3 (1883,
   «Épargné, évité.»), v80 notas 6, 13 e 14, v81 nota 2, v82 nota 5
   («Dothan.»), v83 nota 12, v84 notas 4, 7, 8, 10 e 12, v85 notas 5, 10 e
   18. Traduza a nota e deixe o texto ao pé da letra, como no ciclo 7 (v70
   nota 10, v75 nota 15).
7. **Notas longas do editor ou do Santo**, traduzidas inteiras: v79 notas
   11 e 13 (com o latim do Ritual entre aspas, que fica), v79 nota 12
   (1883); v82 notas 4 e 6, que corrigem o relato do Santo; v83 notas 1, 4
   e 6; v84 nota 9; v85 notas 2, 8 e 20. A assinatura «(Note du Saint)»
   (v80 notas 15 e 16, v81 nota 10, v84 nota 13) → «(Nota do Santo)», com o
   ponto onde a edição o põe, como no v27 e no v64.
8. **Notas de Ribadeneira.** v82 nota 21, «RIBADENARIA, à la fête de ces
   saints.», é só de nome e ocasião: fica em francês, com a grafia da
   edição, como as de nome e data (ponto 5 do ciclo 5). v84 nota 11, «Saint
   Jean l’Evangéliste. RIBADENERIA, au 27 décembre.»: a frase se traduz e a
   referência fica, como no v63 nota 12 e no v68 nota 11.
9. **v85: o tratado de Collomb.** «Voir le Traité des Indulgences de M.
   l’Abbé Collomb.» (nota 4): o título da obra fica como a edição dá, e
   «M. l’Abbé Collomb» → «o padre Collomb» (v77 G-07); nas notas 6, 7, 17
   e 19, «M. Collomb» é o mesmo autor e vai «o padre Collomb». O sermão é
   incompleto (nota 1) e acaba como a edição o deixa.
10. **Referências nas notas.** Normalizam-se no padrão brasileiro, com
    «Ibid.» como no v65 nota 10, e o latim das notas fica letra por letra.
    Uma tem forma estranha e fica como a edição dá, com a sua pergunta G:
    v80 nota 2 («II Reg. XI, X 1.»).

### Ciclo 9 (concluído) — lote de seis textos: v01 a v04 e os dois textos de abertura da edição de 1893 (fluxo novo)

**Autorizado pelo responsável em 2026-12-23** («Aprovar ciclo 9», em
resposta à pergunta «O senhor aprova o lote v79 a v85 e autoriza o ciclo 9
(v01 a v04 e os dois textos de abertura)?»). Comece pelo v01 e traduza os
quatro sermões na ordem; depois o prefácio (`v00-prefacio-1893`) e, por
último, as aprovações (`v00-aprovacoes-1893`). Na edição os textos de
abertura vêm antes, mas os sermões seguem o método de sempre e os textos de
abertura pedem os pontos 6 a 10 abaixo.

**Situação (2026-12-23):** entregue pelo tradutor, revisado e fechado: os
seis estão em `portugues/`, com a conferência em `revisao-traducao/` e a
entrada no diário oficial. A revisão está em «Revisão (lote v01 a v04 e
textos de abertura)», no fim deste arquivo, com as lições do lote. Com este
lote, a tradução está completa: os 85 sermões e os dois textos de abertura
da edição de 1893. Não há próximo lote; a integração ao site (2-02) e a
distribuição no calendário (Etapa 3) dependem da autorização do
responsável. No v04 §22, o «!OO jours» do texto francês foi corrigido para
«100 jours», a leitura da imagem de 1883, com a autorização do responsável
(«Corrigir para 100», 2026-12-23; tarefa 2-19).
Aprovado pelo responsável em 2026-12-23 («Aprovar ciclo 9»), junto com a
correção do francês de v04.

**Como nos ciclos 4 a 8** (instruções, seções 1, 2, 9 e 11): você traduz os
seis, um por um, cada um com commit e push, e para no fim do lote. O
revisor decide as perguntas G, aplica as correções, anota as lições e fecha
os textos. Você não responde à revisão.

- **Tarefa no registro editorial:** 2-18, registrada pelo revisor.
- **Entregas:** para cada texto, as mesmas dos ciclos 4 a 8 (rascunho,
  especificação, seção do diário com as partes A a H), com um commit por
  texto; `medir-rascunho` sem erro e sem aviso de fórmula, `verificar-espec`
  e `verificar-diario` em 0, testes com `fail 0`. Os dois textos de
  abertura usam as mesmas ferramentas, com o código do arquivo no lugar do
  número: `medir-rascunho v00-prefacio-1893`, e assim por diante.
- **Fim do lote:** commit «Vianney 2-18 (oficina): lote v01 a v04 e textos
  de abertura entregue para revisão», push, e pare (instruções, seção 11.8).

**Os seis textos** (dados contados nos arquivos: palavras dos parágrafos e
das notas; apóstrofes a um só ouvinte, contadas só onde são vocativo, e
parênteses, nos parágrafos):

| Texto | Título | Palavras | § | Notas | Apóstrofes | Parênteses |
|---|---|---|---|---|---|---|
| v01 | Primeiro domingo do Advento, «Sobre o Juízo final» | 6.878 | 26 | 3 (1883) | «mon ami» 1, «mon cher ami» 1 | 17 |
| v02 | Primeiro domingo do Advento, segundo sermão, «Sobre as verdades eternas» | 7.153 | 28 | 1 (1893) | «pauvre âme» 3 | 0 |
| v03 | Segundo domingo do Advento, «Sobre o respeito humano» | 5.923 | 25 | 1 (1893) | «mon ami» 15 | 9 |
| v04 | Quarto domingo do Advento, «Sobre a Satisfação» | 7.263 | 24 | 7 (5 de 1883, 2 de 1893) | 0 | 6 |
| v00-prefacio-1893 | Prefácio da edição de 1893 | 900 | 11 | 2 (do editor) | 0 | 1 |
| v00-aprovacoes-1893 | Imprimatur, aprovações e cartas episcopais | 2.532 | 86 | 0 | 0 (cartas: ponto 9) | 1 |

**Lições do ciclo 8:** leia antes de começar as «Lições para o lote
seguinte», na revisão do lote v79 a v85, no fim deste arquivo. Valem para
os seis, com as dos ciclos 4 a 7. As que mais pesaram:

1. **A pergunta positiva que a edição fecha com «!» ou com ponto nega**
   (R-v55-19): ponha o «não» ou guarde a pergunta com o futuro de
   conjectura («Será mesmo possível…»). Escapou seis vezes no ciclo 8.
2. **«plutôt que de» + infinitivo é «em vez de»** (R-v43-09); com «sofrer
   antes», o segundo termo é «do que».
3. **«il ne faut pas» de proibição é «não se deve»** (R-v42-10).
4. **Tratamento:** a apóstrofe a um só ouvinte abre o «tu» até o «M.F.»,
   um plural ou o fim da fala (R-v27-01); os incisos do pregador ao
   auditório ficam em «vós» dentro do diálogo em «tu» (v83 §15). Este lote
   tem muitas: v03, quinze «mon ami»; v02, três «pauvre âme».
5. **Palavras que não são português** («entreprender», «afazeres» por
   «affaires») e **formas que têm precedente**: verifique com grep antes de
   escrever «sem precedente» (lição 6 do ciclo 8).
6. **Os sinais da edição não se trocam**, e o «du moins» não se perde.

**Pontos que pedem atenção (conferidos nos arquivos):**

1. **Os quatro sermões do Advento (v01 a v04)** são do tomo 1 (ordem 1 a
   4) e foram revistos pela edição de 1883: `@original` de sempre, «(texto
   francês revisto pela edição de 1883)», como no `portugues/v05.txt`. Os
   parênteses de 1883 (v01 dezessete, v03 nove, v04 seis) ficam nos dois
   lados, bloco por bloco (6.5).
2. **Cabeçalhos.** Uma linha portuguesa por linha francesa, com a caixa da
   edição:
   - v01: «PRIMEIRO DOMINGO DO ADVENTO» e «Sobre o Juízo final»;
   - v02: «PRIMEIRO DOMINGO DO ADVENTO», «(Segundo Sermão)» e «Sobre as
     verdades eternas», como o v06 («(Segundo Sermão)[^1]»);
   - v03: «SEGUNDO DOMINGO DO ADVENTO» e «Sobre o respeito humano»;
   - v04: «QUARTO DOMINGO DO ADVENTO» e «Sobre a Satisfação», o título já
     citado na nota 1 do v85.
3. **Epígrafes.** O latim fica letra por letra; a linha portuguesa traduz a
   linha francesa:
   - v01 tem quatro linhas: o latim, duas linhas francesas (a segunda
     continua a primeira) e a referência. Traduza cada linha francesa na
     sua linha. O francês diz «le Fils de Dieu» onde o latim diz «Filium
     hominis»: traduza o francês, «o Filho de Deus», e registre em «O que
     ficou como a edição dá». «(S. Luc, XXI, 27.)» → «(Lc 21,27)»;
   - v02: «(Eccli., VII, 40.)» → «(Eclo 7,40)»;
   - v03 tem duas linhas: o latim e a linha francesa com a referência no
     fim, na mesma linha, como a edição: «… escândalo. (Mt 11,6)».
     «scandatizatus» fica letra por letra (a primeira linha não muda); não
     há registro dessa grafia na Etapa 1: registre em «O que ficou como a
     edição dá»;
   - v04: a linha francesa não tem ponto final e fica sem ele, como a
     edição; «(S. Luc, III, 8.)» → «(Lc 3,8)».
4. **Notas dos sermões**, traduzidas inteiras; o latim das notas fica letra
   por letra:
   - v01 notas 1 a 3 (1883), do editor, com citações entre aspas;
     «Jonas, c. II, v. 6.» → «Jn 2,6.»;
   - v02 nota 1 (1893): «L’Échelle sainte, cinquième degré.»: o título da
     obra fica como a edição dá, como «Vie des Pères du désert» (v79 nota 6)
     e «Traité des Indulgences» (v85 nota 4), e o resto se traduz;
   - v03 nota 1 (1893): «Conf. lib. II, c. II, 7.» fica como a edição dá,
     como as outras remissões às Confissões nos sermões fechados;
   - v04 notas 1, 2, 3, 6 e 7 (1883): a nota 3 explica a palavra «jeûne»
     do texto (traduza a nota e deixe o texto ao pé da letra, ponto 6 do
     ciclo 8); as notas 6 e 7, sobre as ladainhas e as suas indulgências,
     com os nomes das ladainhas em português. Notas 4 e 5 (1893):
     «Dan. IV, 24.» → «Dn 4,24.» e «Luc. VII, 47.» → «Lc 7,47.».
5. **Tratamento nos sermões:** v03 tem quinze «mon ami», todos vocativos;
   confira cada um, com o começo e o fim do trecho em «tu». No v01, «Mon
   ami» e «mon cher ami» (este na fala de uma personagem a outra, «lui
   disait-il») também abrem o «tu»; as duas «jeune fille» do v01 não são
   vocativo. No v02, três das cinco «pauvre âme» são vocativo.
6. **Os dois textos de abertura: cabeçalho de metadados.** Não são
   sermões: o francês não tem `@tomo` nem `@ordem-no-tomo`, e o português
   também não tem. As ferramentas e os testes valem para qualquer arquivo
   de `portugues/` e exigem `@sermao` com o código do arquivo. Use, para o
   prefácio (para as aprovações, troque o código e a descrição):

   ```
   @sermao v00-prefacio-1893
   @lingua pt-BR
   @original frances/v00-prefacio-1893.txt (prefácio da edição de 1893: texto francês da transcrição, sem revisão pela edição de 1883)
   @traducao tradução do projeto Santa Homilia, feita do francês (Etapa 2, tarefa 2-18, AAAA-MM-DD); critérios em TRADUCAO.md; escolhas em DIARIO-DA-TRADUCAO.md
   @conferencia segunda leitura com o francês, parágrafo a parágrafo, e verificação automática: revisao-traducao/v00-prefacio-1893.json
   @ressalva Texto da edição de 1893, conferido só com a transcrição. Se aparecer uma digitalização da edição de 1893, conferir o francês e, se ele mudar, refazer a conferência desta tradução.
   ```

   Em `AAAA-MM-DD`, a data do dia. Para as aprovações, a descrição do
   `@original` é «imprimatur,
   aprovações e cartas episcopais da edição de 1893». As notas do prefácio
   são `@nota 1` e `@nota 2`, sem a origem: o português repete as chaves do
   francês. A seção do diário começa com `## v00-prefacio-1893 — ` (e
   `## v00-aprovacoes-1893 — `).
7. **O prefácio.** O editor fala na 1ª pessoa do plural. «le Saint Curé
   d’Ars» → «o Santo Cura d’Ars» (a verificação das fórmulas não pede
   «pároco» em «curé d’Ars»); sem «d’Ars», «le saint Curé» → «o santo
   Pároco», porque aí a fórmula «curé» → «pároco» vale (prefácio §8; nas
   cartas, também); «le Saint» → «o Santo»; «serviteur de Dieu»
   → «servo de Deus». «M.» ou «Monsieur» diante do nome de um padre →
   «o padre», como «M. Collomb» → «o padre Collomb» (v85): «M. Vianney» →
   «o padre Vianney»; «feu Monsieur Dubois, curé de Fareins» → «o falecido
   padre Dubois, pároco de Fareins». «le R. P. Monnin» → «o R. P. Monnin»,
   como «o R. P. Bouix» num sermão fechado. As citações de Monnin (§4) e
   da Escritura (§10) ficam entre aspas, sem referência, como a edição. A
   nota 1 tem o latim do processo, letra por letra, e «1er procès : Tém.»
   se traduz com abreviatura portuguesa; a nota 2 se traduz inteira. No
   §11, a data: «34ème anniversaire» → «34º aniversário».
8. **As aprovações: estrutura.** São 86 parágrafos curtos: títulos, lugares
   e datas, vocativos, o corpo das cartas e as assinaturas, cada um no seu
   bloco, como a edição. O cabeçalho tem quatro linhas: «IMPRIMATUR.» e
   «Lugduni, die 8 septembris 1893.» ficam em latim, letra por letra; «J.
   DÉCHELETTE,» fica; «VIC. GÉN.» → «VIG. GER.». Os títulos em maiúsculas,
   como a edição («APPROBATION» → «APROVAÇÃO»; «LETTRES ÉPISCOPALES.» →
   «CARTAS EPISCOPAIS.»). As datas na forma portuguesa: «Lyon, le 26
   septembre 1893.» → «Lyon, 26 de setembro de 1893.»; «le 1er décembre» →
   «1º de dezembro». O que a transcrição traz errado e se lê pelo sentido
   («ARCHEVÉCHÉ» por «ARCHEVÊCHÉ», «Gard. GUIBERT» por «Card. GUIBERT») vai
   em «Erros da edição lidos pelo sentido».
9. **As aprovações: tratamento.** Decisão do revisor para este lote: nas
   cartas, o «vous» do autor ao destinatário é «vós», o tratamento de
   cortesia da correspondência formal, também depois de «Mon cher ami» e
   de «Cher confrère». A carta não é fala de relato, e a regra da
   apóstrofe (R-v27-01) não se aplica. Os vocativos, com a caixa da edição:
   «Monsieur et cher Archiprêtre» → «Senhor e caro Arcipreste»; «Monsieur
   l’Archiprêtre» → «Senhor Arcipreste»; «Monsieur le Curé» → «Senhor
   Pároco»; «Monsieur l’Abbé» → «Senhor Padre»; «Mon cher ami» → «Meu caro
   amigo»; «Cher confrère» → «Caro confrade»; «Messieurs et bien chers
   Confrères» → «Senhores e muito caros Confrades». «Monseigneur», dito do
   bispo sem nome (§84), → «o senhor Bispo», como no v16.
10. **As aprovações: nomes, cargos e lugares.** Os nomes das pessoas e as
    assinaturas ficam como a edição os imprime, com os prenomes em francês
    e os sobrenomes em maiúsculas («PIERRE,», «BENOIT-MARIE,», «L.
    GUIOL.»). Os cargos se traduzem, com a abreviatura portuguesa quando a
    edição abrevia: «Arch. de Lyon et de Vienne.» → «Arceb. de Lyon e de
    Vienne.»; «Archevêque» → «Arcebispo»; «Évêque» → «Bispo»; «S. Ém. le
    cardinal» → «S. Em.ª o cardeal»; «Mgr» → «Mons.», como «Mons. Bougaud»
    e «Mons. de Ségur» nas notas fechadas; «M. ICARD» e «Monsieur le
    chanoine TOCCANIER» seguem o ponto 7 («o padre ICARD», «o senhor
    cônego TOCCANIER»). Lugares: a forma portuguesa quando já está nos
    sermões fechados («Genebra», «Friburgo»); os outros como a edição
    («Lyon», «Reims», «Nîmes», «Montpellier», «Lausanne», «Vienne»). «en
    N.-S.» → «em N. S.»; «en Notre-Seigneur» → «em Nosso Senhor». Nos
    parágrafos de uma ou duas linhas, os avisos de razão e de frases são
    esperados: examine cada um, como sempre. O que não estiver aqui vai
    para as perguntas G.

## Revisões

Uma seção por entrega, da mais antiga para a mais nova.

### Revisão 1 (v27) — 2026-12-21

**Veredito: DEVOLVIDO.**

**Juízo geral.** O revisor leu a tradução inteira ao lado do francês. Ela é
fiel e completa: nenhuma frase foi omitida e o tom do púlpito ficou. O método
foi seguido no essencial:

- as 23 palavras supridas por 1883 estão no lugar certo;
- os erros da edição foram lidos pelo sentido;
- «tourner contre» → «voltar-se para», como em v26;
- o «tu» do relato de Santa Felicidade está correto;
- a pontuação de 1883 foi conservada;
- os avisos foram explicados pelas interjeições.

As medidas estão limpas: `medir-rascunho` dá 0 erros,
`verificar-espec` dá 0 problemas e os testes passam.

O texto pede só três correções (R-v27-01 a R-v27-03). O que impede a
aprovação é a **documentação**. O diário cita, em 40 lugares, trechos que não
estão nos textos (R-v27-04). Em alguns casos a justificativa se apoia
justamente na citação errada. Além disso, a especificação não traz todas as
mudanças, e um dos exames de aviso explica uma diferença com uma causa que
não existe. A regra 2 da seção 3 («Não invente») vale também para as
citações.

#### Texto

**R-v27-01 | §4 | tratamento (responde a G-01).**

- **Antes:** «– Infeliz, terás bastante tempo de te arrepender!...» e «vai,
  infeliz, sois ingratos; o bom Deus vos espera diante do seu tribunal».
- **Depois:** «– Infelizes, tereis bastante tempo de vos arrepender!...» e
  «ide, infelizes, sois ingratos; o bom Deus vos espera diante do seu
  tribunal».
- **Motivo:** o «tu» depende de uma marca de singular no francês (instruções,
  seção 6.2).
  - «– Malheureux, vous aurez bien le temps de vous repentir !...» responde à
    objeção dos fiéis («– Mais, me direz-vous, c’est la compagnie.»), depois
    de «M.F.» e de verbos no plural. «Malheureux» serve aos dois números, e
    nada ali é singular. Fica «vós».
  - O «tu» começa em «Eh ! quoi, mon ami, vous craignez le monde» e vai até
    «à la vue d’une foule immense de monde ;».
  - Em «allez, malheureux, vous êtes ingrats ;» o plural «ingrats» marca a
    volta aos fiéis. Por isso a frase inteira vai para «vós», imperativo
    incluído. A edição não mistura os números; a mistura «vai… sois» era da
    tradução.
- **Ficam como estão:**
  - «Vai, miserável, vai comer a tua carne», porque «misérable» é singular;
  - o plural de «sois bem tão belas relíquias», pela regra do plural na frase
    em «vós».
- **Precedente citado em §4-07:** «Vai, infeliz» (v18) não serve. Ali o
  francês já está em «tu» («Va, malheureux, lui dit le prophète Amos»).
  Retire-o.

**R-v27-02 | §5 | regência.**

- **Antes:** «contenta-se com esse pouco, se o fazemos bem e de bom coração:
  isto é, do jejum e das outras boas obras que pudermos (fazer)».
- **Depois:** «… isto é, com o jejum e com as outras boas obras que pudermos
  (fazer)».
- **Motivo:** o «isto é» retoma o complemento de «contenta-se com»; o francês
  repete «de» porque o verbo pede «de».

**R-v27-03 | §4 | colocação do pronome.**

- **Antes:** «Se Adão, meus irmãos, perdeu-se comendo do fruto proibido».
- **Depois:** «Se Adão, meus irmãos, se perdeu comendo do fruto proibido».
- **Motivo:** a conjunção «se» atrai o pronome, mesmo com o vocativo no meio.
- **Releia o rascunho inteiro** procurando ênclise depois de palavra que atrai
  o pronome: «não», «que», «se», «quando», «já», «nunca», «só», «como»,
  «onde». Registre no log cada caso encontrado, ou que não encontrou nenhum.

#### Documentação

**R-v27-04 | log B | citações não literais.**

- **O problema:** `verificar-diario v27` (comando novo da ferramenta, descrito
  na seção 7 das instruções) acusa **40** citações que não estão nos textos.
  - **20** diferem só pelo apóstrofo: os textos usam ’, o log usa '.
  - **As outras 20** citam palavras que a edição ou o rascunho não têm.
- **Exemplos:**
  - **§4-12:** o log cita «vous êtes bien de belles reliques» e explica o
    plural por ele. A edição diz «vous êtes bien tant une belle relique». O
    plural português continua certo, mas pela regra do plural na frase em
    «vós» (seção 6.2), não por um plural que o francês não tem.
  - **§9-05:** o log cita «assisteriez-vous» e diz que não há vírgula. A
    edição diz «Avec quelle piété, M.F., et avec quel respect, vous y
    assisteriez ?», com vírgula. A vírgula saiu em «Com que piedade, meus
    irmãos, e com que respeito assistiríeis a ela?». Registre a saída como
    escolha de pontuação: é a vírgula entre o adjunto e o verbo.
  - **§5-06:** «de trois mois en trois mois». A edição diz «c’est-à-dire, tous
    les trois mois».
  - **§9-01:** «En second lieu». A edição diz «II. – En deuxième lieu».
  - **§10-05:** o log cita o português «seguros». O rascunho diz «estamos
    certos de nos extraviar».
  - **§11-02:** a citação corta «que fazemos». O rascunho diz «Ai, que
    desprezo Jesus Cristo não recebe nas procissões que fazemos?».
  - **Cabeçalho, cab-04:** «Processions» e «Procissões» não estão nos textos,
    que trazem «PROCESSIONS» e «PROCISSÕES».
- **O que fazer:**
  - Corrija cada uma das 40 citações, copiando o trecho do arquivo.
  - Onde a citação errada sustentava a justificativa, refaça a justificativa.
  - `verificar-diario v27` tem de dar 0.
- **Exceção à regra de só acrescentar** (cabeçalho do diário), autorizada aqui
  pelo revisor e só para estas citações: as linhas do log B são corrigidas no
  lugar, porque `verificar-diario` lê o log B. Para não perder o histórico, a
  seção «Resposta à revisão 1» traz a lista de cada linha corrigida, com a
  citação antiga e a nova.

**R-v27-05 | log B | categoria «erro da edição».**

- **Reserve a categoria** para os erros de impressão lidos pelo sentido:
  - «II» (§1);
  - «a passée» e «surs» (§10);
  - «Tel» (§10);
  - «jeunes» (§15);
  - «mentent» (§17);
  - «celte» (§18).
- **Passe para «como a edição dá»** o que é da edição e ficou como está:
  - a pergunta fechada com ponto (§1-02);
  - as orações justapostas com vírgula (§4-02);
  - o anacoluto «Regardez donc, votre modèle…» (§4-13);
  - a repetição de §5 (§5-04);
  - a frase longa de §9 (§9-07).

**R-v27-06 | especificação | mudanças da segunda leitura.**

- **O problema:** o log C registra cinco mudanças (C-01 a C-05), mas a
  especificação só tem as de §6 e §15.
- **O que fazer:**
  - Acrescente C-01, C-02 e C-03, com «antes» e «depois» literais. O «antes»
    não pode estar mais no texto.
  - Acrescente também, como mudanças da revisão 1, as de R-v27-01 a R-v27-03.
    Use o campo «motivo» para dizer de onde vieram.

**R-v27-07 | especificação e log D | exame do aviso de §18.**

- **Retire a frase** «o francês traz aspas de fechamento em linha própria, que
  a ferramenta conta como frases». Cada parágrafo é uma linha só, e nenhuma
  aspa conta como frase.
- **A diferença é de três frases (40/37):** «Eh bien ! M.F., voilà», «Hélas !
  M.F., que le bon Dieu» e «mais, hélas ! combien», juntados à frase
  seguinte. O resto do exame está certo.

**R-v27-08 | epígrafe (responde a G-18) e nota 1 | referência.**

- **«(2Rs 6,2)» está certo.** Corrija o log epi-03:
  - O precedente «Js 10.» (v10) não serve. O certo é a regra dos livros dos
    Reis nas «Escolhas gerais» do diário oficial e o caso de v07, nota 13:
    «II REG. XVIII.» → «2Rs 18.», «2Sm 18 nas Bíblias de hoje».
  - «Como em v26» não se confirma: em v26 o ponto está dentro do parêntese
    («(Saint Jean, XVI, 23.)»). O caso com o ponto fora é v09: «(S. Jean, II,
    2).».
- **Equivalência:** pela mesma regra, «2Rs 6,2» é «2Sm 6,2 nas Bíblias de
  hoje», e na nota 1 «1Rs 1-4» é «1Sm 1-4». A equivalência vem da regra já
  aprovada: muda só o nome do livro, não o capítulo nem o versículo. Escreva-a
  no log e na entrada (F), em lugar da limitação.
- **Retire de epi-02** o trecho «e o §15 de v27 não repete», que não diz nada.

**R-v27-09 | log A | plano do sermão.**

- **O problema:** o plano diz «II. (§9–§13)» e «III. (§11)».
- **O certo:**
  - I: §2–§8;
  - II: §9–§10;
  - III: §11–§13 (o «III.» abre o §11);
  - história das Rogações e de São Marcos: §14–§16;
  - exortação e exemplos: §17–§19.

**R-v27-10 | log F | rascunho da entrada do diário oficial.**

- **Reescreva o «Tratamento»** depois de R-v27-01. A frase «a mistura «sois
  ingratos» ficou como a edição dá» não é verdadeira.
- **Acrescente à «Pontuação»:**
  - a vírgula de §9 que saiu (R-v27-04);
  - a regência de §5 (R-v27-02).
- **Confira cada afirmação da entrada** contra os textos depois das
  correções. O revisor copia essa entrada para o diário oficial como estiver.

#### Respostas às perguntas (G)

- **G-01:** decidida em R-v27-01.
- **G-02:** aprovado «o senhor». Pelas «Escolhas gerais», «vós» a uma pessoa
  só fica para Deus, e a fala é de deferência.
- **G-03 a G-17:** aprovadas como estão. Em G-15, «vogues» fica: a nota 10
  define a palavra, e traduzi-la faria a nota definir outra coisa.
- **G-18:** decidida em R-v27-08.

#### Para a resposta

1. Siga a seção 9 das instruções: uma linha para cada item R-v27-01 a
   R-v27-10, com «APLICADO» ou «CONTESTADO».
2. Depois rode, e registre em H:
   - `medir-rascunho v27`;
   - `verificar-espec v27 …`;
   - `verificar-diario v27`;
   - os testes.
3. Faça commit e push. Pare.

### Revisão 2 (v27) — 2026-12-21

**Veredito: APROVADO PARA FECHAMENTO.**

- **Texto:** só mudaram as três correções pedidas (R-v27-01 a R-v27-03),
  conferidas no diff. A releitura das ênclises não achou outro caso.
- **Documentação:** os dez itens foram aplicados, cada um com o antes e o
  depois. As 40 citações foram corrigidas, com o histórico na resposta.
- **R-v27-06:** a mudança C-03 ficou fora da especificação, porque o texto
  anterior não foi guardado. O tradutor registrou a limitação em vez de
  reconstruir o texto, e isso está certo. A entrada do diário oficial diz
  o mesmo.
- **Verificações:**
  - `medir-rascunho`: 0 erros e 5 avisos examinados;
  - `verificar-espec`: 0 problemas;
  - `verificar-diario`: 0 citações fora dos textos;
  - testes: 601, 0 falhas.

**Fechamento (revisor, 2026-12-21):**

- `oficina/rascunhos/v27.txt` passou, sem mudança, para `portugues/v27.txt`.
- Conferência gravada em `revisao-traducao/v27.json` com
  `traducao.py registrar`: 8 mudanças, 38 dúvidas, 5 avisos e 10 notas.
- Entrada «## v27» no `DIARIO-DA-TRADUCAO.md`, feita a partir da seção F do
  diário de trabalho, adaptada ao formato do diário oficial.
- Registro editorial: tarefa 2-10 e v27 na lista dos traduzidos.
- `oficina/especificacoes/v27.json` e a seção «## v27» do diário de
  trabalho ficam como histórico.

### Revisão 1 (v28) — 2026-12-22

**Veredito: DEVOLVIDO.**

**Juízo geral.** O revisor leu a tradução inteira ao lado do francês. Ela é
fiel, completa e bem cuidada. A entrega já veio com as lições do ciclo 1
aplicadas:

- `medir-rascunho` dá 0 erros e 1 aviso (§9, explicado no exame);
- `verificar-espec` dá 0 problemas;
- `verificar-diario` dá 0 citações fora dos textos (no ciclo 1 eram 40);
- os testes passam (603, 0 falhas);
- os 18 «mon ami» estão em «tu», cada trecho com começo, fim e marca de
  singular;
- os 61 parênteses do texto estão nos dois lados, cada um com a sua linha no
  log;
- a epígrafe tem a quebra no lugar certo, e a nota 1 está inteira.

Nas frases em que o plural do francês devolve o «vós» (G-01 a G-03), o
tradutor seguiu a regra do ciclo 1, e está certo.

A devolução se deve a poucos pontos de texto:

- dois de tratamento;
- uma regra de pontuação generalizada além da conta, em parte por culpa do
  revisor;
- três de sentido;
- uma omissão;
- miúdos.

A documentação está boa. Só precisa acompanhar as correções.

#### Texto

**R-v28-01 | tratamento | o fiel que fala ao pregador usa «o senhor».**

- **Onde:**
  - **§11:** «Pois bem, pensas, dize o que é preciso fazer». A moça pede ao
    pregador: «dites ce qu’il faut faire».
  - **§15:** «dizeis em vós mesmos, nos dizeis que não é difícil ir ao céu».
    O auditório fala ao pregador: «vous nous dites».
- **Regra:** seção 6.2, «Deferência»: o leigo ao padre usa «o senhor».
  - Precedente v07: «se o senhor estivesse no meu lugar».
  - Precedente v06: «confesso ao senhor».
- **Correção:**
  - §11: «Pois bem, pensas, diga o que é preciso fazer»;
  - §15: «dizeis em vós mesmos, o senhor nos diz que não é difícil ir ao céu».
- **Releia as outras réplicas do interlocutor.** Registre se alguma outra se
  dirige ao pregador.

**R-v28-02 | pontuação | a vírgula depois do adjunto anteposto volta.**

- **O problema:** o log aplica uma regra que não existe: tirar a vírgula
  entre o adjunto anteposto e o verbo quando o sujeito francês some. A base
  citada é v27 §9 (R-v27-04).
- **A culpa é em parte do revisor.** Em R-v27-04 escrevi que aquela vírgula
  «é a vírgula entre o adjunto e o verbo», sem dizer que era caso único.
  - Lá era uma pergunta com dois adjuntos coordenados: «Com que piedade, meus
    irmãos, e com que respeito assistiríeis a ela?».
  - Aquela decisão fica, mas não vira regra.
- **A regra é a da seção 6.4:** segue-se 1883 sempre que o português admite
  a vírgula, e o português admite a vírgula depois do adjunto. Foi o que se
  fez nos sermões anteriores:
  - v20: «Neste mundo, podeis»;
  - v14: «Depois disso, deixou».
  - A seção 6.4 agora diz isso em «Ficam».
- **Devolva a vírgula:**
  - §3: «A esse relato lamentável sentir-vos-íeis» → «A esse relato
    lamentável, sentir-vos-íeis»;
  - §3: «Do fundo das chamas verão» → «Do fundo das chamas, verão»;
  - §6: «No céu não é assim» → «No céu, não é assim»;
  - §8: «sem terem cometido pecados dará forças» → «sem terem cometido
    pecados, dará forças»;
  - §8: «do mesmo modo não se deve duvidar» → «do mesmo modo, não se deve
    duvidar»;
  - §13: «no dia seguinte o choras» → «no dia seguinte, o choras»;
  - §18: «se neste momento Deus apresentasse» → «se neste momento, Deus
    apresentasse». Aqui o sujeito nem some.
- **Varra o rascunho** atrás de outras vírgulas de 1883 que saíram sem estar
  na lista «Saem» da seção 6.4.
  - Dois exemplos: §8 «si du moins, vous aviez» e §19 «pour quelques moments,
    que nous avons combattu».
  - Registre cada caso: vírgula devolvida, ou mantida fora com a regra de
    «Saem» que a tira.

**R-v28-03 | sentido | «il ne faudrait pas» proíbe.**

- **§10:** «il ne faudrait pas vous déchaîner contre lui» quer dizer «não
  deverias». O rascunho diz «não seria preciso te desencadear contra ele»,
  que quer dizer «não haveria necessidade».
- **Correção:** «seria preciso não te desencadeares contra ele». É a mesma
  construção do §9: «Seria preciso não te apegares tanto».
- **O outro caso do sermão está certo:** §8, «il ne faut pas douter» → «não
  se deve duvidar».

**R-v28-04 | sentido | «par son seul amour».**

- **§6:** «guidé (qu’il était) par son seul amour» quer dizer guiado só pelo
  seu amor. O rascunho, «pelo seu único amor», diz que Deus tem um único amor.
- **Correção:** «guiado (como estava) só pelo seu amor».

**R-v28-05 | omissão | «comme».**

- **§3:** o francês diz «ce qui sera comme autant de bourreaux qui les
  dévoreront pendant une éternité entière». O rascunho omite o «comme»: «o
  que será outros tantos carrascos que os devorarão durante uma eternidade
  inteira».
- **Correção:** «o que será como outros tantos carrascos que os devorarão
  durante uma eternidade inteira».
- A segunda ocorrência, no mesmo parágrafo, não tem «comme» e fica como está.

**R-v28-06 | sentido | «déranger».**

- **§12:** «les personnes qui ont commencé à vous déranger». Aqui
  «déranger» é tirar do bom caminho, levar à vida desregrada. É o sentido de
  «se déranger» no francês do século XIX, e o contexto confirma: bailes,
  tabernas e, logo depois, os que vivem na virtude.
- «perturbar-te» não diz isso.
- **Correção:** «amaldiçoas as pessoas que começaram a desencaminhar-te».

**R-v28-07 | vocabulário | «fâché» de arrependimento → «pesaroso».**

- **Precedentes:** quando «fâché» é pesar pelo que se fez, os sermões
  anteriores dizem «pesaroso».
  - v16: «esteja bem pesaroso de ter ofendido o bom Deus»;
  - v22: «quanto estáveis pesarosos de o ter ofendido».
- Em português do Brasil, «aborrecido» é tédio ou irritação.
- **Correção:**
  - §12: «Estou aborrecido de ter ido lá» → «Estou pesaroso de ter ido lá»;
  - §12: «bem longe de estar aborrecido» → «bem longe de estar pesaroso»;
  - §13: «bem longe de se aborrecer com isso» → «bem longe de ficar pesaroso
    com isso».
- **Fica:** o «desagradar-te-ia» do §9 («vous en fâcherait-il»). Ali é
  desagrado, não pesar.

**R-v28-08 | parênteses | o parêntese marca só a palavra suprida.**

- **§13, «não podemos (vê-las) (sem)»:** 1883 supriu só o «(les)»; o verbo
  «voir» é do texto.
  - Com a próclise, o parêntese fica só no pronome, como em v07: «vós (os)
    deveis tratar».
  - **Correção:** «não (as) podemos ver (sem) deixar correr».
- **§13, «tão felizes (nos) achamos»:** 1883 supriu o sujeito «(nous)», não
  o reflexivo.
  - É o que o rascunho já faz no §12, «(tu) te entregas», e no §18, «(tu) te
    enganas».
  - **Correção:** «tão felizes (nós) nos achamos».

**R-v28-09 | epígrafe | «faites éclater votre joie» (G-14).**

- «fazei rebentar» não é português natural, e «explodir» é moderno demais.
- **Precedente v21:** «il fait éclater la grandeur de sa puissance» ficou «ele
  faz brilhar a grandeza do seu poder».
- **Correção:** «Alegrai-vos, fazei brilhar a vossa alegria, porque uma
  grande recompensa vos está prometida». A quebra de linha fica onde está.

**R-v28-10 | miúdos.**

- **a) §1:** «nós lhe agradeceremos, esse caridoso Redentor». O aposto de um
  objeto indireto leva a preposição: «nós lhe agradeceremos, a esse caridoso
  Redentor».
- **b) §4:** «ela os transporta nas suas ondas».
  - O francês não tem objeto: «elle transporte dans ses flots».
  - O «os» de «os mergulha» basta ao sentido.
  - **Correção:** «ela transporta nas suas ondas, e os mergulha».
- **c) §12:** «Os prazeres que tomas pelo mundo».
  - No resto do sermão, «goûter» é «saborear»: no §6, no §7 e no próprio §12
    («de os ter saboreado»).
  - «saboreias» também guarda o jogo «goûtez / dégoûtent».
  - **Correção:** «Os prazeres que saboreias pelo mundo».
- **d) §14:** «o próprio Deus se faz honra de estar presente» é decalque.
  - **Correção:** «o próprio Deus se honra de estar ali presente». O «y»
    volta, como «ali».
- **e) §15:** «Não custou nada a São Vicente».
  - O francês repete o imperfeito da pergunta anterior: «N’en coûtait-il
    rien», como em «não custava nada a São Bartolomeu».
  - **Correção:** «Não custava nada a São Vicente».

#### Documentação

**R-v28-11 | o log e a especificação acompanham as correções.**

- **Especificação:** cada correção de R-v28-01 a R-v28-10 entra como mudança,
  com o «antes» copiado do rascunho atual (lição 2).
- **Linhas novas no log:** faltam linhas para trechos que agora mudam. Cada
  um ganha a sua linha, com as citações copiadas:
  - §3, «comme»;
  - §4, o «os»;
  - §10, «il ne faudrait pas»;
  - §12, «déranger»;
  - §15, «coûtait».
- **Linhas que citam a regra errada (R-v28-02):** §3-02, §3-11, §6-04, §8-04,
  §13-08, e as que a varredura achar.
  - Corrija-as no lugar, como na exceção autorizada em R-v27-04.
  - Deixe na resposta o texto antigo de cada linha.
- **Seção F:**
  - a «Pontuação» deixa de dizer que sai a vírgula entre o adjunto anteposto
    e o verbo;
  - o «Tratamento» inclui o «o senhor» do §11 e do §15.

#### Respostas às perguntas (G)

- **G-01 a G-03:** aprovadas. O plural do francês devolve o «vós»
  (R-v27-01).
- **G-04:** aprovada. É a vírgula entre sujeito e verbo da seção 6.4, e o
  mesmo vale para o §4 e o §5.
- **G-05:** aprovada: «já não pertencerá a si mesmo».
- **G-06:** aprovada. «cavalete» está em v22.
- **G-07:** aprovada. O «le» retoma «bonheur», que em português é
  «felicidade».
- **G-08 e G-09:** aprovadas.
- **G-10:** aprovada. A contração é inevitável, como em «à (outra)» (§5) e em
  «(no) ar» (§13).
- **G-11:** aprovada. O francês supre o verbo inteiro, e o parêntese
  português também.
- **G-12:** aprovada. A próclise com sujeito nominal é corrente no português
  do Brasil, e o mesmo parágrafo abre com «tudo no-lo prega».
- **G-13:** o erro foi do revisor. Não há latim no corpo; o ponto 5 da tarefa
  estava errado e ficou corrigido na seção do ciclo 2. A conta do ponto 2
  também estava errada: são 61 parênteses no texto; os 64 incluíam os 3 do
  cabeçalho de metadados.
- **G-14:** decidida em R-v28-09.
- **G-15:** aprovada.
  - «(S. Matth., V, 12.)» é Mt 5,12, e o versículo é o «Gaudete, et
    exultate…» da epígrafe.
  - O formato, sem ponto, é o das outras epígrafes, como «(Mt 10,22)» e «(Jo
    16,20)».

#### Para a resposta

1. Siga a seção 9 das instruções: uma linha para cada item R-v28-01 a
   R-v28-11, com «APLICADO» ou «CONTESTADO».
2. Depois rode e registre em H:
   - `medir-rascunho v28`;
   - `verificar-espec v28 …`;
   - `verificar-diario v28`;
   - os testes.
3. Faça commit e push. Pare.

### Revisão 2 (v28) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO.**

- **Texto:** as correções de R-v28-01 a R-v28-10 foram aplicadas como
  pedidas, conferidas palavra por palavra no diff.
- **Varredura das vírgulas (R-v28-02):** trouxe quatro casos a mais, cada um
  com a vírgula de 1883:
  - §8, «se, ao menos, tivésseis», que agora abre o inciso dos dois lados;
  - §10, «e depois, julga-te»;
  - §12, «eu que, a cada instante, me ponho»;
  - §19, «por alguns momentos, que combatemos».
- **Documentação:**
  - os onze itens estão respondidos com APLICADO e o antes e o depois;
  - há linhas novas no log para cada trecho que mudou;
  - as 24 linhas corrigidas no lugar têm o texto antigo guardado na
    resposta;
  - a parte F foi atualizada.
- **A entrada do diário oficial** foi escrita pelo revisor a partir da parte
  F. Ela corrige dois pontos que tinham ficado para trás: «(vê-las)», que
  virou «não (as) podemos ver», e a conta das mudanças.
- **Verificações:**
  - `medir-rascunho`: 0 erros e 1 aviso examinado (§9);
  - `verificar-espec`: 0 problemas;
  - `verificar-diario`: 0 citações fora dos textos;
  - testes: 605, 0 falhas, depois do fechamento.

**Fechamento (revisor, 2026-12-22):**

- `oficina/rascunhos/v28.txt` passou, sem mudança, para `portugues/v28.txt`.
- Conferência gravada em `revisao-traducao/v28.json` com
  `traducao.py registrar`: 39 mudanças, 26 dúvidas, 1 aviso e 1 nota.
- Entrada «## v28» no `DIARIO-DA-TRADUCAO.md`.
- Registro editorial: tarefa 2-11 e v28 na lista dos traduzidos.
- `oficina/especificacoes/v28.json` e a seção «## v28» do diário de
  trabalho ficam como histórico.

### Revisão 1 (lote v29 a v38) — 2026-12-22

**Veredito: DEVOLVIDO, os dez sermões.**

**Juízo geral.** O revisor leu os dez sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase omitida: os parágrafos de proporção de palavras baixa (v29
  §20 §21; v30 §22; v33 §7; v34 §5 §9 §11 §16 §17 §22 §27; v35 §14; v36 §10
  §14 §19 §25; v37 §3 §8 §9 §13 §23; v38 §3 §4 §5) foram relidos um a um;
- os parênteses de 1883 estão nos dois lados, bloco por bloco;
- as notas estão inteiras e no formato da seção 6.8;
- as verificações passam: `medir-rascunho` com 0 erros nos dez,
  `verificar-espec` e `verificar-diario` em 0 nos dez, 605 testes e 0
  falhas, um commit por sermão.

A devolução tem três causas que valem para o lote inteiro (R-L3-01 a
R-L3-03) e itens de cada sermão:

1. **Tratamento nas falas dos relatos.** Uma regra que não existe entrou no
   log e contradiz a seção 6.2.
2. **Fórmulas fixas da seção 6.3.** Ficaram de fora 96 «Hélas !», que
   saíram «Ai!», e 24 «Eh bien !», que saíram «Pois bem!», além de outros
   casos com precedente.
3. **Perguntas negativas que 1883 fecha com ponto.** Sem o «?», o português
   diz o contrário do pregador.

Os itens de cada sermão são de sentido, gramática e miúdos.

**Correção do revisor.** O ponto de atenção 2 do ciclo 3 dizia que o verso
rimado da epígrafe do v34 «volta em v45, v46 e v48». Está errado. Conferido
nas epígrafes de todos os arquivos de `frances/`:

- v45 e v46 têm «Diliges Dominum…» (Dt 6,5; Lc 10,27);
- v48 tem «Quorum remiseritis…»;
- o v34 é o único sermão com epígrafe sem referência bíblica.

A decisão de G-01 do v34 vale só para o v34. A correção ficou anotada também
no ponto 2, na seção do ciclo 3.

#### Itens gerais (valem para os dez)

**R-L3-01 | tratamento | o «vous» a uma só pessoa, dentro de um relato, é
«tu».**

- **O problema:** a linha v30-§5-04 do log diz que «no Brasil a narrativa
  dos sermões usa «vós» entre personagens». Essa regra não existe. A seção
  6.2 diz o contrário: «O «vous» dirigido a uma pessoa dentro de um relato:
  «tu». Vale para Cristo a alguém, um santo a alguém, um sacerdote a um
  penitente, Jó à mulher, e assim por diante (v14, v15, v25, v26).»
- **A lição 5 foi lida ao contrário** (v37 G-01; linhas v37-§5-08 e
  v37-§15-07). O próprio «mon ami» é a marca de singular. Em R-v27-01, o «tu»
  começa em «Eh ! quoi, mon ami, vous craignez». O que devolve o «vós» é
  «M.F.», um adjetivo no plural ou um imperativo ao auditório, não a falta
  de outra marca além do «mon ami».
- **Ficam como estão:**
  - Deus, Cristo, a Virgem e os santos na oração: «vós»;
  - os demônios no plural: «vós»;
  - a fala a várias pessoas: «vós»;
  - o leigo ao padre, o monge ao superior e o fiel ao pregador: «o senhor»
    (R-v28-01);
  - o camponês ao fidalgo (v30 §5): «o senhor», pela deferência.
- **Os casos** estão nos itens de cada sermão, marcados «(R-L3-01)». Releia
  também as outras falas dos relatos de cada sermão e registre as que achar.
- **Linhas do log que citam a regra errada:** v29-§13-03, v30-§5-04,
  v30-§16-02, v31-§11-02, v31-§12-02, v31-§13-01, v31-§16-03, v31-§18-02,
  v34-§4-03, v34-§18-05, v36-§12-09, v36-§15-05, v36-§19-02, v37-§5-08,
  v37-§10-10, v37-§12-03 (a parte de Safira) e v37-§15-07.
  - Corrija-as no lugar e guarde o texto antigo de cada uma na resposta,
    como em R-v28-11.
  - Linhas que estão certas e ficam: v36-§12-03 (o solitário fala a dois
    santos) e v37-§7-02 (o «tu» de «mon ami»).
- A seção 6.2 das instruções agora diz isso com todas as letras.

**R-L3-02 | fórmulas e vocabulário fixos (seção 6.3).**

- **«Hélas !» → «Ai,»** (no meio da frase, «ai,»). Os sermões aprovados
  têm 259 «Ai,», 43 «ai,» e nenhum «Ai!» ou «ai!». O lote tem 112
  «Hélas»: 16 saíram certos e 96 saíram «Ai!» ou «ai!»; a lista vai em cada
  sermão. A palavra seguinte fica em
  minúscula, salvo nome próprio ou «Senhor» («Ai, é», «Ai, Senhor», como nos
  aprovados).
- **«Eh bien !» → «Pois bem,»** (no meio da frase, «pois bem,»). Os
  aprovados têm 79 «Pois bem,» e 12 «pois bem,», e nenhum com «!». O lote tem
  24; a lista vai em cada sermão.
- **«Eh quoi !» → «Como,».** Está no diário oficial («“Eh quoi !” →
  “Como,”, como em v06, v07, v10 e v11»). Casos: v31 §5, v34 §22, v35 §1,
  v36 §7.
- **«gros péché» → «pecado grave»;** «gros péchés mortels» → «pecados
  mortais graves» (v23). Casos: v30 §5, v34 §9 e §11, v35 §13, §16 e §17.
- **«cabaret» → «taberna».** Casos: v36 §7 e §19, v37 §18.
- **«en grâce», «de grâce» → «por piedade»** (v11 e seguintes). Casos: v31
  §2, v36 §12, v37 §14.
- **«dans la (seule) vue de» → «com a (única) intenção de»** (v22) ou «em
  vista de» (v07, v09). «com a vista de» é galicismo. Casos: v33 §1, §2, §3
  e §13 (2); v36 §3 e §16. No v38 §18 e §20, «com a só intenção de» →
  «com a única intenção de», como no v22.
- **«un sou», «un sol» → «um tostão»** (v09; diário oficial). Casos: v37 §7
  e §21.
- **«curé» → «pároco»** (v06, v15, v19). Caso: v37 §2. O título «curé
  d’Ars» fica «cura d’Ars», forma corrente em português, como na nota do
  v30.
- **«Il est rapporté» → «Conta-se»;** «regret» → «pesar». Casos: v34 §24;
  v32 §3.
- A seção 6.3 das instruções agora traz «Eh quoi !», «en grâce», «dans la
  vue de», «sou» e «curé».

**R-L3-03 | sentido e pontuação | a pergunta negativa que 1883 fecha com
ponto.**

- **O problema:** «N’est-ce pas…», «Ne devons-nous pas…», «N’avez-vous
  pas…» fechados com ponto ou «!» são perguntas retóricas que afirmam. Em
  português, «Não podemos dizer…» sem «?» nega. A tradução ficou dizendo o
  contrário do pregador.
- **A regra já existe:** v10 §8, no diário oficial: «a tradução dá o sentido
  (…) e conserva o ponto de 1883». O «?» não entra; entra a frase
  afirmativa, com o ponto ou o «!» de 1883.
- **Duas formas, conforme o caso:**
  - a afirmação do sentido: «Podemos dizer…», «Devemos bem temer…»;
  - «Vede se não…», quando o próprio sermão usa essa fórmula para o exame
    de consciência (v34 §14 «Vede ainda se não destes»).
- **Os casos** estão nos itens de cada sermão, marcados «(R-L3-03)». Faça
  uma varredura no francês dos dez («N’est-ce pas», «Ne … pas» interrogativo)
  atrás de outros fechados com ponto ou «!», e registre cada um.
- Responde v36 G-13. A seção 6.4 das instruções agora diz isso em «Ficam».

**R-L3-04 | documentação.**

- **Especificação:** cada correção entra como mudança, com o «antes»
  copiado do rascunho atual (lição 2).
- **Log:** uma linha nova para cada trecho que muda. As linhas que citam a
  regra errada de R-L3-01 são corrigidas no lugar, com o texto antigo na
  resposta.
- **Seção F de cada sermão:** «Tratamento», «Fórmulas» e «Pontuação»
  acompanham as correções.
- **Contagens:** depois das correções, `medir-rascunho` vai dar outros
  avisos de frases (seção 6.4, «Interjeição juntada»). Examine cada um.

#### v29

**R-v29-01 | tratamento | Zaqueu (R-L3-01).** §13, do «“Zaqueu, descei,
pois é em vossa casa que quero ir hospedar-me hoje.”» ao «venho dar-vos o
vosso perdão.» → «“Zaqueu, desce, pois é em tua casa que quero ir
hospedar-me hoje.” Em tua casa! é como se lhe tivesse dito: Zaqueu, há muito
tempo a porta do teu coração (está fechada) pelo teu orgulho e pelas tuas
injustiças; abre-me hoje, venho dar-te o teu perdão.»

**R-v29-02 | fórmulas (R-L3-02).** «Ai!» → «Ai,»: §7, §15, §17, §18. §5, «pois
bem! vou mudá-lo» → «pois bem, vou mudá-lo».

**R-v29-03 | pergunta com ponto (R-L3-03).** §10, «Não podemos dizer» →
«Podemos dizer», com o ponto de 1883 no fim, sem «?».

**R-v29-04 | sentido.** §15, «representemo-nos à frente de Jesus Cristo»:
«à la suite de» é «atrás de». O próprio sermão diz «Marchemos atrás dele»
(§22). → «representemo-nos atrás de Jesus Cristo».

**R-v29-05 | sentido.** §10, «não bastava ao Filho de Deus»: o francês está
no presente («ce n’est pas assez»). → «não basta ao Filho de Deus».

**R-v29-06 | gramática.** §3, «ele o odeia, ele o foge»: «fugir» pede «de».
→ «ele o odeia, foge dele».

**R-v29-07 | plural (6.2).** §19, numa frase ao auditório: «todo consolado»
→ «todos consolados»; «Sois desprezado» → «Sois desprezados»; «Estais
tentado» → «Estais tentados»; «Estais oprimido» → «Estais oprimidos».

**R-v29-08 | construção.** §19, «faríamos disso uma alegria e uma
felicidade, vir» → «faríamos uma alegria e uma felicidade de vir», como no
v27 («parecem fazer uma alegria de violar»).

**R-v29-09 | miúdos.**

- §16, «nós, nós sabemos» → «quanto a nós, sabemos» («pour nous, nous
  savons»).
- §17, «deu-lhe várias facadas» → «deu-lhe vários golpes de canivete»
  («canif»).
- §3, «um pecador vive num pavor» → «um pecador está num pavor» («est dans
  une frayeur»).

**G do v29:**

- **G-01:** aprovada, «de espada nas costas».
- **G-02:** aprovada, «altares de repouso».
- **G-03, G-04 e G-05:** aprovadas.
- **G-06:** aprovada. «padre» vale também para os santos sacerdotes da
  história.
- **G-07:** aprovada. Cristo ao pecador, em «tu» (R-L3-01).

#### v30

**R-v30-01 | tratamento (R-L3-01).**

- **§5:** o camponês ao fidalgo, por deferência. «Se quiserdes,
  vender-vos-ei a Missa que ouvi» → «Se o senhor quiser, vendo-lhe a Missa
  que ouvi».
- **§16:** os dois artesãos se tratam por «Meu amigo»: «tu» nas falas de um
  ao outro, do «Meu amigo, lhe disse o que estava muito à vontade, voltai ao
  vosso trabalho» até o fim da conversa. O «vós» só volta numa fala que se
  dirija a várias pessoas.
- **§17:** o fiel fala ao pregador: «é porque vos dão» → «é porque dão ao
  senhor» (lição 6).
- **§20:** a moça ao padre: «Meu pai, lhe disse ela» → «Meu padre, lhe disse
  ela» (6.2).

**R-v30-02 | fórmulas (R-L3-02).** «Ai!» → «Ai,»: §5, §12, §15, §17 (3),
§19, §21 (2), §23 (3). «Pois bem!» → «Pois bem,»: §5, §6, §16, §23. §5, «um
grande pecado» → «um pecado grave».

**R-v30-03 | pergunta com ponto (R-L3-03).** §6, «São João Crisóstomo não
tem muita razão em nos dizer» → «São João Crisóstomo tem toda a razão de nos
dizer» («n’a-t-il pas bien raison»), com o ponto de 1883 no fim da frase.

**R-v30-04 | nota.** §21, «reduziu a pó[^19]»: a nota 19 explica a palavra
«moulut». Com «reduziu a pó» no texto, a nota fica sem função. → «moeu[^19]»,
como o francês.

**R-v30-05 | miúdo.** §15, «vamos ali antes consumar»: «nous y venons» →
«vimos ali antes consumar».

**G do v30:**

- **G-01, G-02, G-04, G-05 e G-06:** aprovadas.
- **G-03:** decidida em R-v30-01: «o senhor» no §5 e no §17, «tu» no §16.

#### v31

**R-v31-01 | tratamento (R-L3-01).**

- **§11:** Jesus a Zaqueu, do «“Zaqueu, lhe grita, descei» ao «descei, isto
  é, escolhei a humildade e a pobreza.» → «tu» («desce», «em tua casa»,
  «deixa», «escolhe»). E «venho conceder-vos a vossa graça» → «venho dar-te o
  teu perdão», como no v29 §13 («grâce» de perdão).
- **§12:** Jesus à adúltera, do «“Mulher, quem são os que vos condenaram?”»
  ao «ide, e não pequeis mais[^13].”» → «tu».
- **§13:** Jesus à hemorroíssa: «Ide, minha filha, tende confiança, lhe diz,
  estais curada» → «Vai, minha filha, tem confiança, lhe diz, estás curada».
- **§16:** o filho ao amo («Dai-me») e ao pai («pequei contra vós (…) vosso
  filho, ponde-me (…) dos vossos servos») → «tu», como nas Bíblias.
- **§18:** o padre ao príncipe, do «“Príncipe, lhe diz, escutai» ao fim da
  fala → «tu» (6.2: um sacerdote a um penitente). A oração a Deus que o padre
  põe na boca do príncipe fica em «vós». Responde G-04.

**R-v31-02 | fórmulas (R-L3-02).** «Ai!» → «Ai,»: §2, §6, §7, §8, §17, §19,
§20, §22. «Pois bem!» → «Pois bem,»: §6, §12. §5, «– Ora, Jonas, lhe diz o
Senhor» → «– Como, Jonas, lhe diz o Senhor» («Eh quoi !»). §2, «Ah! por
graça, Senhor» → «Ah! por piedade, Senhor» («de grâce»).

**R-v31-03 | sentido.** §17, «Mas, miseráveis que somos»: «tout misérables
que nous sommes» é concessivo. → «Mas, por mais miseráveis que sejamos».

**G do v31:**

- **G-01, G-02, G-03, G-05 e G-06:** aprovadas.
- **G-04:** decidida em R-v31-01: «tu».

#### v32

**R-v32-01 | tratamento (R-L3-01).**

- **§6:** o filho ao pai, do «“Ah! meu pai, que fazeis?» ao «dos vossos
  escravos.» → «tu».
- **§13:** «Ah! miserável pecador, desprezareis sempre» é apóstrofe a um só
  pecador, e a citação é de Rm 2,4-5, em «tu». → «tu» do «Ah! miserável
  pecador» ao «manifestação do Senhor[^16].”».

**R-v32-02 | fórmulas (R-L3-02).** «Ai!» → «Ai,»: §3 (2), §8, §11, §13.
«Pois bem!» → «Pois bem,»: §10. §3, «a contragosto» → «com pesar» («à
regret»), o que liga com a frase seguinte. Responde G-06.

**R-v32-03 | pergunta com ponto (R-L3-03).**

- **§12:** «Não devemos temer que o primeiro pecado» → «Devemos bem temer que
  o primeiro pecado», com o «!» de 1883.
- **§13:** «Não é, ao contrário, diz o santo Apóstolo, essa bondade divina
  que deve vos levar a não mais adiar.» → «Ao contrário, diz o santo
  Apóstolo, é essa bondade divina que deve te levar a não mais adiar.» Já em
  «tu», por R-v32-01.

**R-v32-04 | sentido.**

- §1, «aonde não chegou mais cedo do que convida»: «n’est pas plus tôt
  arrivé, qu’il invite» quer dizer «mal chega, convida». O v31 §2 fez certo
  («Mal pecamos»). → «aonde, mal chega, convida».
- §13, «com prazos contínuos de conversão»: «délais» aqui são adiamentos,
  como no v31 §4. → «com contínuos adiamentos da conversão».

**R-v32-05 | gramática.** §10, «por mais grandes pecadores que sejais» →
«por maiores pecadores que sejais».

**G do v32:**

- **G-01 a G-05:** aprovadas.
- **G-06:** decidida em R-v32-02: «com pesar».

#### v33

**R-v33-01 | tratamento (R-L3-01).**

- **§5:** o filho pródigo ao pai, do «“Meu terno pai, pequei contra vós» ao
  «entre os vossos escravos.”» → «tu».
- **§8:** Jesus a Madalena: «Ide procurar os meus irmãos, e dizei-lhes» →
  «Vai procurar os meus irmãos, e dize-lhes». «o vosso Pai» fica: é o Pai dos
  irmãos.
- **§12:** o jovem ao padre: «Oh! meu pai, lhe diz ele» → «Oh! meu padre, lhe
  diz ele» (6.2). O «tu» do padre ao jovem fica (G-02).

**R-v33-02 | fórmulas (R-L3-02).** «Ai!» → «Ai,»: §4, §7 (2), §10, §14,
§15, §17 (2). «Pois bem!» → «Pois bem,»: §3, §6. «com a vista de» → «com a
intenção de»: §1, §2, §3, §13 (2).

**R-v33-03 | pergunta com ponto (R-L3-03).** §7, «Não poderá dizer-nos» →
«Poderá bem dizer-nos».

**R-v33-04 | sentido.**

- §5, «por seu filho que estava morto, ter ressuscitado, por o ter perdido e
  reencontrado»: «de ce que» causal → «porque» (6.3). → «porque o seu filho,
  que estava morto, ressuscitou, porque o tinha perdido e o reencontrou».
- §18, «que não era preciso incomodá-lo»: proibição (lição 8). → «que não o
  incomodasse».
- §20, «lhe teria remido o pecado»: «remir» é resgatar. «remettre un péché»
  → «lhe teria perdoado o pecado».

**R-v33-05 | nota.** §9, «as marcas[^12]»: a nota 12 de 1883 («Marques,
preuves.») explica a palavra «montres». Com «marcas» no texto, a nota repete.
→ «as mostras[^12]», como R-v30-04.

**R-v33-06 | miúdos.**

- §4, «Vês tu, o teu Deus, que serves» → «Tu o vês, o teu Deus, que serves»
  (o «le» caiu).
- §7, «será bem porque o tivermos querido» → «será bem porque o teremos
  querido».
- §9, «ou que nos desprezam» → «ou quando nos desprezam» (o «que» francês
  que repete o «quand»).
- §10, «de morrer antes que jamais declarar» → «de antes morrer do que jamais
  declarar».
- §13, «só buscaríamos a Deus só» → «não buscaríamos senão a Deus só»; «e que
  só pudesse prestar serviço» → «e se só pudesse prestar serviço».
- §16, «têm logo mudada a sua dor em doçura» → «logo mudam a sua dor em
  doçura».
- Nota 3, «Jr 17,5, 7.» → «Jr 17,5.7.», como «Mt 16,27.28.» (6.8).

**G do v33:**

- **G-01, G-02, G-03 e G-06:** aprovadas.
- **G-04:** «Saúde em Jesus Cristo». É a saudação das cartas, não a
  salvação.
- **G-05:** «monturo», nas quatro vezes, como no v25 (Jó «deitado durante
  um ano num monturo»).

#### v34

**R-v34-01 | tratamento (R-L3-01).**

- **§4:** Isabel a Maria: «Como sois feliz por terdes sido escolhida» →
  «Como és feliz por teres sido escolhida» (Lc 1,42-45 é em «tu»).
- **§18:** o amante à criatura: «Amo-vos com toda a ternura do meu
  coração... Estou-vos tão ligado que vos adoro!» → «Amo-te com toda a
  ternura do meu coração... Sou-te tão apegado que te adoro!»
- **§19:** Natã a Davi: «Porque fostes causa de que se blasfemou o nome do bom
  Deus, o vosso filho morrerá, e o castigo não sairá da vossa casa durante
  toda a vossa vida.» → «Porque foste causa de que se blasfemasse o nome do
  bom Deus, o teu filho morrerá, e o castigo não sairá da tua casa durante
  toda a tua vida.»

**R-v34-02 | fórmulas (R-L3-02).**

- «Ai!» → «Ai,»: §7, §8, §9, §11, §12, §13, §14, §23, §26, §27.
- §26, «pois bem!» → «pois bem,».
- §22, «Eh! quê, meus irmãos» → «Como, meus irmãos».
- §9 e §11, «um grande pecado» → «um pecado grave».
- §24, «Refere-se na história» → «Conta-se na história».

**R-v34-03 | pergunta com ponto (R-L3-03).**

- **§1:** «Não temos a dor de ver sair» → «Temos até a dor de ver sair».
- **§22:** «Não blasfemastes, meus irmãos, dizendo» e as duas perguntas
  seguintes do mesmo tipo → «Vede se não blasfemastes, meus irmãos,
  dizendo…», «Vede se não blasfemastes, quando…», «Vede ainda se não
  blasfemastes…», com o ponto de 1883. Não há precedente aprovado de
  «N’avez-vous pas» fechado com ponto; a fórmula é a do próprio sermão (§14,
  §23).
- **§26:** «Não amaldiçoastes ainda os instrumentos» → «Vede ainda se não
  amaldiçoastes os instrumentos»; «Não vos amaldiçoastes vós mesmo:» → «Vede
  se não vos amaldiçoastes a vós mesmos:».

**R-v34-04 | plural (6.2).** §11, «estivestes disposto» → «estivestes
dispostos»; §14, «vós mesmo» → «vós mesmos»; §22, «sois tentado» → «sois
tentados».

**R-v34-05 | pontuação (6.4).** §23, «Ah, infelizes,» → «Ah! infelizes,»;
§24, «Ah, infelizes!» → «Ah! infelizes,». É o «Ah !» de 1883.

**R-v34-06 | gramática.**

- §14, «Direis-lhe:» → «Dir-lhe-eis:» (mesóclise com o futuro).
- §20, «se os faria morrer» → «os fariam morrer».

**R-v34-07 | miúdos.** §8, «a diaba de animal ou de trabalho» → «o diabo do
bicho ou do trabalho» («diable de» é locução invariável); §9, «serás
perdido» → «estarás perdido».

**G do v34:**

- **G-01:** aprovada a epígrafe, «Por Deus em vão não jurarás, nem por outra
  coisa igualmente.», com as aspas e sem referência. «jurar» pede «por»
  (§5, «nem pelo céu, nem pela terra»). Vale só para o v34 (ver a correção do
  revisor, acima).
- **G-02:** aprovada. É o «tu» de «mon ami» (R-L3-01).
- **G-03 a G-10:** aprovadas. Em G-04, «Pardi!… mardi!…» ficam em francês,
  porque é a forma do juramento disfarçado que está em causa.

#### v35

**R-v35-01 | tratamento (R-L3-01).** §4, «“Zaqueu, descei, porque quero ir,
hoje, hospedar-me em vossa casa.”» → «“Zaqueu, desce, porque quero ir, hoje,
hospedar-me em tua casa.”»

**R-v35-02 | fórmulas (R-L3-02).**

- «Ai!» → «Ai,»: §1, §22.
- «Pois bem!» → «Pois bem,»: §17, §19, §21.
- §1, «Eh quê! meus irmãos» → «Como, meus irmãos». Responde G-04, que diz
  §5, mas o trecho está no §1.
- §13, «um grande pecado» → «um pecado grave»; §16, «grandes pecados
  mortais» → «pecados mortais graves»; §17, «esses grandes pecados» →
  «esses pecados graves».

**R-v35-03 | pergunta com ponto (R-L3-03).**

- **§4:** «Não é porque este o tinha recebido» → «É porque este o tinha
  recebido», com o ponto de 1883.
- **§9:** «Ao contrário, poderá achar o bastante para se humilhar e se
  desprezar.» → «Ao contrário, nunca achará o bastante para se humilhar e se
  desprezar.»

**R-v35-04 | tratamento de oração (6.2).** §11, Santa Catarina de Gênova a
Deus: «vinde, por favor, ao fundo do meu coração» → «vinde, se vos apraz, ao
fundo do meu coração».

**R-v35-05 | sentido.**

- §21, «o seu só desejo»: «son seul désir» é «o simples desejo»
  (R-v28-04). → «o seu simples desejo».
- §4, «a só visita de Jesus Cristo» → «só a visita de Jesus Cristo»; «ele só é
  tão rico» → «ele sozinho é tão rico».

**R-v35-06 | gramática.**

- §6, «talvez me direis ainda» → «talvez me digais ainda» (o subjuntivo que
  «talvez» pede).
- §7, «quanto não se a compreende» → «quanto não a compreendem».
- §17, «e tenha boa opinião» → «e tivesse boa opinião».

**G do v35:**

- **G-01, G-02, G-03, G-05, G-06, G-07 e G-08:** aprovadas.
- **G-04:** decidida em R-v35-02: «Como,».

#### v36

**R-v36-01 | tratamento (R-L3-01).** Responde G-02.

- **§12:** o demônio, em figura de mulher, ao solitário: «“Suplico-vos,
  disse-lhe ela, que me recebais na vossa cela» → «“Suplico-te, disse-lhe ela,
  que me recebas na tua cela», e o resto da fala.
- **§15:** Aías à mulher de Jeroboão, do «“Mulher de Jeroboão, por que fingis
  ser outra que não sois?» ao «o vosso filho morrerá.”» → «tu».
- **§19:** Deus ao bispo do Apocalipse (Ap 2,2-5), do «“Sei, disse-lhe ele,
  todas as boas obras que fizestes» ao «vou rejeitar-vos e punir-vos[^9].”» →
  «tu».

**R-v36-02 | fórmulas (R-L3-02).**

- «Ai!» → «Ai,»: §1, §11, §12 (2), §13 (4), §14, §16, §17 (2), §19 (5), §21
  (2), §23, §25 (2).
- «Pois bem!» → «Pois bem,»: §12, §21.
- §7, «Eh! quê, vens adorar» → «Como, vens adorar».
- §7, «na taverna» → «na taberna»; §19, «às tavernas» → «às tabernas».
- §12, «Peço-vos bem, por graça,» → «Peço-vos bem, por piedade,».
- §3, «unicamente com a vista de agradar a Deus» → «unicamente com a intenção
  de agradar a Deus»; §16, «só deu com a vista de agradar só a Deus» → «só deu
  com a intenção de agradar só a Deus».

**R-v36-03 | pergunta com ponto (R-L3-03).** Responde G-13.

- **§1:** «Jesus Cristo podia, meus irmãos, dar-nos provas mais claras» →
  «Jesus Cristo não podia, meus irmãos, dar-nos provas mais claras» («pouvait-il
  … œuvres.»: não podia dar provas mais claras do que essa).
- **§10:** «Não é verdade que sentirias menos desgosto» → «Certamente
  sentirias menos desgosto». O «?» das outras perguntas do parágrafo fica.
- **§12:** «Nosso Salvador não nos disse que nunca se deve tentar a Deus» →
  «Nosso Salvador bem nos disse que nunca se deve tentar a Deus».
- **§19:** «Não é verdade que prometestes não voltar mais» → «Prometestes não
  voltar mais», e o «e que, na primeira ocasião» seguinte perde o «que».

**R-v36-04 | gramática.**

- §9, «quando se ouve ele mesmo jurar» → «quando o ouvimos jurar (…) ele
  mesmo».
- §9, «do que aquele que repreende» → «do que àquele que repreende» («qu’à
  celui»; sem a crase, o sentido muda).

**R-v36-05 | miúdos.** §12, «onde o bate com tanta força» → «onde o espanca
com tanta força»; §16, «do seu supérfluo e da sua abundância» → «da sua
abundância e do seu supérfluo» (a ordem do francês).

**G do v36:**

- **G-01:** aprovados os limites dos trechos em «tu», com as correções de
  R-v36-01.
- **G-02:** decidida em R-L3-01 e R-v36-01: «tu».
- **G-03 a G-12:** aprovadas.
- **G-13:** decidida em R-L3-03 e R-v36-03.

#### v37

**R-v37-01 | tratamento (R-L3-01).** Responde G-01: o «mon ami» é a marca.

- **§5:** do «Meu amigo, não contais por nada afastar de vós o Espírito
  Santo» até antes do «Meu Deus!» → «Meu amigo, não contas por nada afastar de
  ti o Espírito Santo, diminuir em ti a fonte das graças para a tua salvação?
  Não contas por nada atrair a maldição do céu sobre os teus pobres filhos?
  Não contas por nada tomar o próprio Jesus Cristo e conduzi-lo até o
  Calvário?»
- **§10:** os arqueiros a Santo Antimo e os soldados a Fócas falam a um só
  homem → «tu» nas falas deles («não temos a coragem de te fazer morrer, tu
  nos recebeste bem demais; fica aí, diremos ao imperador que não te
  achamos»; «como poderíamos fazer-te morrer, depois de nos teres tratado»;
  «não pudemos achar-te»). As respostas dos santos aos soldados ficam em
  «vós».
- **§12:** São Pedro a Safira, só a ela, do «É mesmo verdade que não vendestes»
  ao «vão levar-vos a ela também.» → «tu». A fala aos dois («vos encheu o
  coração») fica em «vós».
- **§15:** do «Meu amigo, guardai-vos bem» ao «cair (na) mentira» → «Meu
  amigo, guarda-te bem de negar a graça que o bom Deus te fez, para que não
  caias numa desgraça, e para que a tua humildade não te faça cair (na)
  mentira».

**R-v37-02 | fórmulas (R-L3-02).**

- «Ai!» → «Ai,»: §4 (3), §5 (3), §6, §16 (2), §17 (3), §18, §22.
- «Pois bem!» → «Pois bem,»: §4; §23, «pois bem! que deixem estar!» →
  «pois bem, que deixem estar!».
- §2, «Senhor cura» → «Senhor pároco». Responde G-05.
- §7, «até o último soldo» → «até o último tostão»; §21, «um soldo» → «um
  tostão» e «dois soldos» → «dois tostões».
- §14, «por graça,» → «por piedade,».
- §18, «às tavernas» → «às tabernas».

**R-v37-03 | pergunta com ponto (R-L3-03).** §20, «Aliás, meus irmãos, não
devemos preferir perder alguma coisa» → «Aliás, meus irmãos, devemos bem
preferir perder alguma coisa», com o ponto de 1883.

**R-v37-04 | sentido.** §12, «impor-vos ao Espírito do Senhor»: «en imposer
à» é enganar, iludir; «impor-se a» é dominar. → «iludir o Espírito do
Senhor» (já em «tu», por R-v37-01).

**R-v37-05 | gramática.**

- §3, «e se o aumenta[^3]» → «e se aumenta[^3]».
- §18, «já não se os reconhece» → «já não os reconhecem».
- §23, «já não se pode corrigir-se» → «já não é possível corrigir-se».

**R-v37-06 | plural (6.2).** §15, «se estais obrigado a falar» → «se estais
obrigados a falar».

**R-v37-07 | nota.** Nota 2, «1Pe 2,2.» → «1Pd 2,2.» (v07, v15, e o v32
deste lote).

**G do v37:**

- **G-01:** decidida em R-v37-01: «tu» no §5 e no §15.
- **G-02, G-03, G-04, G-06, G-07, G-08, G-09 e G-10:** aprovadas. Em G-08,
  «5 mars» e «au 13 octobre» ficam: são a referência da obra em francês, como
  a nota do P. Giry no v08.
- **G-05:** decidida em R-v37-02: «Senhor pároco».

#### v38

**R-v38-01 | tratamento (R-L3-01).**

- **§8:** o Padre da Igreja a Madalena: «que fazeis, e que vos tornastes?» →
  «que fazes, e em que te tornaste?».
- **§9:** Jesus a Madalena: «“Ide, lhe diz ternamente o Salvador, os vossos
  pecados vos são perdoados, não choreis mais.”» → «“Vai, lhe diz ternamente
  o Salvador, os teus pecados te são perdoados, não chores mais.”» (como no
  v33 §8).

**R-v38-02 | fórmulas (R-L3-02).**

- «Ai!» → «Ai,»: §1, §2 (2), §7 (2), §11 (2), §16, §19, §20, §21.
- «Pois bem!» → «Pois bem,»: §7, §11, §14; §6, «pois bem! agora» → «pois
  bem, agora»; §15, «pois bem! damos pouco» e «pois bem! pode visitá-los» →
  «pois bem,».
- §18 e §20, «com a só intenção de» → «com a única intenção de» (v22).

**R-v38-03 | sentido.**

- §6, «nunca tenhais ficado contrariados por as ter feito»: «fâché de» é
  arrependimento (lição 9). → «nunca tenhais ficado pesarosos por as ter
  feito».
- §21, «disse-lhe finamente»: «finement» é com astúcia. → «disse-lhe com
  astúcia».
- §13, «se quiséssemos bem nos arranjar»: «s’y prendre» é proceder; no mesmo
  parágrafo, «arranjar-se» é enfeitar-se. → «se quiséssemos proceder bem».
- §3, «se deixais correr os sentimentos do vosso coração para os maus
  pensamentos de impureza»: o francês é «laissez traîner les sentiments de
  votre cœur dans les sales pensées». → «se deixais arrastar os sentimentos
  do vosso coração nos pensamentos sujos de impureza» («sujas volúpias», no
  mesmo parágrafo).

**R-v38-04 | tempo verbal.**

- §4, «como o poderíeis» → «como o teríeis podido» («auriez pu»).
- §11, «Por que não fazeis como Madalena», nas duas vezes → «Por que não
  faríeis como Madalena» («ne feriez-vous pas»).

**R-v38-05 | plural e miúdo.** §3, «ainda que não fôsseis um beberrão» →
«ainda que não fôsseis beberrões» (como «regrados», no mesmo parágrafo); §6,
«e vou ensiná-lo» → «e vou ensinar-vos» («je vais vous l’apprendre»).

**G do v38:**

- **G-01 a G-08:** aprovadas. Em G-02, «São Dionísio».

#### Para a resposta

1. **Uma resposta por sermão,** na ordem v29 → v38. Em cada um, abra
   `### Resposta à revisão 1 (vNN)` (seção 9 das instruções) e escreva:
   - uma linha para cada item R-vNN-xx, com «APLICADO» ou «CONTESTADO»;
   - uma linha para cada item geral R-L3-01 a R-L3-04, dizendo o que mudou
     naquele sermão, com o antes e o depois de cada caso;
   - o resultado da releitura das outras falas (R-L3-01) e da varredura das
     perguntas (R-L3-03).
2. **Por sermão:** rascunho, especificação, log e F atualizados;
   `medir-rascunho`, `verificar-espec` e `verificar-diario`, com os avisos
   novos examinados; os testes; commit «Vianney 2-12 (oficina): resposta à
   revisão 1 do vNN» e push. Siga para o próximo sem parar.
3. **No fim:** commit «Vianney 2-12 (oficina): resposta à revisão 1 do lote
   v29 a v38», push, e pare. O responsável avisa o revisor.

### Revisão 2 (lote v29 a v38) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO, os dez.**

**Correção do revisor (2026-12-22, no fechamento do v33):** o veredito vale
para nove. O v33 fica DEVOLVIDO: duas respostas G da revisão 1 decidiam
mudar o texto e não foram aplicadas. A resposta do tradutor registrou a
G-04 como «aprovado o termo, sem mudança no texto», e a G-05 sem a mudança.
A frase «todos os itens aplicados», abaixo, não vale para o v33. Os itens
estão em «Revisão 2 do v33», no fim deste arquivo.

- **Texto:** as correções de todos os itens (R-v29-01 a R-v38-05 e os
  gerais R-L3-01 a R-L3-04) foram aplicadas como pedidas. O revisor as
  conferiu palavra por palavra no diff de cada rascunho, entre a revisão 1
  (8284822) e a resposta (e163b38). Nenhum item foi contestado, e nenhuma
  mudança ficou fora dos itens ou das varreduras pedidas.
- **Casos que o tradutor achou sozinho**, todos certos:
  - R-L3-03, perguntas negativas fechadas com ponto: v29 §4 («n’avais-je pas
    raison» → «tinha eu bem razão»), v30 §16 («n’avez-vous pas vu» →
    «certamente viste»), v36 §8 («Ne voyez-vous pas que» → «Vês bem que»);
  - R-L3-01, tratamento: v36 §8, a fala ao «meu amigo» que faz as funções
    de Pilatos, em «tu».
- **Fórmulas (R-L3-02):** em cada sermão, o número de «Ai,» é igual ao de
  «Hélas» do francês (112 nos dez), e o de «Pois bem,» ao de «Eh bien» (26;
  um deles é o «Eh ! bien» de v29 §13). Não sobrou nenhuma forma excluída.
  Os «grande pecado» que ficaram são «grande pecador» e, em v34, o «grand
  péché» do francês; o «cura» de v35 é a cura do corpo, e o de v30, o
  título «cura d’Ars».
- **Correção do revisor:** a revisão 1 contou 96 «Ai!» e 16 «Hélas» certos.
  A contagem refeita dá 97 e 15 (os 112 do francês). A lista de casos
  mandada ao tradutor estava completa; só a soma estava errada.
- **Documentação:**
  - os dez têm a seção «Resposta à revisão 1», com APLICADO e o antes e o
    depois literais de cada item;
  - as 26 linhas do log corrigidas no lugar têm o texto antigo guardado na
    resposta (v29: 1, v30: 2, v31: 5, v34: 2, v35: 1, v36: 3, v37: 10,
    v38: 2);
  - cada correção entrou na especificação como mudança, e as partes F foram
    atualizadas.
- **Verificações:**
  - `medir-rascunho`: 0 erros nos dez; os avisos que restam (v29: 6, v30: 6,
    v31: 1, v32: 1, v33: 4, v34: 5, v35: 1, v36: 7, v37: 12, v38: 5) têm
    exame escrito;
  - `verificar-espec` e `verificar-diario`: 0 nos dez;
  - testes: 605, 0 falhas, antes do aviso de fórmula; 630, 0 falhas,
    depois dele.
- **Aviso automático das fórmulas fixas** (be7e233, autorizado pelo
  responsável em 2026-12-22): `medir-rascunho` agora acusa, em cada bloco,
  a fórmula da seção 6.3 sem a forma fixada e as formas excluídas. Rodado
  nos rascunhos como foram entregues, acusa 96 blocos; nos rascunhos
  corrigidos, nenhum. A seção 7 das instruções diz o que fazer com ele.

**Fechamento (revisor, 2026-12-22):** um sermão por vez, na ordem, cada um
com o seu commit:

- o rascunho passa, sem mudança, para `portugues/vNN.txt`;
- a conferência é gravada em `revisao-traducao/vNN.json` com
  `traducao.py registrar`;
- a entrada «## vNN» vai para o `DIARIO-DA-TRADUCAO.md`, escrita pelo
  revisor a partir da parte F;
- o registro editorial ganha a tarefa 2-12 e o sermão na lista dos
  traduzidos.

`oficina/especificacoes/vNN.json` e as seções «## vNN» do diário de
trabalho ficam como histórico.

### Revisão 2 do v33 — 2026-12-22

**Veredito: DEVOLVIDO (só o v33).** O resto da resposta à revisão 1 está
certo; faltam as duas respostas G que mudam o texto.

**R2-v33-01 | G-04 não aplicada.** A resposta escolheu «Saúde», não
«Salvação»: «Salut en Jésus-Christ», no começo das cartas, é a saudação.
§2, «“Salvação em Jesus Cristo Nosso Senhor» → «“Saúde em Jesus Cristo
Nosso Senhor».

**R2-v33-02 | G-05 não aplicada.** «fumier» → «monturo», como no v25. São
três vezes, todas no §4, e não quatro, como a revisão 1 tinha dito (erro
de contagem do revisor):

- «o santo homem Jó, sobre o seu estrume» → «sobre o seu monturo»;
- «para um estrume no canto das ruas» → «para um monturo no canto das ruas»;
- «e só ele, sobre o seu estrume» → «sobre o seu monturo».

Ajuste a concordância, se for preciso.

**Para a resposta:** uma seção «### Resposta à revisão 2 (v33)» no diário,
com APLICADO e o antes e o depois literais de cada item; as mudanças na
especificação; as linhas do log que citam o texto antigo (v33-G-04, v33-G-05
e as de vocabulário de «Salut» e «fumier») corrigidas no lugar, com o texto
antigo guardado na resposta; a parte F atualizada; `medir-rascunho`,
`verificar-espec`, `verificar-diario` e os testes; commit «Vianney 2-12
(oficina): resposta à revisão 2 do v33», push, e pare.

### Conferência da resposta à revisão 2 do v33 — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO.**

- R2-v33-01 e R2-v33-02 aplicados: no rascunho, as quatro trocas e nada
  mais («Saúde em Jesus Cristo» no §2; «monturo» três vezes no §4).
- Especificação: quatro mudanças novas e as dúvidas dos dois itens
  atualizadas; nada mais mudou (comparado item por item).
- Log: as linhas v33-§2-02, v33-§4-02, v33-G-04, v33-G-05 e a de termos sem
  precedente corrigidas no lugar, com o texto antigo guardado na resposta;
  linhas novas v33-rev2-01 e v33-rev2-02.
- `medir-rascunho` sem erro (os mesmos quatro avisos, examinados);
  `verificar-espec` e `verificar-diario` limpos.

### Revisão (lote v39 a v48) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO, os dez, com as 252 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os dez sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase omitida; uma omissão de palavras, «lui-même» no v40 §15
  (R-v40-07);
- os parênteses de 1883 estão nos dois lados, bloco por bloco;
- as notas estão inteiras;
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos dez,
  `verificar-espec` e `verificar-diario` em 0 nos dez, 660 testes e 0
  falhas, um commit por sermão.

As correções são de tratamento, de perguntas negativas que afirmam
(R-L3-03), de formas da casa, de decalques do francês, de gramática e das
notas (seção 6.8). As mais frequentes viram as lições abaixo.

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, sermão por
sermão, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-vNN-xx (revisor): …». Depois da aplicação, o revisor:

- acertou o trecho «traducao» das dúvidas que citavam o texto corrigido
  (anotado na própria dúvida: «[«traducao» acertada por R-…]»): v39 (2),
  v40, v41, v42 (2), v44, v47 (2) e v48;
- acrescentou o exame do aviso de palavra francesa nas notas em que o título
  da obra voltou ao francês (v45 nota 18; v46 notas 10 e 26; v47 notas 11, 13,
  14 e 16);
- tirou o exame dos avisos que deixaram de aparecer (v43 §20 e v44 §17,
  razão de palavras).

Com isso, `medir-rascunho` sem erro, `verificar-espec` em 0 nos dez.

**Correção do revisor, antes da aplicação.** Cinco correções do próprio
revisor trocavam «Como,» por «Como!» na tradução de «Eh quoi !» (v44 §21;
v46 §24 e §27, duas; v48 §19). Estavam erradas: a seção 6.3 dá «Como,» e
todos os sermões fechados com «Eh quoi !» o usam. O tradutor tinha
acertado. As cinco foram retiradas antes da aplicação, e as correções
seguintes de cada sermão renumeradas. Na mesma conferência, três motivos
foram acertados contra os arquivos: são 87 «ei-lo», «ei-la», «ei-los» e
«ei-las» nos sermões fechados (R-v43-02); 18 «dar esmola», contra 4
«fazer esmola» (R-v41-10); e o «homme sensuel» citado em R-v42-08 é do
v06.

**Observação sobre sermões fechados.** A seção 6.2 dá «me direz-vous» →
«dir-me-eis». Nos cinco últimos sermões do ciclo 3 (v34 a v38), os 18 «me
direz-vous» saíram «direis» (17 ocorrências), sem nenhum «dir-me-eis»; a
revisão do ciclo 3 não o apontou. Neste lote, o revisor corrigiu todos.
Os sermões fechados não se reabrem (decisões já aprovadas); fica anotado.

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes contra um texto bíblico aberto. O
revisor as comparou de memória com a Vulgata. As referências que parecem
erradas ficam como a edição dá, e cada caso está nas decisões G de seu
sermão.

#### Lições para o lote seguinte

Valem para o ciclo 5 e repetem, em parte, as do ciclo 3. Os exemplos são
deste lote.

1. **Pergunta negativa que afirma** (R-L3-03; 6.4): escapou cinco vezes. A
   pergunta negativa que 1883 fecha com ponto ou com «!» toma o sentido
   afirmativo e guarda a pontuação: v39 §9 («verão bem, como o ímpio
   Baltasar»), v39 §13 («tende piedade de mim»), v43 §1 e §4, v46 §10.
2. **Formas da casa** (conferidas nos sermões fechados):
   - «me direz-vous» → «dir-me-eis» (6.2); «direz-vous» sem «me» →
     «direis»;
   - «Le/La/Les voici» → «Ei-lo/Ei-la/Ei-los»; «Eis.» sozinho não fecha a
     frase;
   - «faire l’aumône» → «dar esmola»;
   - «maîtres et maîtresses» (da casa) → «patrões e patroas» (v07);
   - «tourner en bien / en mal» → «tomar em boa / má parte»;
   - «Il est rapporté par X, que» → «Conta X que» (v30); sem autor,
     «Conta-se» (6.3);
   - «Eh quoi !» → «Como,» (6.3).
3. **Decalques do francês:**
   - «se faire un devoir de» → «ter por dever» (R-v45-02);
   - «plutôt que de» + infinitivo → «em vez de» + infinitivo (R-v43-09), ou
     «preferir X a Y» quando o verbo é «préférer» (R-v45-11);
   - «autre chose que» → «outra coisa senão» (R-v46-17);
   - «vouloir bien» → «dignar-se» (R-v45-12);
   - «n’avoir rien que de doux» → «só ter o que é doce» (R-v45-13);
   - «X seul(e)» → «só X» (R-v43-19): «a humildade só basta» lê-se
     «apenas basta»;
   - «tout jeune qu’elle était» → «jovem como era» (R-v43-08);
   - «ne … que trop» → «bem demais» (R-v48-13);
   - «c’est l’ordinaire que» → «é comum que» (R-v47-17).
4. **Gramática:**
   - futuro com pronome: mesóclise, «dir-vos-ei» (nunca «direi-vos»,
     R-v44-16);
   - começo de oração: ênclise, «abençoou-o» (R-v48-07);
   - «fazer que» pede o subjuntivo (R-v41-13);
   - o subjuntivo depois de «talvez» (R-v35-06; v42, v48);
   - «il ne faut pas» é proibição: «não se deve» (R-v42-10); com verbo
     pronominal, «não nos devemos contentar em acusar-nos» (R-v44-35, que
     corrige uma correção do próprio revisor);
   - «vous vous accusez», «vous vous trompez» são indicativo, não
     imperativo (R-v43-17, R-v44-04);
   - o «se» indeterminado não leva pronome oblíquo («se os conhece»,
     R-v44-29); na passiva com «se», o verbo concorda com o sujeito
     (R-v43-05).
5. **Tratamento** (6.2):
   - o predicado no singular («un hypocrite», «malheureux», «content») é
     marca de singular, como o «mon ami» (R-v47-10, R-v47-11);
   - numa frase em «vós» ao auditório, o particípio vai para o plural
     (R-v47-21, R-v48-05);
   - o fiel que fala ao pregador: «o senhor» (R-v28-01; R-v48-20);
   - a forma da absolvição: «Eu te absolvo» (R-v48-03);
   - a apóstrofe a uma coisa segue o pronome do francês (v40 G-02).
6. **Notas** (6.8): o título da obra fica como está, em francês («Vie des
   Pères du désert», «Vies des Saints», «Confessions»); a data das
   referências de Ribadeneira também («au 26 août», v37 G-08); a abreviatura
   latina fica («lib.»); os versículos se separam por ponto («At 1,3.9»).
   O resto da nota se traduz, também o nome do santo que segue o título:
   «São Macário do Egito» (R-v41-26), «São Serapião o Sindonita» (v47).
7. **Pronome omitido:** o francês retoma o objeto com «le», «la», «lui»; o
   português precisa do pronome (v41 §12 e §13; v46 §12; v47 §16).
8. **Diário:**
   - toda mudança entra no log, também os acréscimos («de alguém», v43
     §14);
   - «precedente: nenhum» só depois de procurar em `portugues/`; neste
     lote, «patrões e patroas» (v48-§6-03) e «le voici» (v43-§1-10) saíram
     com «precedente: nenhum», e os dois têm precedente nos sermões
     fechados.

#### v39

**Decisões G:**

- G-01 «ecônomo»: confirmado (v17).
- G-02 «São Francisco Régis»: confirmado, o nome como o francês dá.
- G-03 → «o senhor» (R-v39-02, R-v39-03). Os religiosos falam a um só, o abade Agatão: monge ao superior, «meu pai… o senhor» (6.2). Serem vários os que falam não faz o «vous» plural.
- G-04 → «tende piedade de mim» (R-v39-09). «n’aurez-vous pas pitié de moi» é súplica que afirma (R-L3-03); «não tereis piedade» dizia o contrário.
- G-05 «famosamente[^7]»: confirmado. O texto guarda a palavra que a nota 7 de 1883 explica (lição 7).
- G-06 Limitação registrada. O revisor também não abriu texto bíblico: comparou de memória com a Vulgata Jó 14,5, Lc 16,2 e Dn 5, sem divergência; a limitação fica.

**Correções aplicadas pelo revisor (12):**

- **R-v39-01** (§5): «Conta-se por São João Clímaco[^3] que» → «Conta São João Clímaco[^3] que». «Il est rapporté par X, que» → «Conta X que», como em v30 («Conta o Papa Pio II que»); «Conta-se por» não é português corrente.
- **R-v39-02** (§7): «“Onde credes estar agora, meu pai?”» → «“Onde o senhor crê estar agora, meu pai?”». G-03: os religiosos falam a um só, o abade; monge ao superior → «meu pai… o senhor» (6.2, v14, v26). Ser vários os que falam não faz o «vous» plural.
- **R-v39-03** (§7): «“Não o temeis?”» → «“O senhor não o teme?”». G-03, como R-v39-02.
- **R-v39-04** (§9): «talvez menos, não verão, como o ímpio Baltasar[^5],» → «talvez menos, verão bem, como o ímpio Baltasar[^5],». R-L3-03 (6.4): «ne verront-ils pas … maisons.» é pergunta retórica que afirma, fechada com ponto; «não verão» dizia o contrário do pregador.
- **R-v39-05** (§9): «para (lhe dar) esperança do céu» → «para (lhe fazer) esperar o céu». 6.5: o parêntese guarda as palavras supridas por 1883, «(lui faire)», e o verbo de fora fica o do francês, «espérer».
- **R-v39-06** (§9): «Jesus Cristo virará a página, em que verá escritos» → «Jesus Cristo virará a página em que verá escritos». 6.4 (Ficam): a relativa sem vírgula no francês («le feuillet où il verra») fica sem vírgula.
- **R-v39-07** (§11): «Ai, quão grande será o número, e só nesse momento» → «Ai, quão grande será o número e só nesse momento». 6.4: a vírgula antes de «e» não está em 1883 («sera grand et ce ne sera»).
- **R-v39-08** (§11): «Quantas missas não fizeram faltar ao seu pastor!» → «Quantas missas não fizeram faltar ao seu pastor?». 6.4: 1883 fecha com «?» («fait manquer à leur berger ?»); a troca por «!» não estava no log.
- **R-v39-09** (§13): «“Ah! Senhor, não tereis piedade de mim, fazei-me» → «“Ah! Senhor, tende piedade de mim, fazei-me». G-04 e R-L3-03: «n’aurez-vous pas pitié de moi» é súplica que afirma; «não tereis piedade» dizia o contrário.
- **R-v39-10** (§14): «Jesus Cristo pôr-lhe-á de novo diante dos olhos, ao pecador, todas as orações» → «Jesus Cristo porá de novo diante dos olhos do pecador todas as orações». 6.4 (Saem): a vírgula entre o verbo e o objeto sai; com ela, o «lhe» antecipado e o «ao pecador» solto não tinham razão de ser.
- **R-v39-11** (§15): «Eis. É 1º entrar» → «Ei-lo. É 1º entrar». «Le voici.» → «Ei-lo.», como em v09 e v14 («Ei-lo:»); «Eis.» sozinho não fecha a frase em português.
- **R-v39-12** (§11): «desses amos e amas,» → «desses patrões e patroas,». «maîtres et maîtresses» (da casa) → «patrões e patroas», forma da casa desde o v07.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v40

**Decisões G:**

- G-01 «tu» do catequista à criança: confirmado (6.2). Mas em «C’est, vous dit l’enfant» o «vous» é o auditório: «diz-vos a criança» (R-v40-01).
- G-02 «vós» ao corpo: confirmado. A apóstrofe a uma coisa segue o pronome do francês: «vous» → «vós» (v17, «Ó bela virtude da caridade, como sois poderosa»), «tu» → «tu» (v20, «Ah! bela virtude, como és necessária»).
- G-03 → «me é sensível» (R-v40-02). «sensible» é a palavra do sermão e fica «sensível» em todas as ocorrências.
- G-04 «vossos pecados… vossas lágrimas» como a edição dá: confirmado.
- G-05 «Chama-a a sua filha»: confirmado (a alma, feminina, como no Cântico).
- G-06 → «vedes todas essas multidões…», indicativo com o ponto de 1883 (R-v40-04). O «vós» posposto era decalque.
- G-07 → «que vês» (R-v40-10). A voz fala a um só (6.2).
- G-08 Limitação registrada. O revisor comparou de memória, sem texto aberto, Sl 144,19, Sl 72,25, Jr 7,29, Jl 1,8, Ap 18,2 e Pr 14,12-13; a limitação fica.

**Correções aplicadas pelo revisor (13):**

- **R-v40-01** (§2): «É, diz-lhe a criança,» → «É, diz-vos a criança,». «C’est, vous dit l’enfant»: o «vous» é o auditório, não o catequista; G-01 (o «tu» da pergunta à criança) fica.
- **R-v40-02** (§4): «quanto a perda das suas almas me é dolorosa.» → «quanto a perda das suas almas me é sensível.». G-03: «sensible» é a palavra do sermão («est sensible au bon Dieu») e fica «sensível» em todas as ocorrências.
- **R-v40-03** (§10): «Será bem esse, meus irmãos, um amor digno de um Deus que é o amor! Será isso, meus irmãos, nos mostrar a estima» → «É bem esse, meus irmãos, um amor digno de um Deus que é o amor! É bem isso, meus irmãos, mostrar-nos a estima». «Est-ce bien là … !» e «Est-ce là … !» fechadas com «!» afirmam (como R-L3-03); o futuro de conjectura punha dúvida onde o pregador exclama; «nos mostrar» depois de «isso» pede a ênclise.
- **R-v40-04** (§13): «vedes vós todas essas multidões de santos» → «vedes todas essas multidões de santos». G-06: «voyez-vous …» fechada com ponto fica afirmação no indicativo, com o ponto de 1883; o «vós» posposto era decalque.
- **R-v40-05** (§14): «e não deu nenhum golpe ao seu corpo» → «e não causou nenhum dano ao seu corpo». «ne donna aucune atteinte à son corps»: «atteinte» é dano, não golpe.
- **R-v40-06** (§14): «achando-se os homens curtos na sua malícia» → «achando-se os homens sem recursos na sua malícia». «se trouver court» é ficar sem recursos; «curtos» não tem esse sentido em português.
- **R-v40-07** (§15): «enquanto ele morre pelos seus inimigos» → «enquanto ele mesmo morre pelos seus inimigos». omissão: «tandis qu’il meurt lui-même pour ses ennemis».
- **R-v40-08** (§15): «não queria que tão belas (almas), que são suas criaturas, sejam perdidas» → «não queria que tão belas (almas), que são suas criaturas, fossem perdidas». concordância dos tempos em português: «não queria que … fossem».
- **R-v40-09** (§21): «Tomamo-la por menos estimável» → «Temo-la por menos estimável». «tenir pour» é «ter por» (considerar); «tomar por» é confundir.
- **R-v40-10** (§22): «Esses dois homens, que vedes,» → «Esses dois homens, que vês,». G-07: a voz fala a um só, ao santo (6.2).
- **R-v40-11** (§22): «nem folhagem, nem verdura, só sarças e espinhos» → «nem folhagem, nem verdura, sarças e espinhos». o «só» não está no francês («nul feuillage, nulle verdure, des ronces et des épines»).
- **R-v40-12** (§22): «um agradável longínquo onde» → «uma agradável vista ao longe onde». «un agréable lointain» é substantivo, a vista ao longe; «longínquo» é só adjetivo em português.
- **R-v40-13** (§23): «nos conduz num lugar tão feliz à posse do próprio Deus» → «nos conduz a um lugar tão feliz, à posse do próprio Deus». regência: «conduzir a»; a vírgula separa os dois complementos que o francês junta («dans un lieu si heureux à la possession»).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v41

**Decisões G:**

- G-01 §21: «tu» do «Meu amigo» até «assuré» (R-v41-15). O singular «si vous êtes atteint» mostra que o pregador continua a falar ao «mon ami»; o «vós» volta com «écoutez ce que nous dit Jésus-Christ», plural. §9 e §19 ficam: no §9 não há segunda pessoa entre o «mon ami» e o «Écoutez-moi», que é ao auditório e devolve o «vós»; no §19 a resposta está em terceira pessoa.
- G-02 → «Abirão» (R-v41-01), a forma portuguesa, como «Datã».
- G-03 «(Essa gente) gosta que a chamem mestres»: confirmado (6.5).
- G-04 «um morador»: confirmado.
- G-05 → «mas eu, logo, lhe vi bem o fim!» (R-v41-08). «d’abord» é um advérbio só, entre as vírgulas da edição.
- G-06 «tu» na apóstrofe à virtude: confirmado (o francês dá «tu»; ver v40 G-02).
- G-07 «Mt 17,3» e a nota 26 incompleta, como a edição dá: confirmado. Registrar em «O que ficou como a edição dá».
- G-08 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (25):**

- **R-v41-01** (§6): «Coré, Datã e Abiron» → «Coré, Datã e Abirão». G-02: a forma portuguesa, como «Datã»; «Abiron» é a latina.
- **R-v41-02** (§9): «– Como, meu amigo? Eis aqui.» → «– Como, meu amigo? Ei-lo.». «Le voici.» → «Ei-lo.», como em v09 e v14 (e R-v39-11).
- **R-v41-03** (§10): «até aborrecê-los e fazer-se zombar» → «até aborrecê-los e fazer que zombem dele». «à se faire moquer de lui»: «fazer-se zombar» não é construção portuguesa.
- **R-v41-04** (§11): «Vede uma pessoa de estado» → «Vede uma pessoa de ofício». «une personne d’état» é a pessoa de ofício, que examina a obra de outro do mesmo ofício; «de estado» sugere homem de Estado.
- **R-v41-05** (§12): «ouvis dizer: “Não sei» → «ouvi-lo dizer: “Não sei». «vous l’entendez dire»: faltava o pronome que retoma o rapaz.
- **R-v41-06** (§13): «ouve-se dizer: “Tenho tantos» → «ouvem-no dizer: “Tenho tantos». «on l’entend dire»: faltava o pronome que retoma o pai de família.
- **R-v41-07** (§13): «“aí vai bem, não sei quem o fez.”» → «“isso cai bem, não sei quem o fez.”». «voilà qui va bien»: a roupa assenta bem; «aí vai bem» não diz isso.
- **R-v41-08** (§14): «mas eu logo, de saída, lhe vi bem o fim!» → «mas eu, logo, lhe vi bem o fim!». G-05: «d’abord» é um advérbio só («logo»), entre as vírgulas da edição; «de saída» repetia o sentido.
- **R-v41-09** (§15): «enquanto se as lisonjeia ou se as louva» → «enquanto as lisonjeiam ou as louvam». «se» indeterminado com pronome oblíquo não se usa; terceira do plural, como em R-v37-05.
- **R-v41-10** (§16): «só farão a esmola» → «só darão esmola». «faire l’aumône» → «dar esmola», a forma do projeto (18 «dar esmola» no infinitivo nos sermões fechados, contra 4 «fazer esmola»).
- **R-v41-11** (§16): «Se fazem a esmola diante» → «Se dão esmola diante». como R-v41-10.
- **R-v41-12** (§17): «a toma por mal» → «a toma em má parte». «la tourne en mal»: interpretar para o mal; «tomar por mal» é ofender-se. Faz par com «Toma em boa parte» do §24 (R-v41-16).
- **R-v41-13** (§19): «o que faz que quase ninguém o conhece e ele se conhece ainda menos» → «o que faz que quase ninguém o conheça e ele se conheça ainda menos». «fazer que» pede o subjuntivo.
- **R-v41-14** (§20): «olha-se como só diante do seu juiz» → «considera-se só diante do seu juiz». «se regarde comme seul» é considerar-se; «olhar-se como» é decalque.
- **R-v41-15** (§21): «– Meu amigo, eis aqui. Ouvi-me: deveis ter conhecido se estais atingidos pelo orgulho, vereis, agora, se tendes a felicidade de possuir essa bela e rara virtude; se a tendes por inteiro, o céu vos está assegurado.» → «– Meu amigo, ei-lo. Ouve-me: deves ter conhecido se estás atingido pelo orgulho, verás, agora, se tens a felicidade de possuir essa bela e rara virtude; se a tens por inteiro, o céu te está assegurado.». G-01: «si vous êtes atteint», no singular, mostra que o pregador continua a falar ao «mon ami» (como «vous en serez convaincu» em v20 §9); o «tu» vai até «assuré», e o «vós» volta com «écoutez ce que nous dit Jésus-Christ», plural («couverts», «sûrs»). «Le voici» → «ei-lo» (R-v41-02).
- **R-v41-16** (§22): «lhe disse o Senhor, a humildade só basta:» → «lhe disse o Senhor, só a humildade basta:». «l’humilité seule suffit»: só a humildade; «a humildade só basta» lê-se «apenas basta».
- **R-v41-17** (§22): «“A humildade só basta. Em vão» → «“Só a humildade basta. Em vão». como R-v41-16.
- **R-v41-18** (§24): «Toma em bem tudo o que» → «Toma em boa parte tudo o que». «tourne en bien»: interpretar favoravelmente, «tomar em boa parte» (o §28 dá «interpreta em boa parte»).
- **R-v41-19** (nota 23 (1883)): «isto é, vos expondes ao perigo» → «isto é, vos exporeis ao perigo». «vous vous exposerez»: futuro.
- **R-v41-20** (§4): «Mas, direis, por que é» → «Mas, dir-me-eis, por que é». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v41-21** (§8): «Por que isso? direis.» → «Por que isso? dir-me-eis.». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v41-22** (§9): «Esse pecado, direis, é» → «Esse pecado, dir-me-eis, é». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v41-23** (§19): «Por quê? direis.» → «Por quê? dir-me-eis.». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v41-24** (§21): «– Mas, direis, em que con» → «– Mas, dir-me-eis, em que con». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v41-25** (§24): «Mas, direis, como é que» → «Mas, dir-me-eis, como é que». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).

**Veredito:** APROVADO PARA FECHAMENTO.

**Correção do revisor no fechamento (2026-12-22):**

- **R-v41-26** (nota 22 (1893)): «saint Macaire d’Egypte» → «São Macário do
  Egito». O título da obra fica em francês (6.8), mas o nome do santo que
  designa a parte da obra se traduz, como no v26 («– São Macário do
  Egito»).

#### v42

**Decisões G:**

- G-01 → «tu» (R-v42-08). Apóstrofe a um só («malheureux orgueilleux»), como «homme sensuel» no v06 (6.2).
- G-02 «vós» à virtude: confirmado (o francês dá «vous»; v40 G-02).
- G-03 «o senhor» de Santo Antônio ao ancião: confirmado (deferência ao ancião, 6.2).
- G-04 nomes: confirmados, salvo «Esmoler» (R-v42-22), a forma do projeto.
- G-05 «bom beberrão», «insolente»: confirmados.
- G-06 «nunca me disse nada que não fosse de dizer»: confirmado, como a edição dá.
- G-07 → «semelhante (ao) desse fariseu» (R-v42-25). O parêntese guarda o que 1883 supre e se junta com o «desse».
- G-08 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (28):**

- **R-v42-01** (§1): «censura-o, julga-o, condena-o» → «censura-as, julga-as, condena-as». «il les blâme, il les juge, il les condamne»: o «les» retoma «les paroles et les actions», não o vizinho.
- **R-v42-02** (§2): «e toma em mal tudo o que faz o seu próximo» → «e toma em má parte tudo o que faz o seu próximo». «tourner en mal / en bien» → «tomar em má / boa parte» (interpretar), como R-v41-12 e R-v41-18; «tomar em mal» não é locução portuguesa.
- **R-v42-03** (§2): «que tomava em mal tudo o que o seu irmão fazia» → «que tomava em má parte tudo o que o seu irmão fazia». como R-v42-02.
- **R-v42-04** (§2): «tomando em mal tudo o que os outros fazem» → «tomando em má parte tudo o que os outros fazem». como R-v42-02.
- **R-v42-05** (§2): «que toma tudo em bem!» → «que toma tudo em boa parte!». como R-v42-02.
- **R-v42-06** (§3): «nunca procurar o que mais gostas» → «nunca procurar aquilo de que mais gostas». regência: «gostar de».
- **R-v42-07** (§5): «reduzido a um canto do templo» → «recolhido a um canto do templo». «réduit dans un coin»: retirado, recolhido; «reduzido a» diz outra coisa em português.
- **R-v42-08** (§9): «“Ah! infeliz orgulhoso, nos diz Santo Agostinho, ousais julgar o vosso irmão pelas menores aparências do mal, e sabeis se não se arrependeu já da sua falta, e se não está no número dos amigos de Deus? Tomai cuidado somente para que não tome o lugar que o vosso orgulho vos põe em grande perigo de perder.”» → «“Ah! infeliz orgulhoso, nos diz Santo Agostinho, ousas julgar o teu irmão pelas menores aparências do mal, e sabes se não se arrependeu já da sua falta, e se não está no número dos amigos de Deus? Toma cuidado somente para que não tome o lugar que o teu orgulho te põe em grande perigo de perder.”». G-01: apóstrofe a um só («malheureux orgueilleux»), como «homme sensuel» em v06 (6.2).
- **R-v42-09** (§12): «– Talvez, lhe dirá o outro, que ele te disse alguma coisa que te zangou?» → «– Talvez, lhe dirá o outro, que ele te tenha dito alguma coisa que te aborreceu?». subjuntivo depois de «talvez» (R-v35-06); «fâché» aqui é aborrecido, não zangado.
- **R-v42-10** (§12): «se não faz mal a ninguém, não é preciso lhe agradecer,» → «se não faz mal a ninguém, não se lhe deve agradecer por isso,». «il ne faut pas lui en savoir gré» é proibição («não se deve»), não falta de necessidade; e o «en» («por isso»).
- **R-v42-11** (§12): «– Talvez, lhe dirá o outro, que ele te fez mal alguma vez?» → «– Talvez, lhe dirá o outro, que ele te tenha feito mal alguma vez?». subjuntivo depois de «talvez» (R-v35-06).
- **R-v42-12** (§12): «Vedes vós esse famoso fariseu,» → «Vedes esse famoso fariseu,». «Voyez-vous …!» exclamativo: «vedes», sem o «vós» decalcado (como R-v40-04).
- **R-v42-13** (§12): «Vedes vós esse orgulho,» → «Vedes esse orgulho,». como R-v42-12.
- **R-v42-14** (§13): «Mas talvez me direis que vistes e ouvistes.» → «Mas talvez me digais que vistes e ouvistes.». subjuntivo depois de «talvez» (R-v35-06; lição 8 do ciclo 3).
- **R-v42-15** (§13): «e eis que, no meio da noite, à porta de três donzelas» → «e ei-lo, no meio da noite, à porta de três donzelas». «et le voilà … à la porte»: sem verbo, a frase pede «ei-lo»; «eis que» ficava sem oração.
- **R-v42-16** (§14): «quantas almas arrastas ao inferno!» → «quantas almas conduzes ao inferno!». «que tu conduis d’âmes en enfer»: o verbo do francês.
- **R-v42-17** (§19): «Respondeu-lhes esta bela resposta» → «Deu-lhes esta bela resposta». «Il leur fit cette belle réponse»: «responder uma resposta» é redundante.
- **R-v42-18** (§19): «Talvez deveis pensar em vós mesmos, não cria ele fazer mal ao fazê-lo;» → «Talvez, deveis pensar convosco mesmos, ele não cresse fazer mal ao fazê-lo;». «Peut-être, devez-vous penser en vous-même, ne croyait-il pas faire mal»: a inversão vem do «peut-être», não é pergunta; o inciso fica entre vírgulas, com «pensar consigo»; subjuntivo depois de «talvez».
- **R-v42-19** (§20): «que se sabe?» → «quem sabe?». «que sait-on ?» → «quem sabe?», a locução portuguesa.
- **R-v42-20** (§21): «Vedes vós, meus irmãos, a maneira como se conduzia esse imperador; vedes vós como achava por toda parte com que desculpar os defeitos do seu próximo e tomava tudo em bem e nunca em mal?» → «Vedes, meus irmãos, a maneira como se conduzia esse imperador; vedes como achava por toda parte com que desculpar os defeitos do seu próximo e tomava tudo em boa parte e nunca em má?». «vedes», sem o «vós» decalcado (R-v42-12); «tourner en bien / en mal» como R-v42-02.
- **R-v42-21** (§21): «que toma tudo em bem e nunca em mal.» → «que toma tudo em boa parte e nunca em má.». como R-v42-02.
- **R-v42-22** (§22): «São João Esmoleiro» → «São João Esmoler». G-04: «Esmoler», a forma portuguesa e a do projeto (4 ocorrências nos sermões fechados).
- **R-v42-23** (§22): «Se alguém, mesmo dos outros bispos, escapava em palavras de maledicência,» → «Se alguém, mesmo dos outros bispos, deixava escapar palavras de maledicência,». «s’échappait en des paroles»: «escapar em palavras» não é português.
- **R-v42-24** (§23): «não tinham retenção nas suas palavras» → «não tinham comedimento nas suas palavras». «retenue» é comedimento; «retenção» é outra coisa.
- **R-v42-25** (§17): «semelhante (àquele) desse fariseu» → «semelhante (ao) desse fariseu». G-07: «(celui de)» → «(ao)», que se junta com o «desse».
- **R-v42-26** (§17): «enquanto uma pessoa se entreter em examinar» → «enquanto uma pessoa se entretiver em examinar». futuro do subjuntivo de «entreter»: «entretiver».
- **R-v42-27** (§6): «– Mas, direis, isso só se» → «– Mas, dir-me-eis, isso só se». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).
- **R-v42-28** (§9): «Mas, direis talvez,» → «Mas, dir-me-eis talvez,». «me direz-vous» → «dir-me-eis» (forma da casa; R-v43-15).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v43

**Decisões G:**

- G-01 «vós» no §7: confirmado. Não há marca de singular; o «vous» dos maldizentes é o do auditório.
- G-02 «aniquilada», lido pelo sentido: confirmado. Registrar em «Erros da edição lidos pelo sentido».
- G-03 «Marina/Marino»: confirmado.
- G-04 «leilões»: confirmado.
- G-05 «o senhor» dos religiosos ao abade: confirmado (6.2).
- G-06 «Mc 14,21» como a edição dá: confirmado. Registrar em «O que ficou como a edição dá».
- G-07 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (29):**

- **R-v43-01** (§1): «Ai, meus irmãos, não poderiam, ao contrário, censurar-nos de que falamos quase sempre mal, sobretudo quando falamos do nosso próximo?» → «Ai, meus irmãos, poderiam bem, ao contrário, censurar-nos de que falamos quase sempre mal, sobretudo quando falamos do nosso próximo.». R-L3-03: pergunta negativa que 1883 fecha com ponto («… de notre prochain.») toma o sentido afirmativo e guarda o ponto.
- **R-v43-02** (§1): «de nossos dias? Eis aqui.» → «de nossos dias? Ei-la.». «La voici» → «Ei-la», a forma da casa (87 «ei-lo», «ei-la», «ei-los» e «ei-las» nos sermões fechados; R-v41-02).
- **R-v43-03** (§1): «Qual é o meu intuito, meus irmãos? eis aqui.» → «Qual é o meu intuito, meus irmãos? ei-lo.». «le voici» → «ei-lo» (R-v41-02).
- **R-v43-04** (§4): «não saberia ele que é uma pecadora a que está aos seus pés» → «saberia bem que é uma pecadora a que está aos seus pés». R-L3-03: «est-ce qu’il ne connaîtrait pas … à ses pieds.» fecha com ponto; sentido afirmativo, como o «sciret utique» do Evangelho.
- **R-v43-05** (§6): «Maldiz-se quando se interpreta em má parte as boas ações» → «Maldiz-se quando se interpretam em má parte as boas ações». concordância da passiva com «se»: «as boas ações» é o sujeito.
- **R-v43-06** (§6): «procura voltá-las em má parte» → «procura tomá-las em má parte». «tourner en mauvaise part» → «tomar em má parte» (R-v42-02); «voltar em má parte» não é locução portuguesa.
- **R-v43-07** (§6): «para vos fazer ver.» → «para vos fazerdes ver.». «pour vous faire voir» é «para vos mostrardes»; «para vos fazer ver» lê-se «para vos mostrar algo».
- **R-v43-08** (§9): «tão jovem que era» → «jovem como era». «toute jeune qu’elle était»: «tão jovem que era» é decalque.
- **R-v43-09** (§9): «e antes que difamar essa impudica moça,» → «e, em vez de difamar essa impudica moça,». «plutôt que de diffamer»: «antes que difamar» não se diz em português.
- **R-v43-10** (§9): «recebe os golpes e os afrontamentos» → «recebe os golpes e as afrontas». «affronts» são afrontas; «afrontamento» é enfrentamento.
- **R-v43-11** (§10): «que se acusa falsamente» → «que são acusadas falsamente». «que l’on accuse faussement»: com «pessoas» por objeto, o «se» indeterminado sem concordância fica errado ou ambíguo (acusar-se a si mesmo).
- **R-v43-12** (§10): «quando achasse bom» → «logo que o achasse bom». «dès qu’il le trouverait bon»: o «dès» e o «le».
- **R-v43-13** (§10): «pedir bem ao bom Deus que sofra tudo isso por amor dele» → «pedir bem ao bom Deus para sofrer tudo isso por amor dele». «demander au bon Dieu de souffrir tout cela»: quem sofre é o caluniado, não Deus.
- **R-v43-14** (§10): «alegrar-nos por nossa causa» → «alegrar-nos quanto a nós». «nous réjouir par rapport à nous»: «por nossa causa» diz outra coisa.
- **R-v43-15** (§12): «– Mas, direis, quando é público» → «– Mas, dir-me-eis, quando é público». «me direz-vous» → «dir-me-eis» (79 ocorrências nos sermões fechados); o «me» faltava.
- **R-v43-16** (§12): «– Mas, direis, quando se diz a um amigo» → «– Mas, dir-me-eis, quando se diz a um amigo». como R-v43-15.
- **R-v43-17** (§12): «– Enganai-vos ainda;» → «– Enganais-vos ainda;». «Vous vous trompez encore» é indicativo; «enganai-vos» é imperativo.
- **R-v43-18** (§13): «“É preciso”, dizeis-lhes?» → «“É preciso”, dizeis-lhe?». «lui dites-vous» é singular (o ouvinte a quem se conta).
- **R-v43-19** (§15): «A só má língua do vizinho» → «Só a má língua do vizinho». «La seule mauvaise langue» → «só a má língua» (como R-v41-16).
- **R-v43-20** (§16): «o crime é ainda bem maior ir renovar» → «é crime ainda bem maior ir renovar». «le crime est encore bien plus grand d’aller renouveler»: em português o infinitivo não se prende a «o crime» sem «de»; a forma corrigida é sintaxe portuguesa.
- **R-v43-21** (§17): «Vede, a só calúnia que Amã fez» → «Vede, só a calúnia que Amã fez». como R-v43-19.
- **R-v43-22** (§18): «enfraquecestes a fé naqueles (que vos escutavam)» → «enfraquecestes a fé (naqueles que vos escutavam)». 6.5: 1883 supre «(ceux qui vous écoutaient)», e «naqueles» traduz o «ceux»; fica dentro do parêntese.
- **R-v43-23** (§18): «que fazia muito bom lar com o seu marido» → «que vivia em muito boa harmonia com o seu marido». «faisait bien bon ménage avec son mari»: «fazer bom lar» é decalque.
- **R-v43-24** (§20): «Mas, direis, como é preciso então fazer para reparar a reputação do seu próximo? eis aqui.» → «Mas, dir-me-eis, como é preciso então fazer para reparar a reputação do seu próximo? ei-lo.». como R-v43-15 e R-v43-03.
- **R-v43-25** (§20): «quanto é doloroso ir publicar» → «quanto é sensível ir publicar». «combien il est sensible»: «sensível», como em §10 deste sermão e na decisão G-03 de v40.
- **R-v43-26** (§20): «ou jamais céu!» → «ou nada de céu!». «ou jamais de ciel !»: «jamais céu» não se diz.
- **R-v43-27** (§20): «e (quase não há) quem repare» → «e (não há) quase ninguém que repare». 6.5: 1883 supre só «(il n’y en a)»; o «presque point» fica fora do parêntese, paralelo ao «quase ninguém que será salvo».
- **R-v43-28** (§22): «Mas, direis, que é preciso fazer quando se está numa companhia que maldiz? Eis aqui.» → «Mas, dir-me-eis, que é preciso fazer quando se está numa companhia que maldiz? Ei-lo.». como R-v43-15 e R-v43-03.
- **R-v43-29** (§23): «meus irmãos? Eis aqui.» → «meus irmãos? Ei-lo.». como R-v43-03.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v44

**Decisões G:**

- G-01 «te» e «vós» como o francês dá na apóstrofe à religião: confirmado (v40 G-02).
- G-02 «quantas más razões elas continham»: confirmado («raisons» são os ditos, as falas).
- G-03 «Vós, Pelágio»: confirmado. Os religiosos invocam em voz alta o defunto tido por santo, no registro da oração, que em português é «vós». É decisão do revisor para este caso, não regra nova: a fala comum a uma só pessoa continua «tu» (6.2).
- G-04 «tu» até o fim dos trechos com «mon ami»: confirmado.
- G-05 a alma ao Padre em «o senhor», o Padre à alma em «tu»: confirmado (6.2, deferência e sacerdote a penitente).
- G-06 «tu» do pároco à doente: confirmado (6.2).
- G-07 nomes e termos: confirmados.
- G-08 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (34):**

- **R-v44-01** (§2): «Mas, direis, que é então que pode» → «Mas, dir-me-eis, que é então que pode». «me direz-vous» → «dir-me-eis» (R-v43-15).
- **R-v44-02** (§4): «É verdade que não é possível determinar» → «É verdade que quase não é possível determinar». «il n’est guère possible»: o «guère» faltava.
- **R-v44-03** (§5): «isso não impediria que a vossa confissão seja um sacrilégio» → «isso não impediria que a vossa confissão fosse um sacrilégio». correlação de tempos: condicional pede imperfeito do subjuntivo.
- **R-v44-04** (§8): «Acusai-vos bem de ter trabalhado» → «Acusais-vos bem de ter trabalhado». «Vous vous accusez bien» é indicativo; «acusai-vos» é imperativo.
- **R-v44-05** (§8): «Acusai-vos bem de ter comido carne nos dias proibidos» → «Acusais-vos bem de ter comido carne nos dias proibidos». como R-v44-04.
- **R-v44-06** (§8): «Acusai-vos bem de ter comido carne; mas» → «Acusais-vos bem de ter comido carne; mas». como R-v44-04.
- **R-v44-07** (§8): «Acusai-vos bem de ter faltado» → «Acusais-vos bem de ter faltado». como R-v44-04.
- **R-v44-08** (§8): «Acusai-vos bem de ter tido distrações» → «Acusais-vos bem de ter tido distrações». como R-v44-04.
- **R-v44-09** (§8): «Acusai-vos bem de ter falado mal» → «Acusais-vos bem de ter falado mal». como R-v44-04.
- **R-v44-10** (§9): «Enganai-vos, a vossa confissão não vale nada.» → «Enganais-vos, a vossa confissão não vale nada.». «Vous vous trompez» é indicativo (como R-v43-17).
- **R-v44-11** (§10): «nos diz o Padre Lejeune, que o soube,» → «nos diz o Padre Lejeune, que eu o soube,». «que je l’ai appris»: sem o «eu», o verbo lê-se na terceira pessoa.
- **R-v44-12** (§10): «porque não se corrigem nada dos seus maus hábitos» → «porque não se corrigem de modo algum dos seus maus hábitos». «ne se corrigent nullement».
- **R-v44-13** (§11): «é muito fácil dá-la;» → «é muito fácil dar-vo-la;». «de vous la donner»: o «vous» faltava.
- **R-v44-14** (§13): «num jovem tão novo» → «num homem tão jovem». «dans un si jeune homme»: «jovem tão novo» é redundante.
- **R-v44-15** (§13): «Ai, meus irmãos, como esse pecado faz fazer más confissões, ou antes, como esse pecado conduz almas ao inferno!» → «Ai, meus irmãos, quantas más confissões esse pecado faz fazer, ou antes, quantas almas esse pecado conduz ao inferno!». «que ce péché fait faire de mauvaises confessions … que ce péché conduit d’âmes en enfer»: «que de» é «quantos» (como R-v42-16).
- **R-v44-16** (§15): «direi-vos contudo que» → «dir-vos-ei contudo que». futuro com pronome: mesóclise («dir-vos-ei»); «direi-vos» não é português.
- **R-v44-17** (§15): «porque falar-vos-ei dela talvez domingo; direi-vos só, de passagem,» → «porque vos falarei dela talvez domingo; dir-vos-ei só, de passagem,». depois de «porque» o pronome vem antes do verbo; e a mesóclise de R-v44-16.
- **R-v44-18** (§15): «Mas, direis, que é preciso fazer para tê-la?» → «Mas, dir-me-eis, que é preciso fazer para tê-la?». como R-v44-01.
- **R-v44-19** (§16): «mas (é preciso) aproximar-se tanto quanto se pode» → «mas (é preciso se) aproximar tanto quanto se pode». 6.5: 1883 supre «(il faut se)»; o pronome fica dentro do parêntese.
- **R-v44-20** (§17): «Não se deve contentar em acusar-se» → «Não é preciso contentar-se em acusar-se». «Il ne faut pas se contenter de s’accuser»: o «se» de «contentar-se» faltava.
- **R-v44-21** (§17): «depois, se a faltastes por negligência. Se a faltastes voluntariamente» → «depois, se faltastes a ela por negligência. Se faltastes a ela voluntariamente». «faltar a» rege preposição; «a faltastes» não se diz.
- **R-v44-22** (§17): «dizem-nas todas de través» → «dizem-na toda de través». «ils la disent tout de travers»: o «la» é a penitência.
- **R-v44-23** (§18): «mas digo que os a (quem) o confessor» → «mas digo que aqueles a (quem) o confessor». «ceux à (qui)»: «os a quem» não se diz.
- **R-v44-24** (§19): «Conta-se, pelo Padre João Romano, da Companhia de Jesus, que» → «Conta o Padre João Romano, da Companhia de Jesus, que». 6.3: «Il est rapporté par …», com autor, → «Conta o …» (v30, R-v39-01).
- **R-v44-25** (§19): «Morrendo a mãe,» → «Tendo morrido a mãe,». «La mère étant morte»: anterioridade.
- **R-v44-26** (§19): «que o Padre estava na admiração de encontrar» → «que o Padre estava admirado de encontrar». «était dans l’admiration»: decalque.
- **R-v44-27** (§19): «(por) confessá-la (foi)» → «(para a) confessar (foi)». 6.5: 1883 supre «(pour la)»; o pronome fica dentro do parêntese.
- **R-v44-28** (§19): «penas? perguntou-lhe o Padre.”» → «penas?” perguntou-lhe o Padre.». 6.4: a edição fecha a fala antes de «lui demanda le Père».
- **R-v44-29** (§20): «sobretudo quando se os conhece?» → «sobretudo quando são conhecidos?». «se os» não é português.
- **R-v44-30** (§20): «que se experimenta continuamente?» → «que se experimentam continuamente?». concordância da passiva com «se» («os remorsos»).
- **R-v44-31** (§22): «é digno de pena e em perigo de se condenar» → «é digno de pena e está em perigo de se condenar». o segundo membro precisa do verbo.
- **R-v44-32** (§24): «Ah! infeliz, acabais de vender o vosso Deus! Ide, ide, pérfido, traidor Judas, ide à mesa santa para consumar (a obra de) o vosso furor! ide dar-lhe a morte! Ah! se ouvísseis Jesus Cristo que vos brada do fundo do seu tabernáculo:» → «Ah! infeliz, acabas de vender o teu Deus! Vai, vai, pérfido, traidor Judas, vai à mesa santa para consumar (a obra do) teu furor! vai dar-lhe a morte! Ah! se ouvisses Jesus Cristo que te brada do fundo do seu tabernáculo:». 6.2: apóstrofe a um só («malheureux», «perfide, traître Judas», «mon fils») → «tu», como v42 G-01; e 6.5 «(a obra do)», com a contração dentro (R-v42-25).
- **R-v44-33** (§25): «acabamos de dizer? eis aqui.» → «acabamos de dizer? ei-lo.». «le voici» → «ei-lo» (R-v43-03).
- **R-v44-34** (§25): «não é preciso escutar nada, vamos confessá-los depressa;» → «não se deve escutar nada, depressa confessá-los;». «il ne faut rien écouter» é proibição (R-v42-10); «vite les avouer» é infinitivo, sem o «vamos» acrescentado.

**Veredito:** APROVADO PARA FECHAMENTO.

**Correção do revisor no fechamento (2026-12-22):** a correção R-v44-20
estava errada. «Il ne faut pas se contenter de s’accuser» é instrução, uma
proibição (lição 4; R-v42-10), e «Não é preciso» dizia «não há
necessidade». Com o verbo pronominal, a forma impessoal com «se» não serve;
o «nós» é o da frase anterior («que o sacerdote nos dá»).

- **R-v44-35** (§17): «Não é preciso contentar-se em acusar-se» → «Não nos
  devemos contentar em acusar-nos».
- **R-v44-36** (§17): «de ter faltado à sua penitência; mas» → «de ter
  faltado à nossa penitência; mas». O possessivo acompanha o «nós».

#### v45

**Decisões G:**

- G-01 mesóclise no futuro das promessas: confirmado.
- G-02 «isso vem de que»: confirmado. Aqui «de ce que» completa «venir de»; não é o causal da lição 5.
- G-03 «Santa Regina»: confirmado.
- G-04 «tu» do oficial ao menino: confirmado (6.2).
- G-05 «tu» de Jesus ao jovem: confirmado (6.2).
- G-06 → «Confessions» (R-v45-17). Título de obra fica como está (6.8).
- G-07 nomes: confirmados.
- G-08 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (20):**

- **R-v45-01** (§1): «da maneira como ele nos amou a si mesmo» → «da maneira como ele mesmo nos amou». «dont il nous a aimés lui-même»: «nos amou a si mesmo» lê-se «amou-se a si mesmo».
- **R-v45-02** (§2): «todos os que fizeram do dever observar bem» → «todos os que tiveram por dever observar bem». «se faire un devoir de»: «fazer do dever» não se diz.
- **R-v45-03** (§2): «aquele que faz do dever fazer tudo» → «aquele que tem por dever fazer tudo». como R-v45-02.
- **R-v45-04** (§5): «que só é feito para Deus, que só ele pode contentá-lo» → «que só é feito para Deus, o único que pode contentá-lo». «pour Dieu qui, seul, peut le contenter»: «que só ele pode» não liga o relativo.
- **R-v45-05** (§5): «Jesus Cristo nos empenha muito a desprezar» → «Jesus Cristo nos exorta muito a desprezar». «nous engage fort à»: «empenhar a» é decalque.
- **R-v45-06** (§6): «– Mas, direis talvez,» → «– Mas, dir-me-eis talvez,». «me direz-vous peut-être» → «dir-me-eis» (R-v43-15).
- **R-v45-07** (§6): «e que contam com tudo no seu trabalho e nos seus cuidados» → «e que contam para tudo com o seu trabalho e os seus cuidados». «qu’ils comptent pour tout sur leur travail»: contam com o trabalho para tudo.
- **R-v45-08** (§7): «fazei do dever observar bem» → «tende por dever observar bem». como R-v45-02.
- **R-v45-09** (§9): «ah! meus irmãos, eis aqui.» → «ah! meus irmãos, ei-lo.». «le voici» → «ei-lo» (R-v43-03).
- **R-v45-10** (§9): «sobre uma brasa de carvões acesos» → «sobre um braseiro de carvões acesos». «un brasier»: braseiro; «brasa» é um carvão só.
- **R-v45-11** (§9): «antes que faltar a eles» → «a faltar a eles». «préféré souffrir … plutôt que d’y manquer»: «preferir X a Y», como no começo do parágrafo («a violá-los»).
- **R-v45-12** (§12): «que o bom Deus queira bem permitir-nos» → «que o bom Deus se digne permitir-nos». «veuille bien nous permettre»: «vouloir bien» é dignar-se (como em v44 §13).
- **R-v45-13** (§12): «que esse mandamento só tem de doce e de consolador» → «que esse mandamento só tem o que é doce e consolador». «n’a rien que de doux et de consolant»: «só tem de doce» é decalque.
- **R-v45-14** (§14): «O terceiro mandamento só tem, pois, de consolador e de vantajoso para nós.» → «O terceiro mandamento só tem, pois, o que é consolador e vantajoso para nós.». como R-v45-13.
- **R-v45-15** (§20): «só vos preocupeis em perseverar» → «preocupai-vos somente em perseverar». «ne vous mettez en peine que de persévérer» é ordem afirmativa: imperativo («preocupai-vos»), não o subjuntivo das ordens negativas.
- **R-v45-16** (§24): «que tudo sacrificaram antes que violar as suas santas leis» → «que tudo sacrificaram em vez de violar as suas santas leis». «plutôt que de violer»: «antes que violar» não se diz (R-v43-09).
- **R-v45-17** (nota 12 (1893)): «S. Agostinho, Confissões, livro I, cap. 1.» → «S. Agostinho, Confessions, livro I, cap. 1.». G-06 e 6.8: o título da obra citada na nota fica como está.
- **R-v45-18** (nota 18 (1893)): «Vida dos Padres do deserto, t. I, p. 21.» → «Vie des Pères du désert, t. I, p. 21.». 6.8: o título da obra fica em francês, como em v42 nota 15 e nos sermões fechados (v15 nota 9; v36 nota 4).
- **R-v45-19** (nota 33 (1883)): «Pedido que lhe faz uma dama romana» → «Pergunta que lhe faz uma dama romana». «Demande … si elle serait sauvée» é pergunta, não pedido.
- **R-v45-20** (§15): «ordena aos amos e amas» → «ordena aos patrões e patroas». «maîtres et maîtresses» (da casa) → «patrões e patroas», forma da casa desde o v07.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v46

**Decisões G:**

- G-01 → «tu» (R-v46-02). Cristo fala a uma só pessoa num relato (6.2), como no §8, §12, §15 e §22 do mesmo sermão.
- G-02 → sentido afirmativo, com o «!» de 1883 (R-v46-12; R-L3-03).
- G-03 «tu» do anjo, de Jesus à mulher e ao doutor da lei: confirmado (6.2).
- G-04 «o senhor» dos carrascos a Policarpo e «tu» de Policarpo ao juiz: confirmado.
- G-05 → «bulício[^25]» (R-v46-24). A nota 25 de 1883 («Tumulte.») explica a palavra rara «brouard»; com «tumulto» no texto, a nota repetiria o texto (lição 7).
- G-06 «Quando o meu coração, ó meu Deus, for grande demais para vos amar»: confirmado, literal, como a edição dá.
- G-07 → as referências de Ribadeneira ficam em francês (R-v46-30 a R-v46-32), como no v37 (G-08 do v37). As notas em prosa são traduzidas e guardam o título («Vies des Saints», R-v46-33), como a «Vie des Saints» do P. Giry no v08.
- G-08 nomes: confirmados.
- G-09 Limitação registrada. Também ficam como a edição dá a nota 5 (Sl 107,24), a nota 24 (Mt 2,38) e a nota 27 (Pr 8,27); registrar em «O que ficou como a edição dá».

**Correções aplicadas pelo revisor (36):**

- **R-v46-01** (§2): «o que é adorar a Deus. Eis aqui.» → «o que é adorar a Deus. Ei-lo.». «Le voici» → «Ei-lo» (R-v43-03).
- **R-v46-02** (§3): «quero que sejais deste número» → «quero que sejas deste número». G-01 e 6.2: Cristo fala a uma só pessoa dentro de um relato: «tu», como no §8, §12, §15 e §22 do mesmo sermão.
- **R-v46-03** (§4): «adorar o bom Deus tão muitas vezes e de joelhos» → «adorar o bom Deus tantas vezes e de joelhos». «aussi souvent»: «tão muitas vezes» não se diz.
- **R-v46-04** (§4): «fazei do dever fazê-lo» → «tende por dever fazê-lo». «faites-vous un devoir de»: «fazer do dever» não se diz (R-v45-02).
- **R-v46-05** (§5): «uma parte da sua casa» → «uma parte do serviço da casa». «une partie de son ménage» é o serviço da casa, não a casa.
- **R-v46-06** (§5): «não esquece nenhum meio de no-la fazer fazer mal, ou faltar.» → «não esquece nenhum meio de fazer que a façamos mal, ou que faltemos a ela.». «de nous la faire faire mal, ou manquer»: «no-la fazer fazer mal» é decalque; «fazer que» com subjuntivo.
- **R-v46-07** (§7): «um ato de fé, o mais vivo que nos for possível» → «um ato de fé, a mais viva que nos for possível». «la plus vive» concorda com «foi», não com «acte».
- **R-v46-08** (§7): «que quer nos suportar na sua santa presença» → «que se digna suportar-nos na sua santa presença». «qui veut bien nous souffrir»: «vouloir bien» é dignar-se (R-v45-12).
- **R-v46-09** (§8): «já que quis morrer por nós» → «já que se dignou morrer por nós». «puisqu’il a bien voulu mourir»: como R-v46-08.
- **R-v46-10** (§8): «quão bom foi de nos fazer nascer» → «quão bom foi em nos fazer nascer». «combien il a été bon de»: «bom de» é decalque.
- **R-v46-11** (§8): «Esse só pensamento, meus irmãos,» → «Só esse pensamento, meus irmãos,». «Cette seule pensée» → «só esse pensamento» («só a X», R-v43-19).
- **R-v46-12** (§10): «Quando amamos alguém, não temos um grande prazer em conversar» → «Quando amamos alguém, temos bem grande prazer em conversar». G-02 e R-L3-03: pergunta negativa que 1883 fecha com «!»: sentido afirmativo, e o «!» fica.
- **R-v46-13** (§11): «como isso se faz, eis aqui.» → «como isso se faz, ei-lo.». «le voici» → «ei-lo».
- **R-v46-14** (§11): «Se fazemos alguma esmola» → «Se damos alguma esmola». «faire l’aumône» → «dar esmola» (forma da casa).
- **R-v46-15** (§12): «pela só vista da minha beleza» → «só pela vista da minha beleza». «par la seule vue» → «só pela vista».
- **R-v46-16** (§12): «que vida feliz levaríamos preparando o céu!» → «que vida feliz levaríamos preparando-nos o céu!». «en nous préparant le ciel»: faltava o pronome.
- **R-v46-17** (§13): «outra coisa que Deus só» → «outra coisa senão Deus só». «autre chose que»: «outra coisa que» é decalque.
- **R-v46-18** (§13): «se tivesse caído entre as suas mãos?» → «se tivesse caído entre as mãos deles?». «entre leurs mains»: as mãos dos hereges; «as suas» lia-se as de São Domingos.
- **R-v46-19** (§14): «nós que parecemos fazer uma espécie de prazer de ofendê-lo» → «nós que parecemos ter uma espécie de prazer em ofendê-lo». «nous faire une espèce de plaisir de»: decalque, como «fazer do dever».
- **R-v46-20** (§20): «que lhe somos reconhecidos de todos os seus benefícios» → «que lhe somos reconhecidos por todos os seus benefícios». «reconnaissants de»: em português, «reconhecido por».
- **R-v46-21** (§20): «foram mais reconhecidos dos menores benefícios» → «foram mais reconhecidos pelos menores benefícios». como R-v46-20.
- **R-v46-22** (§20): «que se pôs no seu seguimento, como um cordeiro» → «que se pôs a segui-lo, como um cordeiro». «se mit à sa suite»: o leão passou a segui-lo.
- **R-v46-23** (§22): «Jesus Cristo lhe respondeu, eis aqui:» → «Jesus Cristo lhe respondeu, ei-lo:». «le voici» → «ei-lo».
- **R-v46-24** (§22): «deixado o tumulto[^25] do século» → «deixado o bulício[^25] do século». G-05 e lição 7: a nota 25 de 1883 («Tumulte.») explica a palavra rara «brouard»; com «tumulto» no texto a nota repete; «bulício» dá o sentido da nota com palavra própria, e a nota continua a explicá-la.
- **R-v46-25** (§26): «Mas, direis em terminando» → «Mas, dir-me-eis em terminando». «me direz-vous» → «dir-me-eis».
- **R-v46-26** (§26): «antes que deixar de amá-lo» → «em vez de deixar de amá-lo». «plutôt que de cesser»: «antes que + infinitivo» não se diz (R-v43-09).
- **R-v46-27** (§26): «antes que ofendê-lo.» → «a ofendê-lo.». «ont préféré souffrir … plutôt que de l’offenser»: «preferir X a Y» (R-v45-11).
- **R-v46-28** (§27): «capazes de tais torpezas» → «capazes de tais horrores». «telles horreurs» → «tais horrores».
- **R-v46-29** (§29): «Eis aqui, meus irmãos. É se pensamos» → «Ei-los, meus irmãos. É se pensamos». «Les voici» → «Ei-los» (os sinais).
- **R-v46-30** (nota 9 (1893)): «RIBADENEIRA, em 26 de agosto.» → «RIBADENEIRA, au 26 août.». G-07 e 6.8: a referência da obra fica em francês, como no v37 («au 13 octobre», G-08 do v37).
- **R-v46-31** (nota 14 (1893)): «RIBADENEIRA, em 4 de agosto.» → «RIBADENEIRA, au 4 août.». como R-v46-30.
- **R-v46-32** (nota 18 (1893)): «RIBADENEIRA, em 26 de janeiro.» → «RIBADENEIRA, au 26 Janvier.». como R-v46-30.
- **R-v46-33** (nota 10 (1893)): «Ver as Vidas dos Santos por Ribadéneira nesse dia.» → «Ver as Vies des Saints por Ribadéneira nesse dia.». 6.8: o título da obra fica como está, numa nota traduzida, como a «Vie des Saints» do P. Giry no v08.
- **R-v46-34** (nota 13 (1893)): «Conf. liv. X, cap. XXVII.» → «Conf. lib. X, cap. XXVII.». 6.8: a abreviatura latina da referência fica como está («lib.»).
- **R-v46-35** (nota 26 (1893)): «Vida dos Padres do deserto, t. 1º, p. 42.» → «Vie des Pères du désert, t. 1º, p. 42.». 6.8: o título da obra fica em francês (v15 nota 9; v36 nota 4).
- **R-v46-36** (§28): «os amos e amas devem» → «os patrões e patroas devem». «maîtres et maîtresses» (da casa) → «patrões e patroas», forma da casa desde o v07.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v47

**Decisões G:**

- G-01 epígrafe em «vós» e §1 em «tu»: confirmado (ponto de atenção 1 do ciclo 4).
- G-02 «tu» entre Jesus e o doutor da lei: confirmado (6.2).
- G-03 «tu» nos dois, o solitário e o pobre: confirmado (6.2; não há «vós» entre personagens). Perde-se o contraste «vous»/«tu» do francês; registrar.
- G-04 → «tu» (R-v47-10, R-v47-11). O predicado no singular («un hypocrite», «un misérable», «content») marca o singular, como o «mon ami».
- G-05 «Mt 17,40» e «Tg 2,2-3» como a edição dá: confirmado. «1O» da camada francesa (letra O no lugar do zero) lido «10» pelo sentido; registrar em «Erros da edição lidos pelo sentido». A camada francesa não muda.
- G-06 nomes: confirmados.
- G-07 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (26):**

- **R-v47-01** (§10): «aniquilaria antes os céus a deixá-la perecer» → «aniquilaria antes os céus do que deixá-la perecer». «plutôt … que de la laisser périr»: com «antes», «do que»; «a» só cabe com «preferir».
- **R-v47-02** (§11): «Perguntais-nos o que somos, eis aqui:» → «Perguntais-nos o que somos, ei-lo:». «le voici» → «ei-lo».
- **R-v47-03** (§11): «ninguém fala mal de outro, e ninguém faz mal.» → «ninguém fala mal de outro, e ninguém faz mal a outro.». «personne ne se dit du mal, et personne ne s’en fait»: o recíproco vale para as duas orações.
- **R-v47-04** (§11): «Ouvi-me, eis aqui.» → «Ouvi-me, ei-lo.». «le voici» → «ei-lo».
- **R-v47-05** (§11): «já não se pode ver, suportar-se juntos» → «já não se podem ver, suportar-se juntos». «l’on ne peut plus se voir»: faltava o recíproco («não se podem ver»).
- **R-v47-06** (§11): «não vos afastareis tanto deles como estais de Deus» → «não vos afastareis tanto deles quanto estais afastados de Deus». «aussi loin d’eux que vous l’êtes de Dieu»: o «l’» retoma «éloignés».
- **R-v47-07** (§11): «pois nisso não há nada a mais que os pagãos» → «pois nisso não há nada mais do que nos pagãos». «il n’y a rien de plus que les païens»: a comparação é com o que há nos pagãos.
- **R-v47-08** (§11): «– “Mas, direis, como devemos, pois, amar o nosso próximo?” Eis aqui.» → «– “Mas, dir-me-eis, como devemos, pois, amar o nosso próximo?” Ei-lo.». «me direz-vous» → «dir-me-eis»; «Le voici» → «Ei-lo».
- **R-v47-09** (§12): «disse-lhe o solitário, me ofendes, asseguro-te» → «disse-lhe o solitário, ofendes-me, asseguro-te». começo de oração: ênclise, como no resto do sermão («asseguro-te», «perdoo-te»).
- **R-v47-10** (§13): «Ide ver, ide, infelizes, não sois senão um hipócrita, não tendes senão uma falsa religião, que, com tudo o que fazeis de bem, vos conduzirá ao inferno.» → «Vai ver, vai, infeliz, não és senão um hipócrita, não tens senão uma falsa religião, que, com tudo o que fazes de bem, te conduzirá ao inferno.». G-04 e 6.2: apóstrofe a um só («malheureux», «un hypocrite»): «tu», do «Allez voir» até o fim da frase.
- **R-v47-11** (§14): «Ah! infeliz, dizei antes que não tendes caridade, e que não sois senão um miserável, que só amais os que (entram) nos vossos sentimentos ou nos vossos interesses, que em nada vos contradizem, e que vos lisonjeiam pelas vossas boas obras, que gostam de vos agradecer os vossos benefícios e que vos pagam com reconhecimento. Fareis tudo por esses, não receais sequer privar-vos do vosso necessário para aliviá-los; mas, se vos desprezam ou pagam com ingratidão, já não os amais, já não quereis vê-los, fugis das suas companhias; estais contente de cortar as conversas que tendes com eles.» → «Ah! infeliz, dize antes que não tens caridade, e que não és senão um miserável, que só amas os que (entram) nos teus sentimentos ou nos teus interesses, que em nada te contradizem, e que te lisonjeiam pelas tuas boas obras, que gostam de te agradecer os teus benefícios e que te pagam com reconhecimento. Farás tudo por esses, não receias sequer privar-te do teu necessário para aliviá-los; mas, se te desprezam ou pagam com ingratidão, já não os amas, já não queres vê-los, foges das suas companhias; estás contente de cortar as conversas que tens com eles.». G-04 e 6.2: apóstrofe a um só («malheureux», «un misérable», «content»): «tu» do «Ah! infeliz» até «com eles».
- **R-v47-12** (§15): «“Ainda que desse todo o meu bem aos pobres, ainda que fizesse milagres ressuscitando os mortos, diz ele, se não tenho» → «“Ainda que, nos diz ele, desse todo o meu bem aos pobres, ainda que fizesse milagres ressuscitando os mortos, se não tenho». «Quand, nous dit-il, je donnerais»: o inciso fica onde o francês o põe, com o «nos».
- **R-v47-13** (§15): «julga-as, condena-as, volta-as para o mal» → «julga-as, condena-as, toma-as em má parte». «elle les tourne en mal» → «toma-as em má parte» (R-v42-02).
- **R-v47-14** (§15): «– Mas, direis, há muitas vezes» → «– Mas, dir-me-eis, há muitas vezes». «me direz-vous» → «dir-me-eis».
- **R-v47-15** (§16): «Via-se correr pelas estalagens» → «Viam-no correr pelas estalagens». «On le voyait courir»: faltava o pronome.
- **R-v47-16** (§17): «– Mas, direis, o seu caráter» → «– Mas, dir-me-eis, o seu caráter». «me direz-vous» → «dir-me-eis».
- **R-v47-17** (§17): «É o ordinário que os piores creiam» → «É comum que os piores creiam». «C’est l’ordinaire que»: «é o ordinário» é decalque.
- **R-v47-18** (§17): «não sereis senão um hipócrita e não um bom cristão» → «não sereis senão hipócritas e não bons cristãos». 6.2: volta ao «vós» com «M.F.»; o singular do francês vai para o plural (como «damnés» na frase seguinte).
- **R-v47-19** (§17): «essa virtude só parece nos assegurar o céu» → «só essa virtude parece nos assegurar o céu». «cette vertu seule» → «só essa virtude» (R-v43-19).
- **R-v47-20** (§18): «a sua vida não tinha nada que o tranquilizasse» → «a sua vida não tinha quase nada que o tranquilizasse». «n’avait guère de quoi»: «guère» é «quase nada», não «nada».
- **R-v47-21** (§19): «seríeis condenado. Contudo» → «seríeis condenados. Contudo». 6.2: em «vós», antes do «mon ami», o particípio vai para o plural.
- **R-v47-22** (nota 11 (1893)): «Vida dos Padres do deserto, t. IV, p. 23.» → «Vie des Pères du désert, t. IV, p. 23.». 6.8: o título da obra fica em francês; o resto da nota é traduzido, como o subtítulo «– São Macário do Egito» no v26.
- **R-v47-23** (nota 13 (1893)): «Vida dos Padres do deserto, t. VIII, p. 244,» → «Vie des Pères du désert, t. VIII, p. 244,». como R-v47-22.
- **R-v47-24** (nota 14 (1893)): «Vida dos Padres do Deserto, t. VIII, p. 165.» → «Vie des Pères du Désert, t. VIII, p. 165.». como R-v47-22, com a maiúscula da edição.
- **R-v47-25** (nota 16 (1893)): «Vida dos Padres do deserto, t. IV, p. 49.» → «Vie des Pères du désert, t. IV, p. 49.». como R-v47-22.
- **R-v47-26** (§8): «amos e amas a isso» → «patrões e patroas a isso». «maîtres et maîtresses» (da casa) → «patrões e patroas», forma da casa desde o v07.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v48

**Decisões G:**

- G-01 «vós» no §18: confirmado.
- G-02 «patrões e patroas»: confirmado (forma da casa desde o v07). A mesma forma foi aplicada pelo revisor no v39, v45, v46 e v47.
- G-03 «o Creio em Deus», «o Confesso a Deus», «o Um só Deus»: confirmado.
- G-04 «vós» no §12: confirmado.
- G-05 → «em artigo de morte» (R-v48-12, R-v48-22), a locução portuguesa.
- G-06 o parêntese aberto sem fecho, como a edição dá: confirmado (ponto de atenção 4 do ciclo 4).
- G-07 «2Pd 2,2» como a edição dá: confirmado. A citação do §11 é o provérbio que 2Pd 2,22 retoma de Pr 26,11 (de memória, sem texto aberto). Também ficam como a edição dá a nota 4 (Ex 30,18) e a nota 9 (Lc 21,19); registrar em «O que ficou como a edição dá».
- G-08 nomes: confirmados.
- G-09 Limitação registrada; o revisor comparou as referências de memória, sem texto aberto.

**Correções aplicadas pelo revisor (29):**

- **R-v48-01** (§1): «que talvez nunca rezaram a Deus» → «que talvez nunca tenham rezado a Deus». subjuntivo depois de «talvez» (R-v35-06).
- **R-v48-02** (§4): «os nossos pecados são perdoados, apagados como se» → «os nossos pecados são tão perdoados, tão apagados como se». «aussi remis, aussi effacés que si»: faltava o «tão» da comparação.
- **R-v48-03** (§4): «“Eu vos absolvo”» → «“Eu te absolvo”». 6.2: o sacerdote fala a um só penitente; é também a forma da absolvição em português («Ego te absolvo»).
- **R-v48-04** (§5): «recusar a absolvição, eis aqui:» → «recusar a absolvição, ei-lo:». «le voici» → «ei-lo».
- **R-v48-05** (§5): «como desejáveis, seríeis condenado.» → «como desejáveis, seríeis condenados.». 6.2: em «vós» ao auditório, o particípio vai para o plural (como «absolvidos ou mandados embora»).
- **R-v48-06** (§6): «para não (o) saber» → «para (não) o saber». 6.5: o parêntese guarda a palavra que 1883 supriu, «(point)»; o «le» já está no texto (como «(não) lha queres fazer», DIARIO).
- **R-v48-07** (§9): «tomou o pão, o abençoou, mudou-o» → «tomou o pão, abençoou-o, mudou-o». ênclise no começo da oração, como em «mudou-o».
- **R-v48-08** (§10): «esse só pecado condenará» → «só esse pecado condenará». «ce seul péché» → «só esse pecado» (R-v43-19).
- **R-v48-09** (§11): «Que se segue de todas essas resoluções? Eis aqui:» → «Que se segue de todas essas resoluções? Ei-lo:». «Le voici» → «Ei-lo».
- **R-v48-10** (§11): «estar pronto a sofrer tudo antes que recair» → «estar pronto a sofrer tudo em vez de recair». «plutôt que de retomber»: «antes que + infinitivo» não se diz (R-v43-09).
- **R-v48-11** (§12): «mas não lhes querer mal, nem dizê-lo;» → «mas não lhes querer mal, nem dizer mal delas;». «ni en dire» é «nem dizer mal delas»; «nem dizê-lo» mudava o sentido.
- **R-v48-12** (§13): «uma pessoa que está no artigo da morte» → «uma pessoa que está em artigo de morte». G-05: «à l’article de la mort» → «em artigo de morte», a locução portuguesa (do latim «in articulo mortis»).
- **R-v48-13** (§17): «Vós mesmos o sabeis só demais.» → «Vós mesmos o sabeis bem demais.». «Vous ne le savez que trop»: «só demais» é decalque.
- **R-v48-14** (§17): «da qual, talvez, nunca saireis» → «da qual, talvez, nunca saiais». subjuntivo depois de «talvez».
- **R-v48-15** (§17): «do que recusá-la a vós, quando» → «do que recusar-vo-la, quando». «de vous la refuser»: os dois pronomes juntos, como «vo-la recusa» no §5.
- **R-v48-16** (§17): «ainda que era Deus, senhor da graça» → «Deus como era, senhor da graça». «tout Dieu qu’il était»: «ainda que era» não se diz; «Deus como era» (R-v43-08).
- **R-v48-17** (§17): «Como é infeliz para um sacerdote e para um penitente,» → «Que desgraça é para um sacerdote e para um penitente,». «Qu’il est malheureux pour»: é a coisa que é desgraçada, não a pessoa.
- **R-v48-18** (§17): «diz ao penitente: Eu vos absolvo, Jesus Cristo diga:» → «diz ao penitente: Eu te absolvo, Jesus Cristo disser:». como R-v48-03; e «se … disser», o futuro do subjuntivo que o «se» pede.
- **R-v48-19** (§18): «Tudo isso é bem verdade, direis;» → «Tudo isso é bem verdade, dir-me-eis;». «me direz-vous» → «dir-me-eis».
- **R-v48-20** (§18): «recebestes bem um tal,» → «o senhor recebeu bem um tal,». 6.2 e R-v28-01: o fiel fala ao pregador: «o senhor», como o outro pecador no mesmo parágrafo («Se o senhor é tão difícil»).
- **R-v48-21** (§18): «se ele faz mal, não é preciso escutá-lo.» → «se ele faz mal, não se deve escutá-lo.». «il ne faut pas l’écouter» é proibição: «não se deve».
- **R-v48-22** (§18): «É no artigo da morte?» → «É em artigo de morte?». como R-v48-12.
- **R-v48-23** (§18): «tenho outra coisa a fazer que correr os caminhos» → «tenho outra coisa a fazer senão correr os caminhos». «autre chose à faire que de courir»: «outra coisa … que» é decalque (R-v46-17).
- **R-v48-24** (§18): «Que mal fiz eu tanto? – Irás» → «Que mal tão grande fiz eu, pois? – Irás». «Quel mal ai-je donc tant fait ?»: «fiz eu tanto» não se diz; e faltava o «donc».
- **R-v48-25** (§18): «– Mas, direis, já são tantas vezes» → «– Mas, dir-me-eis, já são tantas vezes». «me direz-vous» → «dir-me-eis».
- **R-v48-26** (§18): «– Mas, dizes, que mal fiz eu tanto?» → «– Mas, dizes, que mal tão grande fiz eu, pois?». como R-v48-24.
- **R-v48-27** (§19): «aonde iremos em breve um e outro» → «onde estaremos em breve um e outro». «où nous serons bientôt»: o verbo é estar, não ir.
- **R-v48-28** (§19): «– Mas, direis, quando é, pois,» → «– Mas, dir-me-eis, quando é, pois,». «me direz-vous» → «dir-me-eis».
- **R-v48-29** (nota 8 (1893)): «At 1,3, 9.» → «At 1,3.9.». versículos separados por ponto, como nos sermões fechados («Rs 21,19.23», «Dt 32,13.14»).

**Veredito:** APROVADO PARA FECHAMENTO.

### Revisão (lote v49 a v58) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO, os dez, com as 186 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os dez sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase ou parágrafo omitido na leitura;
- os parênteses de 1883 estão nos dois lados, bloco por bloco;
- as notas estão inteiras;
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos dez,
  `verificar-espec` e `verificar-diario` em 0 nos dez, 690 testes e 0
  falhas, um commit por sermão.

O lote saiu mais limpo que o do ciclo 4 (186 correções contra 252), e as
lições do ciclo 4 pegaram: os 15 «me direz-vous» saíram «dir-me-eis», os
dois «Eh quoi !» saíram «Como,», e só duas negativas que afirmam
escaparam. As correções
são de tratamento entre personagens, de número no «vós» ao auditório, de
formas da casa, do «se» indeterminado com pronome oblíquo, de sentidos do
francês mal lidos e das notas. As mais frequentes viram as lições abaixo.

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, sermão por
sermão, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-vNN-xx (revisor): …». Depois da aplicação, o revisor acertou o
trecho «traducao» de 34 dúvidas que citavam o texto corrigido, anotando na
própria dúvida «[«traducao» acertada por R-…]»: v49 (2), v50 (6), v51 (2),
v52, v53 (2), v54 (6), v55 (5), v56, v57 (5) e v58 (4). Os avisos de
`medir-rascunho` continuaram os mesmos, todos com exame. Com isso,
`medir-rascunho` sem erro e `verificar-espec` em 0 nos dez.

**Correção de motivo, antes do fechamento.** Quatro correções do v58
(R-v58-01, -02, -03 e -06) chamavam «fazer fazer» de decalque. Os sermões
fechados guardam «fazer fazer» 13 vezes, quando o segundo verbo é o da
locução («fazer a Páscoa», «fazer o bem»). As correções ficam, porque ali o
objeto é «sacrilégios», «confissões sacrílegas» e «abraços», que não formam
locução com «fazer»; os motivos foram reescritos na especificação. Pela
mesma razão ficam «fazer fazer o seu purgatório» (v49) e «fazer fazer o
bem» (v51).

**Correção do revisor, depois da aplicação.** A correção R-v58-24 voltava
ao francês o título do sermão do Padre Lejeune na nota 7 do v58 («Sermon
LIV, De la luxure»). Estava errada: o ponto de atenção 7 do ciclo 5 manda
traduzi-lo, como no v46 nota 23 («Sermão XLV, Do amor de Deus») e no v48
nota 6. O tradutor tinha acertado. A correção foi retirada do rascunho e da
especificação antes do fechamento, e a dúvida da nota voltou ao texto
entregue.

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes contra um texto bíblico aberto. O
revisor as comparou de memória com a Vulgata. As referências que parecem
erradas ficam como a edição dá, e cada caso está nas decisões G de seu
sermão.

#### Lições para o lote seguinte

Valem para o ciclo 6 e não substituem as do ciclo 4. Os exemplos são deste
lote.

1. **Tratamento entre personagens** (6.2; R-L3-01): o «vous» a uma só
   pessoa dentro de um relato é «tu», e não há «vós» entre personagens.
   Escapou em sete sermões. Vale também:
   - do santo ou do mártir ao juiz, ao governador, ao prefeito: André a Egeu
     (v49), Januário ao governador (v50), Inês e Potamiena (v55), como
     Policarpo no v46;
   - do santo à mulher que o tenta: Pafnúcio a Tais (v52), Martiniano (v58);
   - de Deus ou do profeta a uma pessoa: a irmã de Moisés (v57), o profeta a
     Acab (v50);
   - entre reis, entre amigos, dos rebeldes a Moisés: Josafá e Acab (v50),
     o amigo a São Domingos (v53), Coré a Moisés (v57).

   «o senhor» fica só nas deferências da lista: o governador ao bispo
   (v50), os solitários a Eucaristo (v54), o leigo ao padre, o servo ao
   senhor.
2. **Número no «vós» ao auditório** (esclarece a lição 5 do ciclo 4): o
   predicado nominal no singular («un hypocrite», «un menteur», «un
   misérable») e o vocativo («malheureux», «mon ami») são marca de
   singular. O adjetivo ou particípio que só concorda com o «vous»
   («fâché», «fatigué», «indigné», «esclave», «vous-même») não é: dito ao
   auditório, sem vocativo, vai para o plural, «estais pesarosos»,
   «ficaríeis indignados», «vós mesmos» (v54 §18; v57 §3, §10, §25; v58
   §16; R-v47-21, R-v48-05, R-v34-04).
3. **Formas da casa** (já nas lições do ciclo 4, e escaparam de novo):
   - «plutôt que de» + infinitivo → «em vez de»: sete vezes (v53, v54, v55,
     v56);
   - «Le/La voici», «la voilà» → «Ei-lo/Ei-la»: seis vezes (v51, v55, v56,
     v58);
   - «s’il vous plaît» → «se vos apraz» (v50, v54, v55); «faire l’aumône» →
     «dar esmola» (v54); «faire attention» → «prestar atenção» (v50).
4. **O «se» indeterminado com pronome oblíquo** (R-v41-09): «se os
   lisonjeia», «se o ama», «se os instruía», «se a vê», «se o encontra»
   (v52, v53, v54, v56, v57). Use a 3ª pessoa do plural («os instruíam») ou
   a 1ª («o encontramos»).
5. **Perguntas e pontuação de 1883:**
   - a negativa que 1883 fecha com ponto afirma (R-L3-03): escapou duas
     vezes (v53 §19, v55 §1);
   - o espelho: a positiva que 1883 fecha com ponto nega (R-v55-19);
   - o «?» de 1883 numa exclamação fica (v53 G-05);
   - o ponto que falta e o ponto e vírgula que separa o aposto ou a relativa
     do seu nome se acertam e vão em «Erros da edição lidos pelo sentido»
     (v54 §14, v55, v58 §25 e §26).
6. **A inversão que vale condicional:** «Est-elle venue à bout de…, elle
   voudrait», «Un père donne-t-il…, vous voyez» → «Se conseguiu…», «Se um
   pai dá…» (R-v56-06, R-v57-16). Sem o «se», o português afirma o fato.
7. **Sentidos do francês:**
   - «que tu es bonne !» dito por ironia: «como és ingênua» (v56, v57);
   - «avec peine»: «a custo»; «prévenir»: «antecipar-se»; «éprouver»:
     «pôr à prova»; «dans le vin»: «embriagado»;
   - «combien de temps une telle reste à se confesser» é a duração da
     confissão (v57 §14), e «ils en disent du mal à celui qui a fait
     l’aumône» fala mal do pobre ao benfeitor (v57 §14).
8. **Decalques:** «il n’y a sorte de… que» → «não há… que» (v57, v58);
   «plus à craindre» → «mais temível»; «redoubler de» → «redobrar»; «ne …
   que trop» → «bem demais» (v57, v58; R-v48-13); «Dans les uns» → «Em
   alguns»; «tout en sang» → «ensanguentado»; «faire faire» com objeto que
   não forma locução → «fazer cometer», «levar a» (v58).
9. **Notas** (6.8):
   - o título da obra citada como fonte fica como a edição dá; a citação da
     Suma também, «IIa IIæ, qu. XXXVI, art. 1.» (v57): só as referências
     bíblicas se normalizam. O título do sermão do Padre Lejeune se traduz,
     como no v46 e no v48 (ponto de atenção 7; v58 nota 7);
   - o livro que o sermão recomenda para leitura se traduz: «a Imitação de
     Nosso Senhor Jesus Cristo», «a Vida dos santos» (v58 G-05);
   - a marca francesa do ordinal se adapta, como «t. Ier» → «t. I»: «Hom.
     2e» → «Hom. 2ª» (v58 G-07);
   - o «I REG.» da Vulgata é «1Rs», como nos sermões fechados (v57).

#### v49

**Decisões G:**

- G-01 → «tu» (R-v49-01, R-v49-02). 6.2: o mártir ao juiz fala em «tu»; a deferência «o senhor» não vale aqui (Policarpo ao juiz, v46 G-04).
- G-02 «senhor» para «maître» (Lc 16,8): confirmado.
- G-03 «meu amigo» sem trecho em «tu»: confirmado; nenhuma forma de 2ª pessoa o segue.
- G-04 «tu» no discurso do §16: confirmado (R-v27-01).
- G-05 «para dizer melhor»: confirmado. Há precedente (v05, v28), como também «ou antes» (v08, v09, v23).
- G-06 nomes: confirmados.
- G-07 Limitação registrada.
- Sem pergunta: no §18, «o senhor» entre o sacerdote e o comerciante («monsieur»): aceito.

**Correções aplicadas pelo revisor (7):**

- **R-v49-01** (§5): «vós vos cansareis mais cedo de me fazer sofrer do que eu de sofrer.» → «tu te cansarás mais cedo de me fazer sofrer do que eu de sofrer.». G-01 e 6.2: o «vous» de um santo a uma só pessoa dentro de um relato é «tu»; não há «vós» entre personagens (R-L3-01), e a deferência «o senhor» não vale do mártir ao juiz (São Policarpo ao juiz, v46 G-04).
- **R-v49-02** (§5): «“Ó Egeu, que vindes fazer aqui? Se vindes para aprender a conhecer Jesus Cristo, bem, vinde; mas se vindes para me fazer desatar, não vades mais longe, sabei que não o conseguireis» → «“Ó Egeu, que vens fazer aqui? Se vens para aprender a conhecer Jesus Cristo, bem, vem; mas se vens para me fazer desatar, não vás mais longe, sabe que não o conseguirás». como R-v49-01.
- **R-v49-03** (§7): «o que talvez nunca acontecerá» → «o que talvez nunca aconteça». «talvez» antes do verbo pede o subjuntivo (como «talvez me digais», ciclo 4).
- **R-v49-04** (§9): «como o tendes crido» → «como o crestes». «comme vous l’avez cru»: o passé composé é um fato acabado; «tendes crido» diz repetição até agora.
- **R-v49-05** (§14): «se uma vez se tivesse provado as doçuras e as consolações» → «se uma vez se tivessem provado as doçuras e as consolações». concordância da passiva com «se»: o sujeito é «as doçuras e as consolações».
- **R-v49-06** (§16): «e vós o vereis» → «e ides vê-lo». «et vous allez le voir»: o futuro próximo, como «como ides ver» do §2; o «vós» enfático não está no francês.
- **R-v49-07** (nota 19 (1893)): «ver em Ribadeneira as vidas» → «ver em Ribadéneira as vidas». o nome fica com a grafia de cada nota (ponto 5 do ciclo 5): a nota 19 imprime «Ribadéneira», como a nota 7.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v50

**Decisões G:**

- G-01 → «tu» do santo ao governador (R-v50-01); «o senhor» do governador ao bispo (R-v50-02), deferência.
- G-02 → «náusea» (R-v50-08, R-v50-10).
- G-03 «o vosso caminho de sempre» e «o ritmo do mundo»: confirmados.
- G-04 → «fica-te bem vir» (R-v50-13), que guarda a ironia.
- G-05 «tu» desde «Eis-te, pois, chegado à velhice»: confirmado.
- G-06 «senhor» para «maître»: confirmado.
- G-07 nomes: confirmados.
- G-08 Limitação registrada.
- Sem pergunta: no §14, Josafá a Acab, o profeta a Acab e o profeta a Josafá estavam em «vós». 6.2 → «tu» (R-v50-14, -15, -16, -18).

**Correções aplicadas pelo revisor (21):**

- **R-v50-01** (§5): «“Vós, disse ao governador, sois deste mundo que Jesus Cristo amaldiçoou.”» → «“Tu, disse ao governador, és deste mundo que Jesus Cristo amaldiçoou.”». G-01 e 6.2: o santo a uma só pessoa dentro de um relato fala em «tu» (como Santo André a Egeu, R-v49-01, e São Policarpo ao juiz, v46 G-04).
- **R-v50-02** (§5): «“Vós que adorais o Deus todo-poderoso, rogai-lhe, pois, por mim,» → «“O senhor, que adora o Deus todo-poderoso, rogue-lhe, pois, por mim,». G-01 e 6.2: o leigo ao bispo, em tom suplicante, é deferência, «o senhor» (como os carrascos a São Policarpo, v46 G-04).
- **R-v50-03** (§5): «só o inferno o podia ter-lhe inspirado» → «só o inferno podia ter-lhe inspirado». o «o» repete o objeto e embaraça a frase; «que l’enfer seul avait pu le lui inspirer».
- **R-v50-04** (§5): «fosse desgraçado pelo imperador» → «caísse em desgraça junto do imperador». «disgracié»: perder o favor do imperador; «desgraçado» diz «infeliz».
- **R-v50-05** (§6): «abri-nos, por favor, os olhos da alma» → «abri-nos, se vos apraz, os olhos da alma». 6.2: «s’il vous plaît», dito a Deus, → «se vos apraz» (v10, v14, v15).
- **R-v50-06** (§7): «fazem-se mesmo glória de ser» → «fazem mesmo glória de ser». «se font gloire de»: «fazer glória de», sem o pronome, como nos sermões fechados («fazeis glória de»).
- **R-v50-07** (§8): «como para examinar se o livreiro lhe fez alguns erros» → «como para examinar se o livreiro nele deixou alguns erros». «si le libraire y a fait quelques fautes»: o «y» é o livro.
- **R-v50-08** (§8): «(dá) mal ao coração» → «(dá) náusea». G-02: «donner mal au cœur» é dar náusea; «dar mal ao coração» não se diz. O parêntese de 1883 fica no verbo.
- **R-v50-09** (§8): «vós os vedes tristes, penados durante os santos ofícios; mas quando o ofício acaba, e mesmo muitas vezes, o sacerdote ainda não desceu do altar, apressam-se à porta a quem sairá primeiro» → «vós os vedes tristes, aflitos durante os santos ofícios; mas quando o ofício acaba, e mesmo muitas vezes, o sacerdote ainda não desceu do altar, e já se apertam à porta para ver quem sairá primeiro». «peinés»: «penado» diz alma penada; «le prêtre n’est pas encore descendu… qu’ils se pressent à la porte à qui sortira»: faltava o «e já», e «apressar-se a quem» não se diz.
- **R-v50-10** (§8): «isso vos dá mal ao coração» → «isso vos causa náusea». G-02: «cela vous fait mal au cœur», no mesmo sentido (como R-v50-08).
- **R-v50-11** (§8): «é preciso bem ir quando se podem achar» → «bem é preciso ir quando se podem achar». «il faut bien y aller»: o «bem» vai antes.
- **R-v50-12** (§9): «não fazemos atenção a tudo isso. – Não fazes atenção a tudo isso» → «não prestamos atenção a tudo isso. – Não prestas atenção a tudo isso». «faire attention» → «prestar atenção», a forma dos sermões fechados (7 vezes).
- **R-v50-13** (§11): «Aliás, tens bela graça de vir hoje» → «Aliás, fica-te bem vir hoje». G-04: «vous avez bien bonne grâce de» é ironia; «fica-te bem» guarda a ironia; «ter bela graça» não se diz.
- **R-v50-14** (§14): «“Pois bem, disse-lhe Josafá, mandai-o vir, e o consultaremos.”» → «“Pois bem, disse-lhe Josafá, manda-o vir, e o consultaremos.”». 6.2: um rei a outro, uma só pessoa dentro de um relato: «tu»; não há «vós» entre personagens.
- **R-v50-15** (§14): «me mandou dizer-vos: Travareis batalha; mas sereis vencido.» → «me mandou dizer-te: Travarás batalha; mas serás vencido.». 6.2: o profeta ao rei fala em «tu», no registro bíblico (Daniel ao rei, v17; Natã a Davi); o singular «vaincu» marca a uma só pessoa.
- **R-v50-16** (§14): «“Eu bem vos tinha dito que esse profeta só anuncia desgraças.”» → «“Eu bem te tinha dito que esse profeta só anuncia desgraças.”». como R-v50-14.
- **R-v50-17** (§14): «Então tomaram o rei Josafá por Acab, a quem só se queria.» → «Então tomaram o rei Josafá por Acab, o único a quem buscavam.». «à qui seul on en voulait»: «a quem só se queria» não diz o sentido.
- **R-v50-18** (§14): «“Merecíeis perecer com ele, mas porque o Senhor viu em vós boas obras, conservou-vos a vida, e tereis a felicidade de voltar à vossa cidade.”» → «“Merecias perecer com ele, mas porque o Senhor viu em ti boas obras, conservou-te a vida, e terás a felicidade de voltar à tua cidade.”». como R-v50-15.
- **R-v50-19** (§15): «Era um dia em que ali se faziam homens degolar-se por outros homens.» → «Era um dia em que ali se fazia degolar homens por outros homens.». «l’on y faisait égorger des hommes par d’autres hommes»: o verbo não é reflexivo.
- **R-v50-20** (§15): «Mas Alípio, por mais que dissesse, levaram-no» → «Mas, por mais que Alípio dissesse, levaram-no». «Mais Alype eut beau dire, ils l’emmenèrent»: o sujeito solto quebrava a frase.
- **R-v50-21** (§16): «Felizes, meus irmãos, os que forem desse número, e que marcharem com coragem no seguimento do seu Mestre» → «Feliz, meus irmãos, aquele que for desse número, e que marchar com coragem no seguimento do seu Mestre». «Heureux, M.F., celui qui sera de ce nombre, et qui marchera»: o francês está no singular.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v51

**Decisões G:**

- G-01 «o senhor» do doente ao cardeal: confirmado.
- G-02 «?”Quereis» sem espaço, como a edição dá: confirmado.
- G-03 «tu» do príncipe ao moribundo e «o senhor» do moribundo ao príncipe: confirmados.
- G-04 → a nota 6 fica «Eclo 12,5», como a edição dá (R-v51-11); o texto citado é do Eclesiastes, e isso vai em «O que ficou como a edição dá». Notas 9 e 14, «Eclo 7,40»: confirmadas.
- G-05 a aspa lida «”»: confirmado; vai em «Erros da edição lidos pelo sentido».
- G-06 sem a vírgula: confirmado.
- G-07 «mortalha» e «lança»: confirmados.
- G-08 nomes: confirmados.
- G-09 Limitação registrada.
- Sem pergunta: «Vie des Pères du désert» no corpo do §18 fica como está (6.8).

**Correções aplicadas pelo revisor (11):**

- **R-v51-01** (§2): «eis que está reduzida a um pouco de pó» → «ei-la reduzida a um pouco de pó». «la voilà réduite»: «ei-la», a forma da casa para «la voici / la voilà» (R-v43-03).
- **R-v51-02** (§2): «(eis-o) conduzido» → «(ei-lo) conduzido». «eis» com o pronome dá «ei-lo»; «eis-o» não se escreve. O parêntese de 1883 fica.
- **R-v51-03** (§4): «conduze-o ao túmulo» → «condu-lo ao túmulo». «il le conduit»: «conduz» com o pronome dá «condu-lo»; «conduze-o» não é forma do presente.
- **R-v51-04** (§8): «que não era preciso perder tempo» → «que não devia perder o seu tempo». «qu’il ne fallait pas perder son temps»: «il ne faut pas» é proibição (lição 4 do ciclo 4; R-v42-10); o «son temps» é o do cardeal.
- **R-v51-05** (§10): «para ter (o ócio) de se preparar bem» → «para ter (o vagar) de se preparar bem». «(le loisir)»: «vagar» é o tempo livre; «ócio» diz preguiça. O parêntese de 1883 fica.
- **R-v51-06** (§11): «tinha perfeitamente o seu conhecimento» → «estava perfeitamente consciente». «il avait parfaitement sa connaissance»: estar em si, consciente; a forma literal não diz isso em português.
- **R-v51-07** (§12): «e que o bom Deus que fugiram, fugirá deles» → «e que o bom Deus, de quem fugiram, fugirá deles». «que le bon Dieu qu’ils ont fui»: em português se foge «de» alguém.
- **R-v51-08** (§13): «achou-se todo negro e meio podre» → «viu-se que estava todo negro e meio podre». «il se trouva tout noir»: o sujeito é o rosto; «achou-se» parecia dizer que alguém se achou.
- **R-v51-09** (§17): «3º leva-nos a levar uma vida mais santa» → «3º induz-nos a levar uma vida mais santa». «elle nous engage à mener»: evita «leva-nos a levar».
- **R-v51-10** (§17): «para nela nunca mais aparecer» → «para nela nunca mais reaparecer». «pour n’y reparaître jamais»: o «re-» é do francês.
- **R-v51-11** (nota 6 (1893)): «Ecl 12,5.» → «Eclo 12,5.». G-04: a nota imprime «ECCLI.», que é o Eclesiástico; o texto citado no §3 é do Eclesiastes (12,5), mas o erro da referência fica como a edição dá (Mt 17,40, v41; Mt 2,38, v46) e se registra.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v52

**Decisões G:**

- G-01 a pergunta positiva que 1883 fecha com ponto nega («não podia»): confirmado.
- G-02 «o senhor» do solitário a São Serapião: confirmado.
- G-03 «humildade de anzol»: confirmado.
- G-04 → «tu» de Pafnúcio a Tais desde o começo do diálogo (R-v52-08, R-v52-09); Tais ao abade, «Meu pai… dê-me»: aceito.
- G-05 o espaço tirado no latim da nota 15: aceito (regra do latim nas notas).
- G-06 os títulos latinos em abreviatura: confirmados.
- G-07 «Lm 3,30»: aceito.
- G-08 «achas de palha»: confirmado.
- G-09 Limitação registrada.
- Sem pergunta: §10 em «tu» pelo predicado «un misérable» (R-v52-07).

**Correções aplicadas pelo revisor (10):**

- **R-v52-01** (§1): «Eu vos dou graças, ó meu Deus, de que não sou» → «Eu vos dou graças, ó meu Deus, porque não sou». «de ce que je ne suis point»: a causa do agradecimento, como na leitura de Lc 18,11.
- **R-v52-02** (§1): «não entrareis no céu mais do que sem o batismo» → «não entrareis no céu, como não entraríeis sem o batismo». «vous n’entrerez pas plus dans le ciel, que sans le baptême»: a comparação, decalcada, deixava a frase ambígua.
- **R-v52-03** (§2): «não podemos nos salvar sem a humildade mais do que sem o batismo» → «não podemos salvar-nos sem a humildade, como não o podemos sem o batismo». como R-v52-02.
- **R-v52-04** (§8): «e ides ver a que redunda essa humildade» → «e ides ver em que redunda essa humildade». «à quoi aboutit»: «redundar em».
- **R-v52-05** (§9): «enquanto se os lisonjeia, se os louva, ou ao menos, se parece estimá-los» → «enquanto os lisonjeiam, os louvam, ou ao menos parecem estimá-los». o «se» indeterminado com pronome oblíquo não se usa: terceira do plural (R-v41-09).
- **R-v52-06** (§9): «pensando que se os trata indignamente» → «pensando que os tratam indignamente». como R-v52-05.
- **R-v52-07** (§10): «Não digais nada de vós, contentai-vos em pensar que sois um miserável, que é preciso toda a caridade de um Deus para vos suportar sobre a terra.» → «Não digas nada de ti, contenta-te em pensar que és um miserável, que é preciso toda a caridade de um Deus para te suportar sobre a terra.». lição 5 do ciclo 4: o predicado no singular («un misérable») é marca de singular; a frase vai em «tu» (R-L3-01).
- **R-v52-08** (§14): «“Sabeis bem que há um Deus?”» → «“Sabes bem que há um Deus?”». G-04 e 6.2: o santo a uma só pessoa dentro de um relato fala em «tu» desde o começo; não há «vós» entre personagens (R-L3-01).
- **R-v52-09** (§14): «“Se conheceis todas essas coisas, como, perdendo tantas almas, vos expúnheis, pois, a ali arder?”» → «“Se conheces todas essas coisas, como, perdendo tantas almas, te expunhas, pois, a ali arder?”». como R-v52-08.
- **R-v52-10** (§17): «tudo os recebemos da mão liberal» → «todos os recebemos da mão liberal». «nous les tenons tous»: concorda com «dons» e «talentos».

**Veredito:** APROVADO PARA FECHAMENTO.

#### v53

**Decisões G:**

- G-01 a epígrafe ao auditório, como no v46, e a lei citada em «tu» no §1: confirmado.
- G-02 «tu» do amigo a Eleazar: confirmado.
- G-03 «tu» no §14 («vous êtes un menteur»): confirmado.
- G-04 → «tu» do amigo a São Domingos (R-v53-18).
- G-05 → a interrogação de 1883 fica (R-v53-03); o mesmo caso no §20 (R-v53-13).
- G-06 Limitação registrada.

**Correções aplicadas pelo revisor (20):**

- **R-v53-01** (§1): «bastasse dizer que se o ama» → «bastasse dizer que o amamos». o «se» indeterminado com pronome oblíquo não se usa (R-v41-09); «on» genérico na primeira do plural, como o resto da frase.
- **R-v53-02** (§2): «ao objeto que só é capaz de preencher» → «ao único objeto que é capaz de preencher». «l’objet qui seul est capable»: «que só é capaz» lia-se «que apenas é capaz».
- **R-v53-03** (§3): «ai, que injúrias, que tormentos não suportou!» → «ai, que injúrias, que tormentos não suportou?». G-05: 1883 fecha com interrogação e o português a admite; segue-se a pontuação de 1883 (regra geral da pontuação).
- **R-v53-04** (§9): «Cortaram-se nas suas palavras» → «Contradisseram-se nas suas palavras». «se couper» = contradizer-se; «cortar-se» não tem esse sentido em português.
- **R-v53-05** (§9): «pois (escolhe) a morte» → «pois (escolheu) a morte». «(choisit)» é passado simples, ao lado de «n’en pouvait pas donner».
- **R-v53-06** (§14): «de tudo sacrificar antes que ofender o bom Deus» → «de tudo sacrificar em vez de ofender o bom Deus». «plutôt que de» + infinitivo → «em vez de» (fórmula fixa).
- **R-v53-07** (§15): «um cervo de uma grossura enorme» → «um cervo de um tamanho enorme». «d’une grosseur énorme»: o tamanho do animal, não a espessura.
- **R-v53-08** (§16): «quando se os instruía sobre Deus» → «quando os instruíam sobre Deus». como R-v53-01 (R-v41-09).
- **R-v53-09** (§18): «pensar naqueles que se ama» → «pensar naqueles que amamos». «ceux qu’on aime»: com antecedente no plural, «que se ama» não concorda; primeira do plural.
- **R-v53-10** (§18): «Ó meu Deus, como não se vos ama!» → «Ó meu Deus, como é que não vos amam!». como R-v53-01: «se» indeterminado com pronome oblíquo.
- **R-v53-11** (§19): «façamos deles parte aos pobres» → «repartamo-los com os pobres». «faisons-en part aux pauvres»: decalque; em português, «repartir com».
- **R-v53-12** (§19): «não diríamos ao divino Salvador:» → «diríamos bem ao divino Salvador:». R-L3-03: a pergunta negativa que 1883 não fecha com interrogação afirma; «bem» + afirmativa.
- **R-v53-13** (§20): «cujo estabelecimento tanto lhe custou!» → «cujo estabelecimento tanto lhe custou?». como R-v53-03: 1883 fecha com interrogação.
- **R-v53-14** (§20): «Uma vez que foi dele» → «Depois que foi dele». «Une fois qu’elle fut à lui» é temporal; «uma vez que» lia-se causal.
- **R-v53-15** (§20): «prende-se ao céu, à terra» → «queixa-se ao céu, à terra». «elle s’en prend au ciel, à la terre»: «s’en prendre à» = voltar-se contra, queixar-se a; «prender-se» é decalque.
- **R-v53-16** (§21): «Esse santo patriarca, cujos desejos o amor de Deus tinha preenchido todos,» → «Esse santo patriarca, de quem o amor de Deus tinha preenchido todos os desejos,». ordem das palavras: «todos» solto no fim da relativa.
- **R-v53-17** (§21): «Um dia que foi preso» → «Um dia em que foi preso». regência da relativa de tempo.
- **R-v53-18** (§21): «“Que teríeis feito, disse-lhe um dos seus amigos, se tivessem querido fazer-vos morrer?”» → «“Que terias feito, disse-lhe um dos seus amigos, se tivessem querido fazer-te morrer?”». G-04 e 6.2: um amigo a uma só pessoa dentro de um relato fala em «tu», como o amigo de Eleazar no §10 (R-L3-01).
- **R-v53-19** (§21): «Que belo linguajar» → «Que bela linguagem». «langage»: «linguajar» é familiar.
- **R-v53-20** (§23): «não saberia satisfazer» → «não poderia satisfazer». «ne saurait» = não poderia; «não saberia» é decalque e não tem precedente nas traduções fechadas.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v54

**Decisões G:**

- G-01 a pergunta que 1883 fecha com ponto, no §1 e no §5: confirmado.
- G-02 «a senhora» dos solitários a Maria: aceito. A Eucaristo, na mesma cena, → «o senhor» (R-v54-20, -21, -22), também em «o senhor e a sua mulher»; Eucaristo aos dois solitários fica em «vós» (plural).
- G-03 → «Vede vós mesmos» (R-v54-11; R-v34-04).
- G-04 «tu» de «Ai, meu amigo» até «mereceste»: confirmado.
- G-05 «tu» de Tobias ao filho: confirmado.
- G-06 nomes: confirmados.
- G-07 → «o mais manso dos homens» no §24 (R-v54-17); «doce» fica no §21.
- G-08 «Nm 12»: aceito; o «II» vai em «Erros da edição lidos pelo sentido».
- G-09 Limitação registrada.

**Correções aplicadas pelo revisor (22):**

- **R-v54-01** (§3): «antes que cometer o menor pecado mortal» → «em vez de cometer o menor pecado mortal». «plutôt que de» + infinitivo → «em vez de» (fórmula fixa).
- **R-v54-02** (§8): «nunca a ouvireis censurar a sua conduta» → «nunca a ouvireis censurar a conduta deles». «leur conduite»: «a sua» lia-se a da própria pessoa.
- **R-v54-03** (§14): «recusou a esmola a um pobre Mas correu» → «recusou a esmola a um pobre. Mas correu». falta o ponto em 1883 antes de «Mais»; o português não admite a frase sem ele (regra geral da pontuação); registrar em «Erros da edição lidos pelo sentido».
- **R-v54-04** (§14): «se se dá a todos os pobres, será logo pobre também» → «se damos a todos os pobres, logo ficaremos pobres nós mesmos». «on sera bientôt pauvre soi-même»: a frase ficava sem sujeito; o «on» genérico na primeira do plural.
- **R-v54-05** (§16): «quando não fazemos esmola» → «quando não damos esmola». «faire l’aumône» → «dar esmola» (fórmula fixa).
- **R-v54-06** (§16): «façamos esmola quanto pudermos» → «demos esmola quanto pudermos». como R-v54-05.
- **R-v54-07** (§17): «porque tivermos dado alguma (pequena) coisa» → «por termos dado alguma (pequena) coisa». «parce que nous aurons donné»: «porque» não rege o futuro do subjuntivo.
- **R-v54-08** (§17): «Deveis antes agradecer ao bom Deus de que vos paguem com ingratidão» → «Deveis antes agradecer ao bom Deus por vos pagarem com ingratidão». «remercier de ce que»: «agradecer por».
- **R-v54-09** (§17): «preferamos sempre» → «prefiramos sempre». subjuntivo de «preferir».
- **R-v54-10** (§18): «Vede a quem preferis (fazer) esmola» → «Vede a quem preferis (dar) esmola». como R-v54-05; o acréscimo de 1883 fica entre parênteses.
- **R-v54-11** (§18): «Vede vós mesmo que repugnância» → «Vede vós mesmos que repugnância». G-03: dito ao auditório, sem relato nem «mon ami»; o «vous-même» vai para o plural, como em R-v34-04.
- **R-v54-12** (§20): «em que ficaríeis mais contente que» → «em que ficaríeis mais contentes que». a objeção vem com «dir-me-eis», ao auditório: numa frase em «vós», o adjetivo vai para o plural (R-v47-21, R-v48-05).
- **R-v54-13** (§21): «não fico pesaroso depois» → «não fico zangado depois». «je ne suis pas fâché après»: no contexto da cólera, «fâché» é zangado; no §20, «fâché de» é pesaroso e fica.
- **R-v54-14** (§21): «Não devemos olhar-nos como demasiado felizes de que se digne suportar-nos entre as criaturas» → «Devemos bem olhar-nos como demasiado felizes de que queiram suportar-nos entre as criaturas». a pergunta negativa que 1883 fecha com exclamação afirma (como R-L3-03); «que l’on veuille bien» tem sujeito indeterminado, e «se digne» sem sujeito lia-se Deus.
- **R-v54-15** (§22): «por um cabelo do seu pescoço» → «com um cabelo do seu pescoço». Ct 4,9: o instrumento, «com».
- **R-v54-16** (§24): «perdoai-lhe, por favor» → «perdoai-lhe, se vos apraz». «s’il vous plaît» dito a Deus → «se vos apraz» (R-v50-05).
- **R-v54-17** (§24): «o mais doce dos homens» → «o mais manso dos homens». G-07: é a palavra da Escritura sobre Moisés (Nm 12,3); no §21, «douce» dito da caridade fica «doce».
- **R-v54-18** (§30): «não basta dizer que se o ama» → «não basta dizer que o amamos». o «se» indeterminado com pronome oblíquo não se usa (R-v41-09).
- **R-v54-19** (§30): «àqueles de quem (somos responsáveis)» → «àqueles por quem (somos responsáveis)». regência de «responsável por».
- **R-v54-20** (§31): «– Não é isso que vos perguntamos, disseram-lhe os solitários; dizei-nos como viveis e de que maneira, vós e a vossa mulher, servis o bom Deus.» → «– Não é isso que lhe perguntamos, disseram-lhe os solitários; diga-nos como vive e de que maneira o senhor e a sua mulher servem o bom Deus.». G-02: os solitários tratam Maria por «a senhora»; ao marido, na mesma cena, «o senhor», em vez de «vós» a uma só pessoa (6.2, R-L3-01). O plural de «vous et votre femme» fica no verbo.
- **R-v54-21** (§31): «viemos da parte de Deus perguntar-vos como o servis.» → «viemos da parte de Deus perguntar-lhe como o serve.». como R-v54-20.
- **R-v54-22** (§31): «– Tendes inimigos, disseram-lhe os solitários?» → «– O senhor tem inimigos, disseram-lhe os solitários?». como R-v54-20.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v55

**Decisões G:**

- G-01 → «tu» de Inês ao prefeito e de Potamiena ao juiz (R-v55-03, -04, -08, -09); o juiz e o prefeito a elas em «tu»: confirmado.
- G-02 «as pessoas do sexo feminino»: confirmado.
- G-03 «tu» entre Cecília e Valeriano: confirmado.
- G-04 nomes: confirmados, salvo «Potamiena», sem circunflexo (R-v55-06, R-v55-10).
- G-05 as escolhas do §22: confirmadas.
- G-06 o espaço tirado no latim da nota 14: confirmado.
- G-07 «Pr 9,9», como a edição dá: confirmado; registrar em «O que ficou como a edição dá».
- G-08 Limitação registrada.
- Sem pergunta: a pergunta positiva que 1883 fecha com ponto nega (R-v55-19), e «(pas)» → «(não)» (R-v55-13).

**Correções aplicadas pelo revisor (24):**

- **R-v55-01** (§1): «essas só palavras não deveriam fazer-nos compreender» → «só essas palavras deveriam bem fazer-nos compreender». R-L3-03: a pergunta negativa que 1883 não fecha com interrogação afirma; e «ces seules paroles» é «só essas palavras».
- **R-v55-02** (§2): «prontos a tudo sacrificar antes que perder» → «prontos a tudo sacrificar em vez de perder». «plutôt que de» + infinitivo → «em vez de» (fórmula fixa).
- **R-v55-03** (§6): «“O senhor bem pode fazer-me morrer, mas jamais poderá fazer-me perder este tesouro:» → «“Bem podes fazer-me morrer, mas jamais poderás fazer-me perder este tesouro:». G-01 e 6.2: a santa ao juiz que a persegue fala em «tu», como São Policarpo ao procônsul (v46 G-04) e São Januário ao governador (R-v50-01); não há «o senhor» nem «vós» entre personagens.
- **R-v55-04** (§6): «o senhor não merece essa graça; mas para que saiba que os cristãos nunca se vingam, que, ao contrário, retribuem o bem pelo mal, saia daqui» → «não mereces essa graça; mas para que saibas que os cristãos nunca se vingam, que, ao contrário, retribuem o bem pelo mal, sai daqui». como R-v55-03: a santa ao prefeito.
- **R-v55-05** (§7): «o que essa virgem sofreu antes que perder» → «o que essa virgem sofreu em vez de perder». como R-v55-02.
- **R-v55-06** (§10): «a Santa Potâmiena, que vivia» → «a Santa Potamiena, que vivia». G-04: o circunflexo punha o acento numa sílaba que não é tônica nem no grego nem no latim (Potamiaena).
- **R-v55-07** (§10): «Olha o que se te prepara» → «Olha o que te preparam». «ce que l’on te prépare»: «se» indeterminado com pronome oblíquo (R-v41-09).
- **R-v55-08** (§10): «“Prefiro sofrer tudo o que a fúria do senhor puder inspirar-lhe a obedecer» → «“Prefiro sofrer tudo o que a tua fúria puder inspirar-te a obedecer». como R-v55-03: a santa ao juiz.
- **R-v55-09** (§10): «“Ao menos, ordene, disse-lhe ela, que eu seja lançada nela toda vestida. O senhor verá» → «“Ao menos, ordena, disse-lhe ela, que eu seja lançada nela toda vestida. Verás». como R-v55-03.
- **R-v55-10** (§10): «Potâmiena rendeu» → «Potamiena rendeu». como R-v55-06.
- **R-v55-11** (§12): «tais suportes do inferno» → «tais sequazes do inferno». «suppôts» = sequazes, agentes; «suportes» é falso amigo.
- **R-v55-12** (§13): «ela logo nos queimou e devorou» → «ela logo nos terá queimado e devorado». «elle nous a bientôt brûlés»: o passado composto com «bientôt» depois de «si» vale futuro anterior.
- **R-v55-13** (§16): «O nosso corpo não parece (também) voltar» → «O nosso corpo (não) parece voltar». o «(pas)» suprido por 1883 é a negação; o parêntese envolve a palavra portuguesa que lhe corresponde, «não» (6.5), e «também» não traduz nada.
- **R-v55-14** (§18): «atou-o com laços de seda» → «ataram-no com laços de seda». «on l’attacha»: sujeito indeterminado, como «o puseram» antes; «atou-o» lia-se o tirano.
- **R-v55-15** (§18): «antes que manchar a pureza» → «em vez de manchar a pureza». como R-v55-02.
- **R-v55-16** (§19): «antes que perder a (pureza)» → «em vez de perder a (pureza)». como R-v55-02.
- **R-v55-17** (§22): «ficar até de manhã Essa pobre mulher» → «ficar até de manhã. Essa pobre mulher». falta o ponto em 1883 antes de «Cette»; o português não admite a frase sem ele (como R-v54-03); registrar em «Erros da edição lidos pelo sentido».
- **R-v55-18** (§22): «fecha a porta do quarto com chave» → «fecha à chave a porta do quarto». «fermer à clé»: a locução é «fechar à chave».
- **R-v55-19** (§22): «deixá-la-eis nas chamas, pois» → «não a deixareis nas chamas, pois». «la laisserez-vous dans les flammes» fecha com ponto em 1883: a pergunta positiva sem interrogação nega (R-L3-03, no sentido inverso); sem isso lia-se que a Virgem a deixaria.
- **R-v55-20** (§22): «devolvei-lhe, por favor, a vida» → «devolvei-lhe, se vos apraz, a vida». «s’il vous plaît» na oração → «se vos apraz» (R-v50-05).
- **R-v55-21** (§22): «Ouça a sua voz» → «Ouça a voz dela». «Entendez sa voix»: com a criada tratando o patrão por «o senhor», «a sua voz» lia-se a dele.
- **R-v55-22** (§23): «Quereis a prova disso? Eis:» → «Quereis a prova disso? Ei-la:». «La voici» → «Ei-la» (fórmula fixa).
- **R-v55-23** (§23): «assim que a ela reza» → «assim que lhe reza». «dès qu’elle la prie»: ordem e regência.
- **R-v55-24** (§24): «como se faz que pais e mães» → «como é possível que pais e mães». «comment se fait-il que»: «como se faz que» é decalque.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v56

**Decisões G:**

- G-01 «tu» na epígrafe: confirmado.
- G-02 «morno» e «tibieza»: confirmados.
- G-03 e G-05 «o senhor» das moças ao sacerdote e «tu» do confessor à moça: confirmados (6.2).
- G-04 «santas»: confirmado.
- G-06 «Não queres ser santa, (dizes)»: confirmado.
- G-07 «malins» lido «matins»: aceito; vai em «Erros da edição lidos pelo sentido».
- G-08 «baldes», G-09 «fazer uma colação», G-10 as notas 1 e 2 de 1883, G-11 o espaço tirado no latim: confirmados.
- G-12 Limitação registrada.
- Sem pergunta: «que tu es bonne !» é ironia, «como és ingênua» (R-v56-08).

**Correções aplicadas pelo revisor (22):**

- **R-v56-01** (§2): «boas obras, serão perdidos» → «boas obras, estarão perdidos». «ils seront perdus»: o estado, não a passiva.
- **R-v56-02** (§3): «aquele que quereria estar no mundo sem deixar de estar em Deus» → «aquele que quereria ser do mundo sem deixar de ser de Deus». «être au monde… être à Dieu» é pertencer, não estar em.
- **R-v56-03** (§4): «aquele que quer estar no mundo sem deixar de estar em Deus» → «aquele que quer ser do mundo sem deixar de ser de Deus». como R-v56-02.
- **R-v56-04** (§4): «pronta a morrer antes que recair no pecado» → «pronta a morrer em vez de recair no pecado». «plutôt que de» + infinitivo → «em vez de» (fórmula fixa).
- **R-v56-05** (§5): «Não quereria ser vista pelos com quem dançou» → «Não quereria ser vista por aqueles com quem dançou». o artigo sozinho não sustenta a relativa preposicionada.
- **R-v56-06** (§5): «Conseguiu enganar o seu confessor» → «Se conseguiu enganar o seu confessor». «Est-elle venue à bout de tromper…, et a-t-elle ainsi obtenu…; elle voudrait»: a inversão vale condicional; sem o «se», lia-se que enganou de fato.
- **R-v56-07** (§6): «que cometeram bem outro tanto do que nós» → «que cometeram bem tanto quanto nós». «en ont bien autant commis que nous»: comparativo de igualdade.
- **R-v56-08** (§6): «“Ah! como és boa! isso não faz nada,» → «“Ah! como és ingênua! isso não importa,». «que tu es bonne !» é ingênua, e «cela ne fait rien» é não importa; «como és boa» lia-se elogio.
- **R-v56-09** (§6): «Se se tem algum mau hábito, não concede mais a absolvição enquanto não o tenhamos deixado de todo.» → «Se temos algum mau hábito, não concede mais a absolvição enquanto não o tivermos deixado de todo.». a mesma pessoa nas duas orações; «enquanto não» + futuro do subjuntivo.
- **R-v56-10** (§7): «Pois bem, eis:» → «Pois bem, ei-lo:». «le voici» → «ei-lo» (fórmula fixa).
- **R-v56-11** (§8): «escuta com pena» → «escuta com custo». «avec peine» = com dificuldade.
- **R-v56-12** (§11): «ou que não foram reconhecidos dos seus benefícios» → «ou que não foram gratos pelos seus benefícios». «reconnaissants de»: decalque.
- **R-v56-13** (§12): «Embora se exponha bastante muitas vezes» → «Embora se exponha com bastante frequência». «assez souvent».
- **R-v56-14** (§14): «e mal se a vê mudar de lugar» → «e mal a vemos mudar de lugar». o «se» indeterminado com pronome oblíquo não se usa (R-v41-09).
- **R-v56-15** (§14): «como uma pessoa entre dois sonos» → «como uma pessoa entre o sono e a vigília». «entre deux sommeils» = meio adormecida; o decalque não tem sentido em português.
- **R-v56-16** (§15): «gostar-se-ia mais de não as ter» → «preferiria não as ter». «on aimerait mieux»: o «on» é a alma morna de que se fala.
- **R-v56-17** (§15): «deixam-se ir e vir a seu gosto» → «deixa-as ir e vir a seu gosto». «on les laisse aller et venir»: «deixam-se» lia-se reflexivo.
- **R-v56-18** (§17): «bem-aventurados ainda se nada têm a acrescentar» → «felizes ainda se nada têm a acrescentar». «bienheureux encore si» é locução familiar; «bem-aventurados» é o das bem-aventuranças.
- **R-v56-19** (§17): «porque se ofende a ela mesma» → «porque a ofendem a ela mesma». como R-v56-14.
- **R-v56-20** (§19): «em vez de preveni-la» → «em vez de antecipar-se a ela». «prévenir» = antecipar-se; «prevenir» é falso amigo.
- **R-v56-21** (§22): «Eis, meus irmãos.» → «Ei-lo, meus irmãos.». «Le voici» → «Ei-lo» (fórmula fixa).
- **R-v56-22** (§23): «Não há estado mais para temer» → «Não há estado mais temível». «plus à craindre».

**Veredito:** APROVADO PARA FECHAMENTO.

#### v57

**Decisões G:**

- G-01 «vós» ao auditório: confirmado, mas o predicado vai para o plural (R-v57-05, -06, -10, -25; lição 2).
- G-02 o ponto acrescentado depois de «por vós»: confirmado; vai em «Erros da edição lidos pelo sentido».
- G-03 «me recebe com bom rosto»: confirmado.
- G-04 → «tu» de Deus à irmã de Moisés (R-v57-22); pela mesma regra, Coré, Datã e Abirão a Moisés (R-v57-21).
- G-05 «tu» do «mon ami» até «como todo o mundo»: confirmado.
- G-06 → «IIa IIæ, qu. XXXVI, art. 1.», como a edição dá (R-v57-26); só as referências bíblicas se normalizam.
- G-07 nomes: confirmados.
- G-08 «tu» à mãe: confirmado; «bonne» é «ingênua» (R-v57-13).
- G-09 Limitação registrada. Ficam como a edição dá: a nota 2 («Jo 7,59»; o fato está em Jo 8,59), a nota 16 («Ex 22,31-32»; a fala de Moisés está em Ex 32,31-32) e o título «Vie des Père du désert» da nota 13.

**Correções aplicadas pelo revisor (26):**

- **R-v57-01** (§1): «atraíam o povo no seu seguimento» → «atraíam o povo atrás de si». «à sa suite»: decalque.
- **R-v57-02** (§1): «raízes tão profundas que se o encontra» → «raízes tão profundas que o encontramos». o «se» indeterminado com pronome oblíquo não se usa (R-v41-09).
- **R-v57-03** (§1): «não há nada de perigoso para a salvação como a inveja» → «não há nada tão perigoso para a salvação como a inveja». «rien de dangereux… comme»: comparativo de igualdade.
- **R-v57-04** (§1): «não há pecado de que menos se corrija» → «não há pecado de que menos nos corrijamos». «dont on se corrige moins»: «se corrija» lia-se com um sujeito singular.
- **R-v57-05** (§3): «por que estais pesaroso de que» → «por que estais pesarosos de que». G-01: em «vós» ao auditório, o predicado vai para o plural (R-v47-21, R-v48-05).
- **R-v57-06** (§3): «Estais fatigado de ver» → «Estais fatigados de ver». como R-v57-05.
- **R-v57-07** (§5): «Ai, só o conseguiu demasiado bem.» → «Ai, conseguiu-o bem demais.». «ne… que trop bien» = bem demais (precedente em portugues/).
- **R-v57-08** (§6): «sem saber que vai ser o seu carrasco» → «sem saber que o irmão vai ser o seu carrasco». o sujeito de «va être» é Caim; sem ele, lia-se Abel.
- **R-v57-09** (§7): «O tempo da morte do meu pai virá bem;» → «Há de vir o tempo da morte do meu pai;». «viendra bien»: decalque.
- **R-v57-10** (§10): «ficaríeis indignado, diríeis em vós mesmo» → «ficaríeis indignados, diríeis em vós mesmos». G-01 e R-v34-04.
- **R-v57-11** (§12): «dizendo que a sua mercadoria não é tão boa como a sua» → «dizendo que a mercadoria dele não é tão boa como a sua». os dois «sua» se confundiam.
- **R-v57-12** (§12): «não é preciso dizê-lo a outros» → «não se deve dizê-lo a outros». «il ne faut pas» é proibição (lição 4).
- **R-v57-13** (§12): «Como és boa, pobre mãe!» → «Como és ingênua, pobre mãe!». «que vous êtes bonne» = ingênua (como R-v56-08); «boa» lia-se elogio.
- **R-v57-14** (§12): «todas as casas em que vão» → «todas as casas aonde vão». regência de «ir».
- **R-v57-15** (§12): «não há sorte de injúrias de que não o cumule» → «não há injúria de que não o cumule». «il n'y a sorte de»: decalque.
- **R-v57-16** (§12): «Um pai ou uma mãe dão alguma coisa» → «Se um pai ou uma mãe dão alguma coisa». «Un père ou une mère donnent-ils…, vous voyez»: a inversão vale condicional (como R-v56-06).
- **R-v57-17** (§12): «não há sorte de mal que não digam» → «não há mal que não digam». como R-v57-15.
- **R-v57-18** (§14): «quanto tempo uma tal fica sem se confessar» → «quanto tempo uma tal fica a confessar-se». «combien de temps une telle reste à se confesser» é a duração da confissão; «sem se confessar» invertia o sentido.
- **R-v57-19** (§14): «se se faz mais bem a um deles, dizem mal daquele que deu a esmola» → «se alguém faz mais bem a um deles, dizem mal dele àquele que deu a esmola». «ils en disent du mal à celui qui a fait l'aumône»: falam mal do pobre ao benfeitor, não do benfeitor.
- **R-v57-20** (§15): «pecado pior e mais para temer» → «pecado pior e mais temível». «plus à craindre» (como R-v56-22).
- **R-v57-21** (§20): «Não somos nós tanto quanto vós? Não podemos nós oferecer incenso ao Senhor tão bem como vós?» → «Não somos nós tanto quanto tu? Não podemos nós oferecer incenso ao Senhor tão bem como tu?». 6.2: «vous» a uma só pessoa (Moisés) dentro do relato.
- **R-v57-22** (§20): «Em breve sofrereis a pena que merece o vosso pecado de ciúme» → «Em breve sofrerás a pena que merece o teu pecado de ciúme». G-04 e 6.2: Deus à irmã de Moisés, dentro do relato.
- **R-v57-23** (§24): «quanto esse pecado é para temer» → «quanto esse pecado é temível». como R-v57-20.
- **R-v57-24** (§25): «Nos uns, a ignorância» → «Em alguns, a ignorância». «Dans les uns»: decalque.
- **R-v57-25** (§25): «pensais em vós mesmo,» → «pensais em vós mesmos,». G-01 e R-v34-04.
- **R-v57-26** (nota 6 (1893)): «IIa IIæ, q. 36, a. 1.» → «IIa IIæ, qu. XXXVI, art. 1.». G-06: só as referências bíblicas se normalizam; a citação de obra fica como a edição dá (6.8).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v58

**Decisões G:**

- G-01 «Meu amigo» no §17 sem trecho em «tu»: confirmado; nenhuma forma de 2ª pessoa o segue no parágrafo.
- G-02 → «tu» do santo à mulher (R-v58-22), como Pafnúcio a Tais (R-v52-08).
- G-03 «Isaías» no corpo do texto, como a edição dá, e a nota 9 traduzida: confirmado.
- G-04 → vírgula (R-v58-19): o ponto e vírgula de 1883 separa «desconhecida» da mãe, e o português não o admite; vai em «Erros da edição lidos pelo sentido». O mesmo no §26, «Susana; que» (R-v58-20).
- G-05 os títulos traduzidos no corpo do texto: confirmado; são livros que o sermão recomenda para leitura, não fontes citadas (lição 9).
- G-06 «Eustóquia»: confirmado.
- G-07 «Hom. 2ª»: confirmado, como «t. Ier» → «t. I».
- G-08 nomes: confirmados.
- G-09 Limitação registrada. Fica como a edição dá a nota 2 («Pr 9,10»; o versículo é do Eclesiástico, 9,10).

**Correções aplicadas pelo revisor (23):**

- **R-v58-01** (§6): «que faça fazer tantos sacrilégios» → «que faça cometer tantos sacrilégios». «fasse faire tant de sacrilèges»: o sacrilégio se comete; o «fazer fazer» fica onde o segundo verbo é o da locução («fazer a Páscoa», «fazer o bem»: 13 vezes nos sermões fechados).
- **R-v58-02** (§8): «o que pode fazer fazer confissões sacrílegas» → «o que pode levar a confissões sacrílegas». como R-v58-01: a confissão sacrílega não é locução com «fazer».
- **R-v58-03** (§12): «esse maldito pecado de impureza faz fazer!» → «esse maldito pecado de impureza faz cometer!». como R-v58-01 (o objeto é «quantos sacrilégios»).
- **R-v58-04** (§12): «não haverá sorte de impureza que» → «não haverá impureza que». «il n'y aura sorte de»: decalque (como R-v57-15).
- **R-v58-05** (§14): «Muitas vezes, faz-se ilusão, crê-se não fazer mal, ao passo que se peca horrivelmente.» → «Muitas vezes, iludimo-nos, cremos não fazer mal, ao passo que pecamos horrivelmente.». «on se fait illusion»: decalque; a 1ª pessoa do plural no lugar do «se» (R-v41-09).
- **R-v58-06** (§14): «é só uma amizade carnal que os faz fazer» → «é só uma amizade carnal que os provoca». como R-v58-01 (o objeto é «esses abraços»).
- **R-v58-07** (§15): «quando se levanta de noite sem estar vestido» → «quando alguém se levanta de noite sem estar vestido». «quand on se lève»: sem sujeito, lia-se «ele se levanta».
- **R-v58-08** (§15): «Torna-se ainda culpado lendo e emprestando maus livros ou canções licenciosas; escrevendo-se cartas» → «Tornamo-nos ainda culpados lendo e emprestando maus livros ou canções licenciosas; trocando cartas». como R-v58-07; «s'écrivant des lettres» é troca de cartas.
- **R-v58-09** (§16): «vós vos fazeis voluntariamente escravo de Satanás» → «vós vos fazeis voluntariamente escravos de Satanás». em «vós» ao auditório, o predicado vai para o plural (R-v48-05).
- **R-v58-10** (§18): «Se me perguntais por quê, eis, meus irmãos:» → «Se me perguntais por quê, ei-lo, meus irmãos:». «le voici» → «ei-lo» (fórmula fixa).
- **R-v58-11** (§18): «se não estivesse no vinho» → «se não estivesse embriagado». «dans le vin» = embriagado; decalque.
- **R-v58-12** (§19): «sabeis demasiado, infelizmente,» → «vós o sabeis bem demais, infelizmente,». «vous ne le savez que trop» = bem demais (precedente em portugues/); faltava o objeto.
- **R-v58-13** (§19): «sem as provar» → «sem as pôr à prova». «éprouver»: «provar» lia-se degustar.
- **R-v58-14** (§19): «ameaçava-se com a excomunhão» → «ameaçavam-na com a excomunhão». «on la menaçait»: faltava o objeto.
- **R-v58-15** (§20): «de quantas maneiras se pode tornar-se culpado dele» → «de quantas maneiras podemos tornar-nos culpados dele». dois «se» na mesma locução.
- **R-v58-16** (§24): «nos são de grande socorro nos esforços» → «nos são de grande socorro, nos esforços». a vírgula de 1883; sem ela, lia-se socorro nos esforços do demônio.
- **R-v58-17** (§24): «é preciso redobrar de cuidados» → «é preciso redobrar os cuidados». «redoubler de soins»: decalque.
- **R-v58-18** (§24): «que essa santa lhe tinha ficado tão temível» → «que essa santa se lhe tinha tornado tão temível». «lui était devenue».
- **R-v58-19** (§25): «nascer de uma mãe pobre; desconhecida no mundo» → «nascer de uma mãe pobre, desconhecida no mundo». G-04: o ponto e vírgula de 1883 separa «desconhecida» da mãe; o português não o admite (Erros).
- **R-v58-20** (§26): «Vede a casta Susana; que preferiu» → «Vede a casta Susana, que preferiu». como R-v58-19.
- **R-v58-21** (§26): «não convinha fazê-las fazer uma viagem inútil» → «não se devia deixá-las fazer uma viagem inútil». «il ne fallait pas leur laisser faire».
- **R-v58-22** (§26): «como a senhora o deseja» → «como tu o desejas». G-02 e 6.2: um santo à mulher que o tenta, dentro do relato (como Pafnúcio a Tais, R-v52-08).
- **R-v58-23** (§27): «onde ficava todo em sangue» → «onde ficava todo ensanguentado». «tout en sang»: decalque.

**Veredito:** APROVADO PARA FECHAMENTO.

### Revisão (lote v59 a v68) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO, os dez, com as 178 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os dez sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase ou parágrafo omitido na leitura;
- os parênteses de 1883 estão nos dois lados, bloco por bloco;
- as notas estão inteiras;
- os cabeçalhos do tomo 4 (v64 a v68) começam pela data, como o ponto 1
  do ciclo 6 pedia;
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos dez,
  `verificar-espec` e `verificar-diario` em 0 nos dez, 720 testes e 0
  falhas, um commit por sermão.

O lote saiu um pouco mais limpo que o do ciclo 5 (178 correções contra
186). As formas da casa pegaram: «em vez de», «Ei-lo», «dir-me-eis» e «dar
esmola» escaparam poucas vezes. As correções se concentram em quatro
pontos, que viram as lições abaixo: o «se» indeterminado com pronome
oblíquo (17 correções, em oito sermões), as notas de Ribadeneira (15), o
tratamento entre personagens e nas apóstrofes, e os decalques do francês.

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, sermão por
sermão, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-vNN-xx (revisor): …». Depois da aplicação, o revisor acertou o
trecho «traducao» de 23 dúvidas que citavam o texto corrigido, anotando na
própria dúvida «[«traducao» acertada por R-…]»: v59, v60 (2), v61 (2), v62
(5), v63 (2), v64 (2), v65, v66, v67 (2) e v68 (5). Juntou dois exames de
aviso novos: v61 §18, frases (o ponto e vírgula da edição, R-v61-14), e
v62 §19, razão de palavras (o «tu» dos filhos ao pai, R-v62-21 a -25). Com
isso, `medir-rascunho` sem erro e `verificar-espec` em 0 nos dez.

**Correção antes da aplicação.** Na primeira redação das correções, o
revisor normalizou três notas de Ribadeneira (v64 nota 12, v67 notas 1 e
4), com a grafia sem acento e a data traduzida, e citou um precedente do
v51 que não existe: o francês do v51 já imprime «Ribadeneira». Isso
contrariava o ponto 5 do ciclo 5 e os sermões fechados. As correções foram
refeitas antes de qualquer commit, e a especificação e o rascunho foram
restaurados e corrigidos de novo, do zero. O mesmo exame mostrou que o
tradutor tinha traduzido a data de referências só de nome e data no v61,
no v63, no v64, no v67 e no v68, e tirado os acentos da nota 6 do v66;
tudo voltou à forma da edição (R-v61-16, -17; R-v63-07 a -12; R-v64-26 a
-28; R-v66-17; R-v67-16; R-v68-21, -22).

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes contra um texto bíblico aberto. O
revisor as comparou de memória com a Vulgata. As referências que parecem
erradas ficam como a edição dá (v61 nota 20, v63 nota 7, v68 nota 7), e
cada caso está nas decisões G de seu sermão.

#### Lições para o lote seguinte

Valem para o ciclo 7 e não substituem as dos ciclos 4 e 5. Os exemplos são
deste lote.

1. **Tratamento entre personagens** (6.2; R-L3-01). Escapou em quatro
   sermões (v61, v62, v66, v68). O «vous» a uma só pessoa dentro de um relato é «tu», também:
   - do profeta ao rei: Natã a Davi (v61), como R-v50-15;
   - dos filhos ao pai: os dois filhos do §19 do v62, como no v59;
   - do coro a um só: os jovens a Antíoco (v66 §1), «disso não és senhor»;
   - de Deus ou do Espírito Santo a uma criatura, fora da oração: o
     Espírito Santo à Virgem (v68 §3), «Levanta-te… sai do seio de tua
     mãe»; o vocativo («tendre colombe») marca o singular;
   - nas parábolas, como nas Bíblias: a figueira (v68 §6), como o v31 §16.

   «vós» fica para a oração a Deus, a Cristo, à Virgem, ao Amor divino e às
   portas do céu (v67 G-01). «o senhor», só nas deferências da lista (o
   leigo ao padre ou ao bispo, o papa incluído: v63 G-03).
2. **A apóstrofe que abre o «tu»** (R-v27-01, R-v41-15): o «mon ami», o
   «ma sœur», o «ma mère» abrem o «tu», que vai até o «M.F.», um plural ou
   um imperativo ao auditório; sem nenhum deles, até o fim do parágrafo.
   Escapou no v59 §19, no v62 §7 e no v64 §19. O «mon ami» sem nenhuma
   forma de 2ª pessoa depois não abre trecho em «tu» (v59 G-01).
3. **Notas de Ribadeneira** (ponto 5 do ciclo 5; R-v46-30 a -32, R-v49-07):
   - a referência só de nome e data fica em francês, com a data: «RIBADENEIRA,
     au 25 Août.», «Ribadénéira, au 15 août.», também com «Ibid.» («Ibid.
     au 26 janvier»);
   - a nota com verbo se traduz, com a data: «Ver Ribadénéira, em 27 de
     setembro.»;
   - o nome guarda a grafia de cada nota (Ribadeneira, Ribadéneira,
     Ribadénéira, Ribadénéria, RIBADENERIA), sem tirar nem pôr acento;
   - na nota que junta referência e frase, a referência fica e a frase se
     traduz (v53 nota 10; v63 nota 12; v68 nota 11).

   Escapou em seis sermões (v61, v63, v64, v66, v67, v68).
4. **O «se» indeterminado** (R-v41-09): nunca com pronome oblíquo («se o
   ama») nem dobrado («pode-se irar-se»). Use a 1ª pessoa do plural
   («Podemos… irar-nos», «como podemos apegar-nos», «não nos devemos
   contentar», «Quando amamos alguém, estimamo-nos», v61, v63, v67, v68) ou
   a 3ª do plural («que lhe falem», «ordenou que cortassem», «que começavam
   a espalhar», v62, v63, v66). Escapou em oito sermões, todos menos o v59 e
   o v65 (17 correções).
5. **Formas da casa** (escaparam poucas vezes, mas escaparam):
   - «me direz-vous» → «dir-me-eis» (v68 §5);
   - «s’il vous plaît», dito a Deus ou a Cristo → «se vos apraz» (v68 §5);
   - «prêtez-moi votre attention» → «prestai-me a vossa atenção» (v68 §1);
   - «faire connaître» → «dar a conhecer» (v59 §25, v67 §3, v68 §5;
     R-v59-10);
   - «un Pater et un Ave» → «um Pai-Nosso e uma Ave-Maria» (v64 §12);
   - «le voici», «la voici» → «Ei-lo», «Ei-la» (v60 §21);
   - «préférer… plutôt que» → «preferir X a Y» (v66 §3, §4).
6. **«seul» e «só»** (R-v63-03): o «só» vai antes do artigo ou do
   possessivo, «só a sua presença», «Só a água», «só esse pecado» (v63, v64,
   v65, v66, v67).
7. **Decalques:**
   - «achever de» → «leva inteiramente a» (v65); «tout autre que» → «bem
     diferente do que» (v67); «faire l’ornement» → «ser o ornamento» (v67);
   - «c’est à qui» → «é ver quem» (v62); «il n’y a sorte de… que» → «não
     há… que» (v60);
   - «en être quitte pour la peur» → «livrar-se só com o susto» (v60);
   - «L’autre a beau» → «Em vão o outro» (v61, v62);
   - «n’avoir pas plus tôt… que» → «mal…» (v61);
   - «Va seulement», «Pars toujours» → «Vai lá», «Vai assim mesmo» (v59).
8. **O presente do relato:** «lui dit-il», «lui dit-elle», num relato no
   presente, é «diz-lhe» (v60 §5, v68 §6), não «disse-lhe».
9. **Notas** (6.8):
   - o título do sermão do Padre Lejeune se traduz (v65 nota 4), como no
     v46, no v48 e no v58;
   - a nota de 1883 que explica uma palavra do texto acompanha o
     tratamento do texto: «Fica em repouso.» (v62 nota 21);
   - a referência que parece errada fica como a edição dá e vai em «O que
     ficou como a edição dá» (v61 nota 20, v63 nota 7, v68 nota 7).

#### v59

**Decisões G:**

- G-01 «meu amigo» sem trecho em «tu» nos §3 e §23: confirmado; nenhuma forma de 2ª pessoa o segue.
- G-02 «Se fores bem boazinha»: confirmado.
- G-03 «tu» entre a filha, a vizinha, a mãe e o pregador à mãe do relato: confirmado (6.2).
- G-04 «o senhor» da testemunha ao pregador: confirmado (R-v28-01).
- G-05 a G-08 vocabulário e nomes («nabos», como no v34; «enfaixar», «amas», «padrinhos e madrinhas», «Eliézer», «Macabeus»): confirmados.
- G-09 Limitação registrada.
- Sem pergunta: no §19, o «tu» à «ma mère» vai até o fim do parágrafo (R-v59-06); «Vas seulement» → «Vai lá» (R-v59-11).

**Correções aplicadas pelo revisor (11):**

- **R-v59-01** (§2): «Ai, não ouso dizê-lo,» → «Ai, não ouso dizer-vo-lo,». «je n'ose vous le dire»: faltava o «vos».
- **R-v59-02** (§2): «mostrar em todo o seu dia.» → «mostrar em toda a sua luz.». «montrer dans tout son jour»: «jour» aqui é a luz, não o dia.
- **R-v59-03** (§25): «mostrar-vos em todo o seu dia a grandeza» → «mostrar-vos em toda a sua luz a grandeza». como R-v59-02.
- **R-v59-04** (§5): «Vê-las, essas pobres bichinhas» → «Vê-as, essas pobres bichinhas». «Voyez-les», imperativo no «tu» do trecho: «vê-as»; «vê-las» não existe.
- **R-v59-05** (§5): «ouves-as chorar» → «ouve-las chorar». «vous les entendez» no «tu»: «ouves» + «as» dá «ouve-las».
- **R-v59-06** (§19): «Além disso, examinai o que acontecerá quando lhe tiverdes dado a liberdade de ir a toda parte aonde a levar a sua pobre cabeça desmiolada. Quereis que faça conhecimentos para se estabelecer.» → «Além disso, examina o que acontecerá quando lhe tiveres dado a liberdade de ir a toda parte aonde a levar a sua pobre cabeça desmiolada. Queres que faça conhecimentos para se estabelecer.». o pregador continua a falar à «ma mère» de «Regardez en arrière» («lui» é a filha dela): o «tu» vai até «pour s'établir» (6.2; R-L3-01).
- **R-v59-07** (§19): «Se duvidais disso o mínimo do mundo,» → «Se duvidais disso por pouco que seja,». «le moins du monde»: decalque.
- **R-v59-08** (§19): «Parte sempre, meu filho,» → «Vai assim mesmo, meu filho,». «Pars toujours»: «toujours» é «assim mesmo», não «sempre».
- **R-v59-09** (§21): «parte sempre; sê ajuizada» → «vai assim mesmo; sê ajuizada». como R-v59-08.
- **R-v59-10** (§25): «sem poder fazer-vos tudo conhecer.» → «sem poder dar-vos a conhecer tudo.». «vous tout faire connaître»: a ordem do francês não serve ao português.
- **R-v59-11** (§19): «Vai apenas, nunca sais» → «Vai lá, nunca sais». «Vas seulement» (por «Va seulement») é incentivo, «vai lá»; «Vai apenas» é decalque.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v60

**Decisões G:**

- G-01 → «vós», «Talvez creiais» (R-v60-01): o sorriso é feito a «vous», e nada marca o singular.
- G-02 o missionário à mulher do povo em «tu»: confirmado (6.2).
- G-03 «vós» com «entrés deux»: confirmado (plural).
- G-04 «tu» com «un homme de rien» e «vós» com «malheureux pécheurs»: confirmados (o predicado no singular marca o singular).
- G-05 «Conf. Lib. IX, cap. VIII» como a edição dá: confirmado (precedente nos fechados).
- G-06 «Mogúncia», «MANÉ, TÉCEL, FARES»: confirmados.
- G-07 «estalagem» e «rola»: confirmados; a nota 6 de 1883 explica «roule», que fica ao pé da letra.
- G-08 «mais ou menos»: confirmado.
- G-09 Limitação registrada. Na nota 12, «gui» e «vine» do latim de 1893 ficam como a edição dá.

**Correções aplicadas pelo revisor (13):**

- **R-v60-01** (§5): «“Talvez creias fazer-me medo» → «“Talvez creiais fazer-me medo». responde G-01: o sorriso é feito a «vous» («vous feront un petit sourire», «vos farão»), o mesmo «vous» de «si vous les menacez»; a fala responde a esse «vós».
- **R-v60-02** (§5): «disse-lhe o Espírito Santo» → «diz-lhe o Espírito Santo». «lui dit l'Esprit-Saint»: presente, como «nous dit» nos fechados.
- **R-v60-03** (§8): «e supõem-se toda sorte de más qualidades a um bêbado!» → «e atribui-se toda sorte de más qualidades a um bêbado!». «l'on suppose … à un ivrogne»: «supor a alguém» não se diz; e o verbo concorda com «sorte».
- **R-v60-04** (§9): «não há sorte de sujeiras e infâmias que não vomite» → «não há sujeira nem infâmia que não vomite». «il n'y a sorte de»: decalque (R-v57-15, R-v58-04).
- **R-v60-05** (§9): «vereis cometer ações» → «vê-lo-eis cometer ações». «vous lui verrez commettre»: faltava o pronome.
- **R-v60-06** (§14): «Mas ele não ficou livre só com o medo,» → «Mas ele não se livrou só com o susto,». «en être quitte pour la peur»: a locução portuguesa é «livrar-se só com o susto».
- **R-v60-07** (§18): «e a quem lhe aconteceu um dia desagradar,» → «e a quem ela veio um dia a desagradar,». «à laquelle il lui arriva un jour de déplaire»: o decalque ficava ambíguo.
- **R-v60-08** (§20): «porque isso prova que não se lhes parece.» → «porque isso prova que não nos parecemos com eles.». «se» indeterminado com pronome oblíquo (R-v41-09): 1ª pessoa do plural.
- **R-v60-09** (§20): «Escuta o que nos diz o profeta Isaías:» → «Escutai o que nos diz o profeta Isaías:». «Écoutez ce que nous dit le prophète Isaïe»: imperativo ao auditório, que devolve o «vós» (R-v41-15).
- **R-v60-10** (§20): «Eis alguns que te dizem ainda:» → «Eis alguns que vos dizem ainda:». como R-v60-09; o «tu» volta no «mon ami» seguinte.
- **R-v60-11** (§20): «procura-se logo tomá-lo de volta.» → «procuram logo tomá-lo de volta.». «on leur fait … on tâche»: o mesmo sujeito de «Fazem-nos assinar».
- **R-v60-12** (§21): «meus irmãos? Eis. É entrar» → «meus irmãos? Ei-la. É entrar». «la voici» (a conclusão): «Ei-la» (fórmula fixa).
- **R-v60-13** (§23): «para tentar se o Senhor ainda quererá» → «para ver se o Senhor ainda quererá». «pour essayer, si»: decalque.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v61

**Decisões G:**

- G-01 → a pergunta positiva que 1883 fecha com ponto nega: «não poderia viver sem derramar…» (R-v61-05; R-L3-03).
- G-02 «viver em desunião»: confirmado.
- G-03 «juramento» e «jura»: confirmados.
- G-04 → «tu» de Natã a Davi (R-v61-12): o profeta ao rei, como R-v50-15.
- G-05 a vírgula do aposto: confirmada; vai em «Erros da edição lidos pelo sentido».
- G-06 a negativa sem «?» afirma: confirmado.
- G-07 a nota 20 fica como a edição dá; o versículo dado não é o das vestes rasgadas, e isso vai em «O que ficou como a edição dá».
- G-08 «rei-profeta» em minúscula, como o francês aqui: confirmado (os fechados dão «Rei-Profeta» quando o francês tem maiúscula).
- G-09 «Finéias», «madianita», «quados»: confirmados (como «Senaquerib», precedente).
- G-10 a G-12 «mal caduco», «cão de filho», «rabugentos», «salário»: confirmados.
- G-13 Limitação registrada.
- Sem pergunta: as notas 14 e 15, só de nome e data, ficam em francês (R-v61-16, -17; ponto 5 do ciclo 5).

**Correções aplicadas pelo revisor (17):**

- **R-v61-01** (§1): «O outro, em vão se lança a seus pés para lhe pedir graça,» → «Em vão o outro se lança a seus pés para lhe pedir graça,». «L'autre a beau se jeter»: a vírgula separava o sujeito do verbo.
- **R-v61-02** (§2): «não se deve deixar de vos acusar deles.» → «não deveis deixar de vos acusar deles.». «il ne faut pas manquer de vous en accuser»: com «se deve», o «vos» passava a objeto («acusar-vos» outro alguém).
- **R-v61-03** (§2): «Pode-se, às vezes, diz-nos ele, irar-se sem ofender a Deus,» → «Podemos, às vezes, diz-nos ele, irar-nos sem ofender a Deus,». «pode-se irar-se»: dois «se»; 1ª pessoa do plural (R-v41-09).
- **R-v61-04** (§2): «e que os vossos pastores nada dissessem» → «e os vossos pastores nada dissessem». «et que» repete o «si» do francês; em português o «que» sobra.
- **R-v61-05** (§3): «uma mulher que se tivesse tornado culpada de tal crime, poderia, porventura, viver sem derramar dia e noite torrentes de lágrimas, e sem dizer-se» → «uma mulher que se tivesse tornado culpada de tal crime não poderia viver sem derramar dia e noite torrentes de lágrimas e sem dizer-se». responde G-01: pergunta positiva que a edição fecha com ponto nega (R-L3-03).
- **R-v61-06** (§4): «Mas a cólera, as impaciências não tardam a destruir essa calma, e a imagem da divindade desaparece.» → «Mas, mal a cólera e as impaciências destroem essa calma, a imagem da divindade desaparece.». «n'ont pas plus tôt détruit … que»: «mal … »; «não tardam a» mudava o sentido.
- **R-v61-07** (§5): «dizer-lhes uma palavra de boa graça» → «dizer-lhes uma palavra amável». «un mot de bonne grâce»: decalque.
- **R-v61-08** (§6): «Se se refletisse bem, ao empregar a língua,» → «Se refletíssemos bem, ao empregar a nossa língua,». «si l'on réfléchissait … sa langue»: 1ª pessoa do plural (R-v41-09), que evita o «se» dobrado.
- **R-v61-09** (§6): «poder-se-ia servir dela para ultrajar» → «poderíamos servir-nos dela para ultrajar». como R-v61-08: «servir-se» com «se» indeterminado.
- **R-v61-10** (§10): «degolando-os fazemos apenas dar a morte ao seu corpo» → «degolando-os apenas damos a morte ao seu corpo». «nous ne faisons que donner»: «fazemos apenas dar» é decalque.
- **R-v61-11** (§12): «que se blasfema quando se atribui a Deus alguma coisa que ele não tem, ou que não lhe convém; quando se lhe tira o que lhe convém, ou, enfim, quando se atribui a si o que só é devido a Deus.» → «que blasfemamos quando atribuímos a Deus alguma coisa que ele não tem, ou que não lhe convém; quando lhe tiramos o que lhe convém, ou, enfim, quando atribuímos a nós mesmos o que só é devido a Deus.». «se» indeterminado com pronome oblíquo («se lhe tira»): 1ª pessoa do plural, como o «nous blasphémons» que segue (R-v41-09).
- **R-v61-12** (§13): «Já que fostes a causa de se ter blasfemado contra Deus, o vosso filho morrerá, e os castigos não sairão da vossa casa durante a vossa vida» → «Já que foste a causa de se ter blasfemado contra Deus, o teu filho morrerá, e os castigos não sairão da tua casa durante a tua vida». responde G-04: 6.2, o profeta ao rei em «tu» (R-v50-15); o «vous» a uma só pessoa no relato não pede outra marca de singular.
- **R-v61-13** (§13): «Essas blasfêmias foram sempre em horror» → «Essas blasfêmias foram sempre tidas em horror». «ont toujours été en horreur»: faltava o verbo.
- **R-v61-14** (§18): «maldições. Pois bem, escutai» → «maldições; pois bem, escutai». a edição dá ponto e vírgula antes de «hé bien !».
- **R-v61-15** (§21): «Ah! infeliz, as vossas maldições» → «Ah! infelizes, as vossas maldições». «malheureux» com «vos malédictions» e «vous»: plural, como o resto do trecho.
- **R-v61-16** (nota 14 (1893)): «RIBADENEIRA, em 25 de agosto.» → «RIBADENEIRA, au 25 Août.». referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08).
- **R-v61-17** (nota 15 (1893)): «RIBADENEIRA, em 13 de outubro.» → «RIBADENEIRA, au 13 octobre.». como R-v61-16.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v62

**Decisões G:**

- G-01 → «tu» dos filhos ao pai (R-v62-21 a -25): o filho ao pai não está na lista de deferência (6.2), como no v59.
- G-02 o doente ao amigo em «tu»: confirmado.
- G-03 «vós» com «presque tous»: confirmado.
- G-04 o trecho em «tu» do §9: confirmado.
- G-05 as palavras de dialeto: confirmadas, salvo «riote» → «vencilho» (R-v62-15), que é o atilho do feixe descrito pela nota 19.
- G-06 → «Fica em repouso.» (R-v62-27): a nota explica «dorme tranquilo», que está no «tu».
- G-07 → «vós» desde «Dizei-me» (R-v62-20): a resposta «Vous vous en êtes bien gardés» é plural.
- G-08 a G-11 «Ep. St. Ad Macedonium», «prouvera a Deus», «Santo Hilário», «Como,», «muito bem!...»: confirmados.
- G-12 Limitação registrada.

**Correções aplicadas pelo revisor (27):**

- **R-v62-01** (§2): «aqueles que poderíamos conservar» → «aqueles que podemos conservar». «ceux que nous pouvons conserver»: presente.
- **R-v62-02** (§5): «eu te farei tê-la bem.» → «eu farei com que a tenhas.». «je vous la ferai bien avoir»: «farei tê-la bem» não se diz.
- **R-v62-03** (§5): «Esse pobre homem, em vão se defendeu,» → «Em vão esse pobre homem se defendeu,». «eut beau se défendre»: a vírgula separava o sujeito do verbo (como R-v61-01).
- **R-v62-04** (§5): «ordenou que se lhes cortasse a cabeça a todos, e que se pusessem em cestos» → «ordenou que cortassem a cabeça a todos, e que as pusessem em cestos». «se» indeterminado com pronome oblíquo («se lhes»).
- **R-v62-05** (§6): «jamais os raptores do bem alheio veriam a Deus» → «jamais os que roubam o bem alheio veriam a Deus». «ravisseurs du bien d'autrui»: «raptor» é quem rapta pessoas.
- **R-v62-06** (§7): «Da parte dos seus patrões, os criados são culpados» → «Para com os seus patrões, os criados são culpados». «du côté de leurs maîtres»: «para com», como na frase anterior; «da parte de» inverte o sentido.
- **R-v62-07** (§7): «se se refletisse um pouco, a vaidade não subiria tão alto? O que há de mais infeliz é que, não só prodigalizais um bem que vos faltará; mas perdeis a vossa pobre alma.» → «se refletíssemos um pouco, a vaidade não subiria tão alto? O que há de mais infeliz é que, não só prodigalizas um bem que te faltará; mas perdes a tua pobre alma.». o «ma sœur» abre o «tu» (R-v27-01), que vai até o fim do parágrafo; «si l'on réfléchissait»: 1ª pessoa do plural (R-v41-09).
- **R-v62-08** (§8): «Todo o mundo o foge e o despreza.» → «Todo o mundo foge dele e o despreza.». «fugir» pede «de».
- **R-v62-09** (§8): «ora, se o pagassem mais do que vale» → «ora, ainda que o pagassem mais do que vale». «or, ils le paieraient plus que cela ne vaut, ils sont obligés»: concessiva, não condição.
- **R-v62-10** (§9): «Não é preciso enganar-me,» → «Não me deveis enganar,». «Il ne faut pas me tromper»: o comprador fala ao vendedor; «não é preciso» diz que é desnecessário.
- **R-v62-11** (§10): «e os receberão rindo.» → «e os repreenderão rindo.». «les reprendront en riant»: «reprendre» é repreender.
- **R-v62-12** (§10): «pediu aos juízes que se fizessem vir os seus pais» → «pediu aos juízes que mandassem vir os seus pais». «que l'on fît venir»: «fazer vir» com «se» não se diz.
- **R-v62-13** (§12): «Se se os faz trabalhar a preços feitos[^15]» → «Se os fazem trabalhar a preços feitos[^15]». «se se os» é impossível em português.
- **R-v62-14** (§13): «retêm-lhe o preço do seu salário» → «reter-lhe-ão o preço no salário». «ils lui en retiendront le prix sur son gage»: futuro, e «retenir sur» é «reter no».
- **R-v62-15** (§13): «um cabo de picareta, um vime[^19]» → «um cabo de picareta, um vencilho[^19]». responde G-05: a nota 19 diz «un lien de gerbe»; o vencilho é o atilho de vara ou palha que ata o feixe; o vime é o material.
- **R-v62-16** (§15): «e, depois disso, se julgarão em segurança.» → «e, depois disso, se julgará em segurança.». o sujeito é «Há quem».
- **R-v62-17** (§15): «e não do vosso próximo.» → «e não do dinheiro do vosso próximo.». «et non pas de celui de votre prochain»: faltava «do dinheiro».
- **R-v62-18** (§16): «é a quem será o mais esperto» → «é ver quem será o mais esperto». «c'est à qui sera»: decalque.
- **R-v62-19** (§16): «se, ao contrário, se lhes insiste que restituam,» → «se, ao contrário, os instam a restituir,». «se» indeterminado com pronome oblíquo.
- **R-v62-20** (§17): «Dize-me, satisfizeste, pois, bem a todas as pequenas injustiças que os teus pais tinham feito?» → «Dizei-me, satisfizestes, pois, bem a todas as pequenas injustiças que os vossos pais tinham feito?». responde G-07: a resposta «Vous vous en êtes bien gardés» é plural e responde a esta pergunta; o «vós» começa em «Dites-moi».
- **R-v62-21** (§19): «Pai, o senhor sabe, esse bem que nos deixa não é nosso» → «Pai, tu sabes, esse bem que nos deixas não é nosso». responde G-01: o filho ao pai não está na lista de deferência (6.2); «tu», como no v59 §18.
- **R-v62-22** (§19): «a que o senhor fosse condenado.» → «a que fosses condenado.». como R-v62-21.
- **R-v62-23** (§19): «Se o senhor não devolve, irá para o inferno.» → «Se não devolves, irás para o inferno.». como R-v62-21.
- **R-v62-24** (§19): «quereria o senhor desonrar-se e a nós também, fazendo-se passar por um desonesto? Quereria reduzir-nos» → «quererias desonrar-te e a nós também, fazendo-te passar por um desonesto? Quererias reduzir-nos». como R-v62-21.
- **R-v62-25** (§19): «Meu pai, o senhor teme, pois, o inferno? Vá, habitua-se a tudo: dentro de oito dias, o senhor estará acostumado a ele...» → «Meu pai, temes, pois, o inferno? Vai, habituamo-nos a tudo: dentro de oito dias, estarás acostumado a ele...». como R-v62-21; «l'on s'habitue»: 1ª pessoa do plural (R-v41-09).
- **R-v62-26** (§20): «Que sois bem cegos!» → «Como sois terrivelmente cegos!». «fameusement aveugles»: o advérbio não ficava; «Que sois» não é exclamação portuguesa.
- **R-v62-27** (nota 21 (1883)): «Ficai em repouso.» → «Fica em repouso.». responde G-06: a nota explica «dorme tranquilo», que está no «tu».

**Veredito:** APROVADO PARA FECHAMENTO.

#### v63

**Decisões G:**

- G-01 «tu» de São Jerônimo à morte: confirmado.
- G-02 o bispo ao camponês em «tu»: confirmado (o padre a um fiel, 6.2).
- G-03 «o senhor» ao papa: confirmado (o leigo ao padre ou ao bispo, 6.2).
- G-04 «não deixam de ir», «Ora, meus irmãos,»: confirmados.
- G-05 a nota 7 fica «Rm 12,24.», como a edição dá; o texto do §4 é Rm 7,24, e isso vai em «O que ficou como a edição dá» (o revisor não o conferiu num texto bíblico).
- G-06 e G-07 «jusio» e a aspa de fechamento sem a de abertura, como a edição dá: confirmados.
- G-08 a G-23 fórmulas, vocabulário e nomes: confirmados (G-09, «A multidão… queriam», é silepse da edição).
- G-24 Limitação registrada.
- Sem pergunta: as referências de Ribadeneira e os «Ibid.» só de nome e data ficam em francês (R-v63-07 a -12; ponto 5 do ciclo 5).

**Correções aplicadas pelo revisor (12):**

- **R-v63-01** (§3): «como se pode apegar tanto a ti!» → «como podemos apegar-nos tanto a ti!». «comment peut-on s'attacher»: «apegar-se» com «se» indeterminado; 1ª pessoa do plural (R-v41-09).
- **R-v63-02** (§10): «depois de ter compadecido dos seus sofrimentos» → «depois de se ter compadecido dos seus sofrimentos». «compadecer-se» é pronominal.
- **R-v63-03** (§12): «a sua só presença o firmará» → «só a sua presença o firmará». «sa seule présence»: «só» antes do possessivo.
- **R-v63-04** (§12): «que se lhe fale de Deus e das suas graças» → «que lhe falem de Deus e das suas graças». «se» indeterminado com pronome oblíquo.
- **R-v63-05** (§12): «que se lhe fale dos últimos sacramentos» → «que lhe falem dos últimos sacramentos». como R-v63-04.
- **R-v63-06** (§15): «vivéis no pecado» → «viveis no pecado». erro de digitação.
- **R-v63-07** (nota 11 (1893)): «RIBADENEIRA, em 14 de abril.» → «RIBADENEIRA, au 14 avril.». referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08).
- **R-v63-08** (nota 12 (1893)): «Ibid. em 23 de janeiro, São Clemente» → «Ibid. au 23 janvier, São Clemente». como R-v63-07: a referência fica; o nome do santo que a segue se traduz (R-v41-26).
- **R-v63-09** (nota 14 (1893)): «RIBADENEIRA em 1º de fevereiro.» → «RIBADENEIRA au 1er février.». como R-v63-07.
- **R-v63-10** (nota 15 (1893)): «RIBADENEIRA em 30 de novembro» → «RIBADENEIRA au 30 novembre». como R-v63-07.
- **R-v63-11** (nota 16 (1893)): «Ibid. em 26 de janeiro» → «Ibid. au 26 janvier». como R-v63-07.
- **R-v63-12** (nota 23 (1893)): «RIBADENEIRA, em 10 de setembro» → «RIBADENEIRA, au 10 septembre». como R-v63-07.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v64

**Decisões G:**

- G-01 a cruz em «vós» ou «tu», como o francês: confirmado.
- G-02 a G-04 confirmados (G-03: a pergunta positiva com ponto nega, R-L3-03; «crucifixo»).
- G-05 o começo do «tu» no «mon ami» do §19: confirmado; o fim vai até o fim do parágrafo (R-v64-24).
- G-06 a G-14 confirmados.
- G-15 → «um Pai-Nosso e uma Ave-Maria» (R-v64-22), como no v16.
- G-16 a G-20 confirmados (G-18: a divisão dos §16 a §18 é a da edição, decidida na Etapa 1; vai em «O que ficou como a edição dá»).
- G-21 «RIBADENERIA» fica: confirmado; a data fica em francês, «au 26 septembre» (R-v64-28).
- G-22 e G-23 confirmados.
- G-24 Limitação registrada.
- Sem pergunta: as notas 2 e 12, só de nome e data, ficam em francês, com a grafia de cada uma (R-v64-26, -27; ponto 5 do ciclo 5).

**Correções aplicadas pelo revisor (28):**

- **R-v64-01** (§2): «para os encher de toda sorte de bens» → «para as encher de toda sorte de bens». «pour les remplir»: «les» são as mãos do Pai eterno.
- **R-v64-02** (§2): «a só presença desta cruz fará» → «só a presença desta cruz fará». «la seule présence»: «só» antes do artigo (como R-v63-03).
- **R-v64-03** (§3): «É ainda uma cruz invisível esses escárnios» → «São ainda uma cruz invisível esses escárnios». concordância com «esses escárnios, esses desprezos».
- **R-v64-04** (§5): «esse pecado só a precipitará» → «só esse pecado a precipitará». «ce péché seul»: «esse pecado só a precipitará» lê-se «apenas a precipitará».
- **R-v64-05** (§7): «Que se exporá aos vossos olhos, que se porá entre as vossas mãos, que se vos aplicará nos lábios?» → «Que exporão aos vossos olhos, que porão entre as vossas mãos, que vos aplicarão nos lábios?». «se» indeterminado com pronome oblíquo («se vos»).
- **R-v64-06** (§7): «Que nome se vos fará pronunciar nesse momento?» → «Que nome vos farão pronunciar nesse momento?». como R-v64-05.
- **R-v64-07** (§7): «nunca fugi ou desprezei a vossa cruz» → «nunca fugi da vossa cruz nem a desprezei». «fugir» pede «de».
- **R-v64-08** (§8): «multiplicar-lhe o número: faz dela o ornamento especial» → «multiplicar o seu número: faz delas o ornamento especial». «en multiplier le nombre… elle en fait… elle les place»: são as cruzes, no plural, como em «coloca-as».
- **R-v64-09** (§8): «como um coração por pouco que seja sensível nele encontra consolações e lágrimas!» → «quantas consolações e lágrimas nele encontra um coração por pouco sensível que seja!». «que de consolations et de larmes»: exclamação de quantidade.
- **R-v64-10** (§9): «que faziam disso uma honra e uma santa alegria de trazer» → «que tinham por honra e santa alegria trazer». «se faisaient un honneur… de porter»: decalque.
- **R-v64-11** (§11): «e que, achando-vos numa casa, não ousais fazer o sinal da cruz antes de comer, ou então que, para o fazer,» → «e quando, achando-vos numa casa, não ousais fazer o sinal da cruz antes de comer, ou então quando, para o fazer,». «et que… ou bien que» retomam «lorsque»: em português repete-se «quando».
- **R-v64-12** (§11): «toda a ocupação das suas filhas não é senão no adorno e no desejo de agradar» → «toda a ocupação das suas filhas está só no adorno e no desejo de agradar». «n'est que dans la parure»: «não é senão no» não se diz.
- **R-v64-13** (§12): «parecem premir continuamente a justiça de Deus» → «parecem instar continuamente a justiça de Deus». «presser la justice»: instar; «premir» é apertar.
- **R-v64-14** (§12): «o efeito que deveis esperar delas» → «o efeito que devíeis esperar delas». «que vous deviez en attendre»: imperfeito.
- **R-v64-15** (§12): «Oh! como a religião perdeu, pois, da sua antiga beleza!» → «Oh! quanto a religião perdeu, pois, da sua antiga beleza!». «que la religion a donc perdu de»: quantidade.
- **R-v64-16** (§12): «em que infeliz século chegamos, pois!» → «a que infeliz século chegamos, pois!». «chegar a».
- **R-v64-17** (§13): «exprimiam assim a sua gratidão de ter ele querido» → «exprimiam assim a sua gratidão por ter ele querido». «reconnaissance de ce que»: «gratidão por».
- **R-v64-18** (§13): «a vossa gratidão de ter ele querido» → «a vossa gratidão por ter ele querido». como R-v64-17.
- **R-v64-19** (§13): «quando tiverdes debulhado o vosso trigo» → «quando tivésseis debulhado o vosso trigo». a recomendação é passada («não vos tinha eu recomendado»).
- **R-v64-20** (§13): «Ah! antes, estai espantados de que» → «Ah! antes, espantai-vos de que». «soyez dans l'étonnement»: imperativo natural.
- **R-v64-21** (§15): «para nos salvar todos do inferno» → «para nos salvar a todos do inferno». «nous sauver tous»: «a todos».
- **R-v64-22** (§12): «um Pater e uma Ave de joelhos» → «um Pai-Nosso e uma Ave-Maria de joelhos». responde G-15: precedente do v16 («un Pater et un Ave à genoux» → «um Pai-Nosso e uma Ave-Maria»).
- **R-v64-23** (§19): «É boa marca;» → «É bom sinal;». «c'est bonne marque»: «bom sinal».
- **R-v64-24** (§19): «Sabeis quando seria preciso chorar? Não sei se o compreendereis; mas seria precisamente se, ao contrário, não tivésseis nada a sofrer, se todo o mundo vos estimasse e vos respeitasse; deveríeis invejar os que têm a felicidade de passar a vida no sofrimento, nos desprezos e na pobreza. Esqueceis, pois, que, no vosso batismo, aceitastes uma cruz, que só deveis deixar na morte, e que é a chave de que vos servireis para abrir a porta do céu! Esqueceis, pois, estas palavras do Salvador: “Meu filho, se queres vir após mim, toma a tua cruz e segue-me,” não um dia, não uma semana, nem um ano, mas toda a vossa vida[^13].» → «Sabes quando seria preciso chorar? Não sei se o compreenderás; mas seria precisamente se, ao contrário, não tivesses nada a sofrer, se todo o mundo te estimasse e te respeitasse; deverias invejar os que têm a felicidade de passar a vida no sofrimento, nos desprezos e na pobreza. Esqueces, pois, que, no teu batismo, aceitaste uma cruz, que só deves deixar na morte, e que é a chave de que te servirás para abrir a porta do céu! Esqueces, pois, estas palavras do Salvador: “Meu filho, se queres vir após mim, toma a tua cruz e segue-me,” não um dia, não uma semana, nem um ano, mas toda a tua vida[^13].». responde o fim de G-05: o «mon ami» abre o «tu» (R-v27-01) e nada o fecha antes do fim do parágrafo (nem «M.F.», nem plural, nem imperativo ao auditório), como R-v59-06; assim «toda a tua vida» também concorda com as palavras do Salvador.
- **R-v64-25** (nota 5 (1883)): «esse pecado só a precipitaria» → «só esse pecado a precipitaria». como R-v64-04.
- **R-v64-26** (nota 12 (1893)): «Ribadénéira, em 14 de abril.» → «Ribadénéira, au 14 avril.». referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08).
- **R-v64-27** (nota 2 (1893)): «RIBADENEIRA, em 14 de dezembro.» → «RIBADENEIRA, au 14 décembre.». referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08).
- **R-v64-28** (nota 9 (1893)): «RIBADENERIA, em 26 de setembro» → «RIBADENERIA, au 26 septembre». como R-v64-26; a grafia «RIBADENERIA» da edição fica (G-21).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v65

**Decisões G:**

- G-01 a G-04 «tu» nas falas de relato a uma só pessoa: confirmados; nenhum dos casos está na lista de deferência (6.2), e o profeta ao rei é «tu» (R-v50-15).
- G-05 → «quem não ficaria tocado de compaixão…!» (R-v65-14), como no v07.
- G-06 a G-20 confirmados.
- G-21 Limitação registrada (nota 10).
- G-22 e G-23 confirmados.
- G-24 Limitação registrada.
- Sem pergunta: o título do sermão do Padre Lejeune, na nota 4, se traduz (R-v65-15), como no v46, no v48 e no v58.

**Correções aplicadas pelo revisor (15):**

- **R-v65-01** (§1): «para conservar neles uma tão bela virtude» → «para conservar nelas uma tão bela virtude». concorda com «pessoas».
- **R-v65-02** (§5): «nada vemos nele senão de grande» → «nada vemos nele que não seja grande». «rien en lui que de grand»: «senão de grande» não se diz.
- **R-v65-03** (§6): «o Filho de Deus só veio à terra por esse só» → «o Filho de Deus veio à terra só por ele». «pour celui-là seul»: o «só» repetido.
- **R-v65-04** (§8): «essa missão acaba inteiramente de pôr o cúmulo à sua glória» → «essa missão leva inteiramente ao cúmulo a sua glória». «achève de mettre le comble»: «acaba de pôr» diz em português que acabou de acontecer.
- **R-v65-05** (§9): «A água só lhe bastava como bebida» → «Só a água lhe bastava como bebida». «L'eau seule»: «só» antes do artigo (como R-v63-03).
- **R-v65-06** (§9): «mandou uma vez a um anjo ir levar alimento» → «mandou uma vez um anjo ir levar alimento». «mandar» com infinitivo pede objeto direto.
- **R-v65-07** (§10): «a sua só presença começasse» → «só a sua presença começasse». como R-v63-03.
- **R-v65-08** (§11): «Cria-se ver nele o profeta Elias voltado à terra e subido no seu carro todo de fogo» → «Julgavam ver nele o profeta Elias de volta à terra e montado no seu carro todo de fogo». «L'on croyait voir»: «cria-se» lê-se «cria-se» de «criar»; «monté sur son char»: montado.
- **R-v65-09** (§13): «quando não querem dá-los a nós» → «quando não no-los querem dar». colocação dos pronomes.
- **R-v65-10** (§14): «há bem diferença entre» → «há grande diferença entre». «il y a bien de la différence»: decalque.
- **R-v65-11** (§14): «mas isso só é dito por algumas virtudes particulares» → «mas isso só é dito de algumas virtudes particulares». «dito por» lê-se como agente.
- **R-v65-12** (§14): «Ainda, termina por assegurar» → «E ainda termina assegurando». «Encore, il finit par»: decalque.
- **R-v65-13** (§17): «mandou ao carrasco ir cortar a cabeça a João» → «mandou o carrasco ir cortar a cabeça a João». como R-v65-06.
- **R-v65-14** (§17): «Ai, meus irmãos, todos ficariam tocados de compaixão à vista de tantas crueldades!» → «Ai, meus irmãos, quem não ficaria tocado de compaixão à vista de tantas crueldades!». responde G-05: a exclamação do francês lê-se bem em português com «quem não…!» (cf. v07 «quem não ficaria tocado?»); a conversão em afirmativa não era necessária.
- **R-v65-15** (nota 4 (1893)): «De la naissance, vie et mort de saint Jean-Baptiste.» → «Do nascimento, vida e morte de São João Batista.». o título do sermão de Lejeune traduz-se (precedente das notas Lejeune).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v66

**Decisões G:**

- G-01 → «tu» no coro dos jovens a Antíoco: «disso não és senhor», «podes fazer-nos sofrer» (R-v66-01); o «vous» a um só, dentro do relato, é «tu».
- G-02 a G-24 confirmados (G-15 «sortilégios»; G-21 «Via-Sacra» e «terço», como no v16).
- G-25 Limitação registrada.
- Sem pergunta: no §13, a forma «ne l’avaient pas chassé», decidida na 1C2-05, traduzida «não os tivessem expulsado», os demônios; a nota 6, com verbo, guarda a grafia «Ribadénéira» (R-v66-17).

**Correções aplicadas pelo revisor (17):**

- **R-v66-01** (§1): «aqui estamos, podeis fazer-nos sofrer, os nossos corpos estão em vosso poder; mas a nossa fé, o nosso amor, nisso não sois o senhor, não tendes império algum sobre nós; não espereis, pois, que façamos» → «aqui estamos, podes fazer-nos sofrer, os nossos corpos estão em teu poder; mas a nossa fé, o nosso amor, disso não és senhor, não tens império algum sobre nós; não esperes, pois, que façamos». responde G-01: «vous» a um só, dentro da narrativa, é «tu» (6.2); não há «vós» entre personagens; os irmãos falam a Antíoco em «tu» também nos §5 e §6 (G-02).
- **R-v66-02** (§1): «Ai, quantos entre nós que,» → «Ai, quantos há entre nós que,». «combien parmi nous qui»: em português pede «há».
- **R-v66-03** (§2): «Se se achavam alguns judeus» → «Se achavam alguns judeus». «se» repetido.
- **R-v66-04** (§2): «esses terrores que se começava a espalhar» → «esses terrores que começavam a espalhar». «se» indeterminado com objeto no plural; 3ª pessoa do plural.
- **R-v66-05** (§2): «e de morrer antes que violá-la» → «e de morrer em vez de violá-la». «plutôt que»: «em vez de» (fórmula fixa, como na epígrafe).
- **R-v66-06** (§3): «preferiu a morte em vez de obedecer» → «preferiu a morte a obedecer». «préférer… plutôt que»: «preferir X a Y» (precedente v11, «preferido a morte a desagradar»).
- **R-v66-07** (§4): «preferiu a morte em vez de fingir» → «preferiu a morte a fingir». como R-v66-06.
- **R-v66-08** (§4): «Preferiram perder a sua alma, ultrajar a Deus, em vez de suportar» → «Preferiram perder a sua alma, ultrajar a Deus, a suportar». como R-v66-06.
- **R-v66-09** (§4): «que pisam aos pés essa lei santa» → «que calcam aos pés essa lei santa». «fouler aux pieds»: «calcar aos pés».
- **R-v66-10** (§5): «entrego-os de boa vontade para os fazerem sofrer» → «entrego-tos de boa vontade para os fazeres sofrer». «je vous les livre»: faltava o pronome do rei, a quem o irmão fala em «tu» (G-02).
- **R-v66-11** (§6): «Antíoco veio ao quarto» → «Antíoco passou ao quarto». «vint au quatrième»: passou ao seguinte.
- **R-v66-12** (§8): «a mão vingadora do Todo-Poderoso o pune visivelmente» → «a mão vingadora do Todo-Poderoso o puniu visivelmente». «le punit»: pretérito, como o resto da narrativa.
- **R-v66-13** (§8): «lhe fazia fazer tudo isso» → «o levava a fazer tudo isso». «fazer fazer».
- **R-v66-14** (§12): «vós só o reconhecereis demais um dia!» → «bem demais o reconhecereis um dia!». «vous ne reconnaîtrez que trop»: «bem demais» (fórmula fixa); «só o reconhecereis demais» não faz sentido.
- **R-v66-15** (§13): «os demônios fugiam à sua só presença» → «os demônios fugiam só à sua presença». como R-v63-03.
- **R-v66-16** (§13): «fazia-os admirados de todo o mundo» → «fazia que todo o mundo os admirasse». «les faisait admirer de tout le monde»: decalque.
- **R-v66-17** (nota 6 (1893)): «Ver Ribadeneira, em 27 de setembro.» → «Ver Ribadénéira, em 27 de setembro.». a frase com verbo se traduz; o nome fica com a grafia da nota (ponto 5 do ciclo 5; R-v49-07).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v67

**Decisões G:**

- G-01 o Amor divino e as portas do céu em «vós», como oração: confirmado.
- G-02 «que não deixa nada para achar tudo», ao pé da letra: confirmado; vai em «O que ficou como a edição dá».
- G-03 e G-04 «tu» da voz a São Francisco de Borja e de São Francisco de Paula a Luís XI: confirmados (R-v50-15).
- G-05 a grafia «Ribadénéria» e «Ribadénéira» fica: confirmado (ponto 2 do ciclo 6); a nota 4, só de nome e data, fica em francês, «Ribadénéira, au 15 août.» (R-v67-16).
- G-06 a G-14 confirmados.
- G-15 o pároco ao doente em «tu»: confirmado (o padre a um fiel, como no v63 G-02).
- G-16 a G-24 confirmados (G-19: o fidalgo ao padre «o senhor», o padre ao fidalgo «tu»).
- G-25 Limitação registrada.

**Correções aplicadas pelo revisor (16):**

- **R-v67-01** (§2): «não será sempre nada ou quase nada» → «será sempre nada ou quase nada». «ne sera toujours rien»: o «não» invertia o sentido.
- **R-v67-02** (§2): «Maria só tem a felicidade de ser a filha do Pai Eterno» → «Só Maria tem a felicidade de ser a filha do Pai Eterno». «Marie seule»: «só» antes do nome.
- **R-v67-03** (§2): «ela faz o mais belo ornamento da corte celeste» → «ela é o mais belo ornamento da corte celeste». «elle fait le plus bel ornement»: decalque.
- **R-v67-04** (§3): «É Maria que revelou aos apóstolos» → «Foi Maria que revelou aos apóstolos». concordância do tempo com «revelou».
- **R-v67-05** (§3): «É ainda Maria que levantou o estandarte da virgindade, que lhe fez conhecer todo o brilho» → «Foi ainda Maria que levantou o estandarte da virgindade, que deu a conhecer todo o seu brilho». como R-v67-04; «qui en a fait connaître»: «lhe fez conhecer» lê-se «fez Maria conhecer».
- **R-v67-06** (§6): «mas todo outro do que no dia em que o vira» → «mas bem diferente do que no dia em que o vira». «tout autre que»: decalque.
- **R-v67-07** (§9): «tão bela, tão perfeita, tão completa e tão rica de virtudes» → «tão bela, tão completa, tão perfeita e tão rica de virtudes». a ordem do francês («si belle, si accomplie, si parfaite»).
- **R-v67-08** (§11): «de nunca desprezar nem ela, nem o culto que se lhe presta» → «de nunca desprezar nem a ela, nem o culto que lhe prestam». objeto pessoal com «a»; «se» indeterminado com pronome oblíquo.
- **R-v67-09** (§11): «de ter zombado e desprezado a Santa Virgem, nas honras que se lhe prestavam» → «de ter zombado da Santa Virgem e de a ter desprezado, nas honras que lhe prestavam». «zombar» pede «de»; «se lhe» como R-v67-08.
- **R-v67-10** (§12): «Ah! disse, sim, todos os dias uma Ave-Maria;» → «Ah! é verdade que disse todos os dias uma Ave-Maria;». «j'ai bien dit»: «disse, sim» lia-se como fala de outro.
- **R-v67-11** (§14): «pisar aos pés a santa hóstia» → «calcar aos pés a santa hóstia». «fouler aux pieds» (como R-v66-09).
- **R-v67-12** (§14): «que te atraiu a essa igreja que lhe é consagrada» → «que te atraiu a esta igreja que lhe é consagrada». estão dentro da igreja («cette église»).
- **R-v67-13** (§15): «Contudo não se deve contentar com rogar-lhe» → «Contudo não nos devemos contentar com rogar-lhe». «se» indeterminado com verbo pronominal; 1ª pessoa do plural (R-v41-09).
- **R-v67-14** (§15): «fazia muitas esmolas» → «dava muitas esmolas». «dar esmola» (fórmula fixa).
- **R-v67-15** (§16): «como nos fez fazer o bem» → «como nos levou a fazer o bem». «fazer fazer».
- **R-v67-16** (nota 4 (1893)): «Ribadénéira, em 15 de agosto.» → «Ribadénéira, au 15 août.». responde G-05: referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08); a nota 1, com verbo, se traduz e guarda «Ribadénéria» (ponto 2 do ciclo 6).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v68

**Decisões G:**

- G-01 «Medianeira», como título: confirmado.
- G-02 → «tu» do Espírito Santo à Virgem (R-v68-03): fala a uma só pessoa, sem deferência da lista (6.2; R-L3-01); o vocativo «tendre colombe» marca o singular.
- G-03 a parábola em «tu», como nas Bíblias: confirmado (como a parábola do v31 §16).
- G-04 o demônio ao senhor de Q….. em «tu»: confirmado.
- G-05 «Lc 2,33» fica como a edição dá; a espada de Simeão está em Lc 2,35, e isso vai em «O que ficou como a edição dá» (o revisor não o conferiu num texto bíblico).
- G-06 «RIBADENERIA» fica: confirmado (como no v58); as datas ficam em francês (R-v68-21, -22).
- G-07 «Ecl», o Eclesiastes: confirmado («Eclo» é o Eclesiástico).
- G-08 → «E como, dir-me-eis?» (R-v68-05; 6.2).
- G-09 a G-23 confirmados.
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (22):**

- **R-v68-01** (§1): «Mas emprestai-me a vossa atenção» → «Mas prestai-me a vossa atenção». «prêtez-moi votre attention»: em português, «prestar atenção»; «emprestar» é decalque.
- **R-v68-02** (§1): «entretendo-vos do objeto» → «falando-vos do objeto». «en vous entretenant de»: decalque.
- **R-v68-03** (§3): «“Levantai-vos, diz o Espírito Santo, saí do seio de vossa mãe, vós que sois a minha mais querida, assim como a minha mais bela amante, vinde, terna pomba, cuja pureza e modéstia são sem iguais, mostrai-vos sobre a terra, aparecei ao mundo, como aquela que deve embelezar o céu e tornar a terra feliz. Vinde e aparecei com todo o brilho com que Deus vos adornou, pois sois a mais bela obra do vosso Criador.”» → «“Levanta-te, diz o Espírito Santo, sai do seio de tua mãe, tu que és a minha mais querida, assim como a minha mais bela amante, vem, terna pomba, cuja pureza e modéstia são sem iguais, mostra-te sobre a terra, aparece ao mundo, como aquela que deve embelezar o céu e tornar a terra feliz. Vem e aparece com todo o brilho com que Deus te adornou, pois és a mais bela obra do teu Criador.”». responde G-02: fala a uma só pessoa, sem deferência da lista (6.2; R-L3-01); o vocativo «tendre colombe» marca o singular, e o Cântico (Ct 2,10) está em «tu» nas Bíblias, como a parábola do v31 §16.
- **R-v68-04** (§3): «à lua no seu cheio» → «à lua na sua plenitude». «dans son plein»: decalque.
- **R-v68-05** (§5): «E como, direis?» → «E como, dir-me-eis?». responde G-08: «me direz-vous» → «dir-me-eis» (6.2).
- **R-v68-06** (§5): «quis fazer-lhe conhecer de antemão» → «quis dar-lhe a conhecer de antemão». «lui faire connaître»: «dar a conhecer» (como R-v59-10).
- **R-v68-07** (§5): «serão um dia furados e cravados» → «serão um dia traspassados e cravados». «percés»: «traspassar», como nos sermões já fechados.
- **R-v68-08** (§5): «será furada por uma cruel coroa» → «será traspassada por uma cruel coroa». como R-v68-07.
- **R-v68-09** (§5): «os suplícios que se deviam fazer o seu Filho suportar» → «os suplícios que deviam fazer o seu Filho suportar». «qu'on devait faire endurer»: sem «se» indeterminado com infinitivo e objeto; 3ª pessoa do plural (R-v41-09).
- **R-v68-10** (§5): «poupai, por favor, esse povo» → «poupai, se vos apraz, esse povo». «s'il vous plaît» dito a Deus → «se vos apraz» (6.2).
- **R-v68-11** (§6): «os ataques que o demônio lhes dava» → «os ataques que o demônio lhes movia». «livrer des attaques»: «dar ataques» lê-se como acessos.
- **R-v68-12** (§6): «Meu Filho, disse-lhe ela, graça ainda» → «Meu Filho, diz-lhe ela, graça ainda». o relato está no presente («Faz o que fez esse bom jardineiro, lança-se aos pés»).
- **R-v68-13** (§6): «Meu Filho, disse-lhe ela a cada instante» → «Meu Filho, diz-lhe ela a cada instante». «lui dit-elle à chaque instant»: presente.
- **R-v68-14** (§7): «À medida que entra na igreja» → «No momento em que entra na igreja». «A mesure qu'elle entre»: aqui é o instante, não a proporção.
- **R-v68-15** (§7): «abandonar-me-ia ele para sempre?» → «ter-me-ia ele abandonado para sempre?». «m'aurait-il abandonné»: condicional passado.
- **R-v68-16** (§7): «vai apresentar-se toda trêmula à porta da igreja» → «vai apresentar-se de novo, toda trêmula, à porta da igreja». «se représenter»: ela volta à porta.
- **R-v68-17** (§8): «Quando se ama alguém, estima-se feliz de ter dele» → «Quando amamos alguém, estimamo-nos felizes de ter dele». «se» indeterminado com verbo pronominal; 1ª pessoa do plural, como o «se amamos» que segue (R-v41-09).
- **R-v68-18** (§8): «devemos fazer disso uma honra e um dever de ter em nossas casas» → «devemos ter por honra e por dever possuir em nossas casas». «nous faire un honneur et un devoir d'avoir»: decalque; «ter por honra», como R-v64-10.
- **R-v68-19** (§10): «para a pôr na terra» → «para a sepultar». «mettre en terre»: decalque.
- **R-v68-20** (§11): «Teriam de bom grado impedido» → «Tê-lo-iam de bom grado impedido». «l'auraient… empêché»: faltava o objeto.
- **R-v68-21** (nota 10 (1893)): «RIBADENERIA, em 6 de maio.» → «RIBADENERIA, au 6 mai.». referência só de nome e data: fica em francês, como a edição dá, com a grafia da nota (ponto 5 do ciclo 5; R-v46-30; v37 G-08); a grafia «RIBADENERIA» fica (G-06).
- **R-v68-22** (nota 11 (1893)): «RIBADENERIA, em 9 de outubro. –» → «RIBADENERIA, au 9 octobre. –». como R-v68-21: a referência fica em francês e a frase que a segue se traduz (v53 nota 10; ponto 5 do ciclo 5).

**Veredito:** APROVADO PARA FECHAMENTO.

### Revisão (lote v69 a v78) — 2026-12-22

**Veredito: APROVADO PARA FECHAMENTO, os dez, com as 126 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os dez sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase ou parágrafo omitido na leitura;
- os parênteses de 1883 estão nos dois lados, bloco por bloco, também as
  indicações do Venerável («(Citar o traço.)», v69; v72 §2);
- as notas estão inteiras, com as de 1883 que explicam uma palavra do texto
  (v70 nota 10, v75 nota 15) traduzidas e o texto ao pé da letra;
- os cabeçalhos do tomo 4 seguem as linhas da edição, começando pela data
  quando a edição a dá (v69, v70, v71 e v73);
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos dez,
  `verificar-espec` e `verificar-diario` em 0 nos dez, 750 testes e 0
  falhas, um commit por sermão.

O lote saiu mais limpo que o do ciclo 6 (126 correções contra 178). As
lições do ciclo 6 pegaram: nenhuma correção do «se» indeterminado com
pronome oblíquo, e as notas de Ribadeneira ficaram todas na forma da
edição. Cinco sermões (v69, v70, v71, v72 e v74) têm menos de dez correções;
o v76 concentra 30. As correções se concentram em cinco pontos, que viram as
lições abaixo: a apóstrofe a um só ouvinte deixada em «vós» (oito
correções, no v76 e no v78), o «empressement» traduzido «pressa» (cinco),
o «só» depois do nome ou do artigo (oito), o «talvez» com o indicativo
(cinco) e os decalques do francês.

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, sermão por
sermão, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-vNN-xx (revisor): …». A ferramenta acertou sozinha o trecho
«traducao» de 21 dúvidas que citavam o texto corrigido; o revisor anotou
cada uma na própria dúvida com «[«traducao» acertada por R-…]»: v69 (3),
v71 (4), v73, v74 (2), v75 (3), v76 (3), v77 (3) e v78. Outras cinco
dúvidas citavam um trecho maior que a correção e ficaram com o texto antigo;
o revisor acertou-as à mão, com a mesma anotação: v76 nº 5 (R-v76-08) e
v78 nº 7, 14, 18 e 19 (R-v78-05, -07, -08, -09). Nenhum exame de aviso
precisou de acerto. Com isso, `medir-rascunho` sem erro e
`verificar-espec` em 0 nos dez.

**Correção antes da aplicação.** Na primeira redação das correções do
v76, o revisor confirmou o «vós» do tradutor na apóstrofe «Et vous, ma
sœur» e «jeune fille» (§4, G-06). Ao ler o v78, que tem as mesmas
apóstrofes, conferiu a seção 6.2 e os sermões fechados: a apóstrofe a um só
ouvinte abre o «tu» («minha irmã, quem é o teu deus?», «pobre alma,
chora…», «Meu filho, por que queres…»). A decisão G-06 do v76 foi
refeita e as duas correções entraram (R-v76-08, -09), antes de qualquer
aplicação ou commit.

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes contra um texto bíblico aberto. O
revisor as comparou de memória com a Vulgata. As que parecem erradas ficam
como a edição dá (a epígrafe do v74, «Jó 9,21», ao lado da nota 11,
«Jó 19,21»; a nota 14 do v76, «Gn 28,47»), e cada caso está nas decisões G de seu sermão.

#### Lições para o lote seguinte

Valem para o ciclo 8 e não substituem as dos ciclos 4, 5 e 6. Os exemplos
são deste lote.

1. **A apóstrofe a um só ouvinte abre o «tu»** (6.2; R-v27-01, R-L3-01).
   Não só o «mon ami»: também «ma sœur», «mon frère», «mon enfant»,
   «pauvre âme», «jeune fille». O «vous» do francês depois da apóstrofe é
   o do pregador a um só e vira «tu»; o trecho vai até o «M.F.», um plural
   ou um imperativo ao auditório, ou até o fim da fala. Escapou no v76 §4
   e no v78 §2, §4, §13 e §14 (R-v76-08, -09; R-v78-01, -05, -08, -09,
   -10): «E tu, minha irmã, são melhores os teus sentimentos», «Meu filho,
   tem confiança», «Vais fazer-te confirmar, meu irmão». O plural («mes
   amis», «mes enfants») fica em «vós».
2. **Tratamento entre personagens** (6.2):
   - o «vous» a uma só pessoa num relato é «tu», também do súdito que
     repreende o imperador: o jovem a Juliano (v78 §10, R-v78-06, -07),
     como a mártir ao juiz (R-v49-01) e o profeta ao rei (R-v50-15);
   - o fiel ao pregador ou ao padre é «o senhor» (R-v28-01): o prisioneiro
     ao missionário (v69 §16, R-v69-06), o auditório que objeta ao
     pregador (v75 §16, R-v75-10);
   - o «mon père» do leigo ao padre é «meu padre» (v69 §3, R-v69-01);
     «meu pai» fica para o monge ao superior e para o pai de família;
   - «l’abbé» diante do nome é «o padre» (v77 §5, §6; R-v77-05, -06):
     «abade» em português é o superior de mosteiro.
3. **«empressement» é «empenho»**, nunca «pressa»: «o nosso pouco empenho
   em corresponder», «com santo empenho» (v76 §2, §6, §9; v77 §13; v78
   §25).
4. **«talvez» antes do verbo pede o subjuntivo** (R-v49-03): «talvez enfim
   isso enternecesse», «talvez ainda não tenhamos satisfeito», «talvez isso
   enterneça» (v73 §4, §5, nota 5); «que talvez tenhais conhecido demais»
   (v77 §4).
5. **«seul» e «só»** (R-v63-03): o «só» vai antes do artigo, do
   possessivo, do demonstrativo ou do nome, «só a sua sombra», «só a vista
   desse quadro», «só a Deus» (v72), «Só este pensamento» (v76), «só a
   religião» (v77), «só à voz de uma criada» (v78). «la seule pensée» é «o
   simples pensamento» quando o «só» não cabe (v73 §5). «dans la seule
   religion» não é «na única religião» (v77 §3).
6. **«en vous-mêmes» é «em vós mesmos»** (6.2; v17), nunca «entre vós»,
   que é «uns aos outros»: «dizeis em vós mesmos», «pensais em vós mesmos»
   (v77 §4; v78 §2, §20).
7. **Decalques:**
   - «quelqu’un de puissant» → «alguém poderoso» (v69); «grosseur» →
     «tamanho», «quelque peu de» → «um pouco de» (v73); «porter du
     respect» → «ter respeito por» (v72); «croupissant» → «atoladas» (v74);
   - «éclater» (um sentimento) → «irromper», «s’entretenir de» →
     «conversar sobre», «je ne le crois guère» → «mal o creio», «Il y a de
     quoi» → «Há motivo para», «vous avez bien le temps» → «tendes tempo
     de sobra» (v76);
   - «débiter» → «espalhar», como no v12; «la cervelle renversée» → «a
     cabeça transtornada»; «se faire scrupule» → «ter escrúpulo»; «ne pas
     faire difficulté de» → «não hesitar em»; «tu feras bien comme» → «hás
     de fazer como» (v77);
   - «jusqu’à ce point que de» → «a ponto de»; «à quelles conditions» →
     «sob que condições»; «D’après cela» → «Diante disso» (v75);
   - «trop peu connu» → «demasiado pouco conhecido», sem perder o «trop»
     (v70 §14, v76 §13).
8. **A frase clivada interrogativa** («Serait-ce… que») fica com o «ser»
   no singular: «Será das profundezas de um sepulcro que…» (v74 §1,
   R-v74-01 a -03).
9. **O auxiliar entre parênteses** (6.5): quando o português funde
   auxiliar e particípio num tempo simples, o parêntese envolve o verbo
   inteiro, «nós (passamos)» (v74 §12, R-v74-06), como «Já (prestastes)
   bem atenção» no v77.
10. **Regência:**
    - «desprezar o mundo e dele fugir» (v71), não «desprezou e fugiu do»;
    - «Deus lhe perdoou» (v77), «zombaram de vós» (v78), «antes de o ter
      dado à luz» (v77), «insisto contigo» (v76);
    - «De que serve ao homem» (v71); «perguntar se», não «pedir se» (v75).
11. **Os sinais de 1883 não se trocam:** o «?» que a edição imprime fica
    «?» (v75 §16, v76 §12); a pergunta positiva que a edição fecha com «!»
    nega, «Quem pensa que Deus pedirá contas» (v75 §11, R-v55-19); «Como
    podemos recitar…!» (v69 §13).
12. **«Dès que» é «assim que»** (v76 §20); «desde que» com o subjuntivo é
    condicional.
13. **«tout» advérbio diante do adjetivo plural é «inteiramente»**: «estaremos
    inteiramente preocupados», «inteiramente ardentes», «seriam
    inteiramente para Deus» (v76), não «todos» nem «todo».
14. **Aspas e referências como a edição dá:** a aspa de fecho impressa «“»
    lê-se «”» onde fecha a citação, e a citação seguinte não entra nela (v73
    §4, R-v73-03, -04); «t.VI, p.271» sem o espaço, como a edição (v72 nota
    12, R-v72-09).

#### v69

**Decisões G:**

- G-01 «a vossa Mãe» na epígrafe: confirmado (ponto 2 do ciclo 7; v39).
- G-02 «dir-vo-lo-ei»: confirmado.
- G-03 a negativa fechada com ponto afirma, «Parece dizer-lhe»: confirmado (R-L3-03).
- G-04 «o senhor» da pessoa a São Filipe Néri: confirmado; o vocativo «mon père», do leigo ao padre, é «meu padre» (R-v69-01).
- G-05 a aspa de fechamento sem a de abertura, como a edição dá: confirmado.
- G-06 «meu amigo» sem trecho em «tu»: confirmado; nenhuma forma de 2ª pessoa o segue.
- G-07 a G-15 confirmados (G-10: as indicações do Venerável entre parênteses ficam no texto, como no v05).
- G-16 → «Como podemos recitar…!» (R-v69-03): a positiva que 1883 fecha com «!» nega.
- G-17 a G-21 confirmados («mistérios gozosos», «Margarida de Cortona», «Cister», «São Estanislau», como no v67).
- G-22 o missionário ao prisioneiro em «tu»: confirmado (o padre a um fiel, como no v63 e no v67).
- G-23 → «o senhor» do prisioneiro ao missionário (R-v69-06): o leigo ao padre (6.2).
- G-24 → «Homil.2 super Missus est, 17.», como a edição dá (R-v69-07).
- G-25 «At 1»: confirmado.
- G-26 Limitação registrada.

**Correções aplicadas pelo revisor (7):**

- **R-v69-01** (§3): «“Meu pai, será que o senhor» → «“Meu padre, será que o senhor». «mon père» do leigo ao padre é «meu padre» (6.2; v10, v15); «meu pai» fica para o monge ao superior.
- **R-v69-02** (§4): «se não temos alguém de poderoso» → «se não temos alguém poderoso». «quelqu’un de puissant»: o «de» é decalque.
- **R-v69-03** (§13): «Podemos bem recitar essas palavras sem nos sentirmos» → «Como podemos recitar essas palavras sem nos sentirmos». G-16: a pergunta positiva que 1883 fecha com «!» nega («ninguém pode recitá-las sem se sentir penetrado»); «Podemos bem recitar… sem» lia-se como afirmação (R-L3-03, R-v55-19).
- **R-v69-04** (§15): «não podia contentar-se de dizer quantos grandes socorros recebia, para fazer a sua salvação e para vencer o demônio, quem amava a Mãe de Deus.» → «não podia contentar-se de dizer quantos grandes socorros recebia aquele que amava a Mãe de Deus, para fazer a sua salvação e para vencer o demônio.». o sujeito de «recevait» («celui qui aimait la Mère de Dieu») no fim da frase deixava a frase obscura; a ordem do francês.
- **R-v69-05** (§15): «tendo o santo Menino Jesus» → «segurando o santo Menino Jesus». «tenant»: «tendo» lia-se «possuindo».
- **R-v69-06** (§16): «Mas, já que queres saber» → «Mas, já que o senhor quer saber». G-23: o prisioneiro ao missionário, o leigo ao padre, é deferência da lista, «o senhor» (6.2; R-L3-01).
- **R-v69-07** (nota 3 (1893)): «Hom. 2ª super Missus est, 17.» → «Homil.2 super Missus est, 17.». G-24: a referência à obra fica como a edição dá (lição 9 do ciclo 5); não há marca francesa de ordinal a adaptar, como no «Hom. 2e» do v58.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v70

**Decisões G:**

- G-01 a G-05 confirmados («pequeninos», «coerdeiros», «guardiões»; o anjo a Agar e a Tobias em «tu», como nas Bíblias).
- G-06 «estourou» com a nota 10 «Morreu.»: confirmado (ponto 7 do ciclo 7; a nota explica a palavra).
- G-07 a G-11 confirmados («Procópio», «Sinfrônio»; Inês ao prefeito em «tu», como a mártir ao juiz, R-v49-01; «Santa Francisca», como a edição dá; «fazer a Páscoa» tem precedente).
- G-12 → «dar a beber» (R-v70-03).
- G-13 a G-17 confirmados.
- G-18 «Eu vos saúdo e à companhia»: confirmado; é fórmula de cortesia citada, não fala entre personagens.
- G-19 a G-23 confirmados (G-20: sem espaço antes de «:» no latim do corpo; G-22: a positiva fechada com ponto nega, R-v55-19).
- G-24 confirmado (ponto 3 do ciclo 7).
- G-25 «Ibid, 31. II, 9.» como a edição dá: confirmado (ponto 8).
- G-26 «t. I»: confirmado (ponto 4).
- G-27 Limitação registrada.

**Correções aplicadas pelo revisor (6):**

- **R-v70-01** (§5): «que tanto se esforçava por conservar» → «que tinha tanto a peito conservar». «avoir à cœur» é desejo, não esforço; como no §9 e no §15 do mesmo sermão («têm muito a peito», «Têm tanto a peito»).
- **R-v70-02** (§7): «lhe fazia conhecer a sua falta» → «lhe dava a conhecer a sua falta». «faire connaître» → «dar a conhecer» (R-v59-10).
- **R-v70-03** (§8): «de que torturas e de que amarguras não devemos fazê-lo beber» → «que torturas e que amarguras não lhe devemos dar a beber». G-12: «abreuver de» é dar de beber; «dar a beber amarguras» é a forma da língua, e «fazê-lo beber de» não se constrói.
- **R-v70-04** (§14): «mas pouco conhecida dos homens!» → «mas demasiado pouco conhecida dos homens!». «trop grand, mais trop peu connu»: o segundo «trop» tinha caído.
- **R-v70-05** (nota 2 (1893)): «diz bem que Deus colocou» → «diz, de fato, que Deus colocou». «dit bien… mais» é concessivo; «diz bem» lia-se «diz com acerto».
- **R-v70-06** (nota 29 (1883)): «Exemplo de Heliodoro batido pelos anjos.» → «Exemplo de Heliodoro açoitado pelos anjos.». «battu»: o episódio de 2Mc 3, em que Heliodoro é açoitado; «batido» não se diz de pessoa.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v71

**Decisões G:**

- G-01 «Sede santo», como 1883 imprime: confirmado (ponto 2 do ciclo 7).
- G-02 a G-07 confirmados («patrão», «criados»; a negativa fechada com ponto afirma, «Citarei ainda», R-L3-03; «Ptolemaida», «Santa Coleta»).
- G-08 «Franco-Condado»: confirmado, com o artigo (R-v71-01).
- G-09 a G-15 confirmados (o confessor à mãe em «tu», o padre a uma fiel; a mãe ao confessor em «o senhor», a leiga ao padre; Angélica ao grupo em «vós» e à que lhe respondeu só em «tu»; «mo proibiu», no registro do texto, como «lho tinha ordenado» no v70).
- G-16 → sem «ali» (R-v71-04).
- G-17 → «Não é isso, pois, dizer que» (R-v71-07).
- G-18 examinado: confirmado.
- G-19 «remitir»: confirmado.
- G-20 → «De que serve ao homem» (R-v71-08).
- G-21 a G-24 confirmados (pontos 3, 4 e 5 do ciclo 7).
- G-25 Limitação registrada.

**Correções aplicadas pelo revisor (9):**

- **R-v71-01** (§6): «uma jovem de Franco-Condado» → «uma jovem do Franco-Condado». G-08: o nome da região leva artigo em português.
- **R-v71-02** (§6): «que a ridicularizavam e a punham em ridículo» → «que zombavam dela e a punham em ridículo». «la raillaient et la tournaient en ridicule»: «ridicularizavam… em ridículo» repetia a mesma ideia; «railler» é zombar.
- **R-v71-03** (§6): «se o meu confessor me tivesse dito outro tanto que o senhor» → «se o meu confessor me tivesse dito tanto quanto o senhor». «autant que vous»: «outro tanto que» não se constrói.
- **R-v71-04** (§6): «numa religião tão santa como é a nossa, ali se permitam tais abusos» → «numa religião tão santa como é a nossa, se permitam tais abusos». G-16: o «y» do francês é pleonástico; «ali» repetia «numa religião».
- **R-v71-05** (§8): «desprezou e fugiu do mundo com cuidado» → «desprezou o mundo e dele fugiu com cuidado». os dois verbos regem de modo diferente («desprezar o», «fugir de»).
- **R-v71-06** (§8): «preferiram a retirada às assembleias mundanas» → «preferiram o retiro às assembleias mundanas». «la retraite»: o retiro; «retirada» é a do exército.
- **R-v71-07** (§9): «Não é, pois, dizer que» → «Não é isso, pois, dizer que». G-17: o sujeito («ce») faltava.
- **R-v71-08** (§13): «“Que serve ao homem ganhar o universo» → «“De que serve ao homem ganhar o universo». G-20: «servir» nesse sentido pede «de».
- **R-v71-09** (§13): «Não é uma graça esses remorsos de consciência» → «Não são uma graça esses remorsos de consciência». o verbo concorda com o sujeito plural («esses remorsos… essas perturbações, essas inquietações»).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v72

**Decisões G:**

- G-01 a G-04 confirmados (o cabeçalho segue as linhas da edição; «obra-(prima)»; os três parênteses do Venerável, como a nota 3 diz; «prestamos»).
- G-05 confirmados os dois «tu»: a companheira à amiga, leiga a leiga; o confessor à moça, o padre a uma fiel.
- G-06 a G-12 confirmados («Apolina»; a fala do confessor sem aspas de fecho, como a edição; «Santo Abraão»; «São Luís Gonzaga»; a voz do céu a Wolfgang em «tu»; «Wolfgang»; «Florença»).
- G-13 a G-16 confirmados (G-15: a Santa Virgem a Dositeu em «tu», como o anjo a uma pessoa; G-16: o latim fica sem tradução, porque a edição não a dá).
- G-17 «Leão, o Isauro»: confirmado.
- G-18 «patriarca de Alexandria» como a edição: confirmado; vai em «O que ficou como a edição dá».
- G-19 a G-21 confirmados (São Lourenço ao carrasco em «tu»).
- G-22 e G-23 como a edição: confirmados (lição 9 do ciclo 5).
- G-24 «Traço»: confirmado; «traço de história» tem precedente nos sermões fechados.
- G-25 Limitação registrada.

**Correções aplicadas pelo revisor (9):**

- **R-v72-01** (§1): «Os santos são como tantos espelhinhos» → «Os santos são como outros tantos pequenos espelhos». «autant de petits miroirs»: «outros tantos», como no v40 e no v47 («como outros tantos carrascos», «tiranos», «soldados»).
- **R-v72-02** (§4): «no máximo te teriam feito perder a vida do corpo» → «ao menos só te teriam feito perder a vida do corpo». «au moins on ne vous aurait fait perdre que»: «ao menos», como o francês.
- **R-v72-03** (§4): «e logo que essa virtude se enfraqueceu numa moça, ela perde logo o temor de Deus» → «e, desde que essa virtude se enfraqueceu numa moça, ela logo perde o temor de Deus». «dès que… bientôt»: «logo que… logo» repetia a palavra.
- **R-v72-04** (§6): «Logo em seguida, ouviu uma voz» → «Imediatamente, ouviu uma voz». «Tout aussitôt»: «em seguida» já estava na frase anterior («Vendo em seguida»).
- **R-v72-05** (§7): «a sua sombra só curava os doentes» → «só a sua sombra curava os doentes». «leur ombre seule»: «só» antes do possessivo (R-v63-03).
- **R-v72-06** (§8): «a só vista desse quadro» → «só a vista desse quadro». «la seule vue»: «só» antes do artigo (R-v63-03).
- **R-v72-07** (§9): «o respeito que levamos às imagens dos santos» → «o respeito que temos pelas imagens dos santos». «porter du respect»: «levar respeito» é decalque.
- **R-v72-08** (§9): «se refere a Deus só.» → «se refere só a Deus.». «à Dieu seul»: «só» antes do nome (R-v63-03).
- **R-v72-09** (nota 12 (1893)): «t. VI, p.271.» → «t.VI, p.271.». a referência fica como a edição dá, sem o espaço («t.V» na nota 7 e no v71 nota 8; os sermões fechados conservam «t.V», «t.II»).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v73

**Decisões G:**

- G-01 → no §1 a «“» de fecho lida «”»: confirmado. No §4 a aspa não se suprime: lê-se como aspa de fecho depois da nota 6, e a frase de 1Pd 4,18 (nota 7) fica fora da citação do Rei-profeta (R-v73-03, R-v73-04).
- G-02 a G-05 confirmados (Gad a Davi em «tu», o profeta ao rei, como nas Bíblias; «do seu Deus», como a edição).
- G-06 → «julgam-se» (R-v73-02).
- G-07 «a senhora» das religiosas à madre: confirmado (a monja à superiora, 6.2).
- G-08 a G-11 confirmados.
- G-12 «o senhor» do desconhecido e da alma ao sacerdote: confirmado (o leigo ao padre).
- G-13 a G-15 confirmados (Saul ao filho em «tu»; o povo ao rei em «o senhor», como o camponês ao fidalgo).
- G-16 a G-20 confirmados (Pardulo, bispo, a Bernold em «tu», e Bernold ao bispo em «o senhor»; o rei Carlos em «tu», como o francês).
- G-21 confirmado: «se suportam» concorda com «as penas».
- G-22 «1Rs», «2Rs», «3Rs»: confirmado; os sermões fechados fazem o mesmo (27 ocorrências).
- G-23 e G-24 confirmados (ponto 4 do ciclo 7).
- G-25 Limitação registrada.

**Correções aplicadas pelo revisor (12):**

- **R-v73-01** (§4): «talvez enfim isso enterneceria os vossos corações» → «talvez enfim isso enternecesse os vossos corações». «talvez» antes do verbo pede o subjuntivo (R-v49-03).
- **R-v73-02** (§4): «julga-se bem diferentemente nas chamas todas essas faltas leves» → «julgam-se bem diferentemente nas chamas todas essas faltas leves». G-06: na passiva com «se», o verbo concorda com «todas essas faltas leves».
- **R-v73-03** (§4): «sem misericórdia[^6]. Se achastes» → «sem misericórdia[^6].” Se achastes». G-01: a «“» depois da nota 6 lê-se como aspa de fecho, como no §1; a frase seguinte é de 1Pd 4,18 (nota 7), não do Rei-profeta, e não entra na citação dele.
- **R-v73-04** (§4): «do homem pecador[^7]?”» → «do homem pecador[^7]?». G-01: a aspa de fecho passa para depois da nota 6 (R-v73-03); a edição não tem aspa aqui.
- **R-v73-05** (§5): «cujo só pensamento me faz morrer de pavor» → «cujo simples pensamento me faz morrer de pavor». «dont la seule pensée»: «cujo só pensamento» não se diz; «só» não fica depois do possessivo (R-v63-03).
- **R-v73-06** (§5): «não satisfizemos ainda por um só pecado» → «ainda não tenhamos satisfeito por um só pecado». «talvez» antes do verbo pede o subjuntivo (R-v49-03).
- **R-v73-07** (§6): «um leão de enorme grossura» → «um leão de enorme tamanho». «d’une grosseur énorme»: «grossura» é decalque.
- **R-v73-08** (§7): «com algum pouco de prazer» → «com um pouco de prazer». «quelque peu de»: «algum pouco» é decalque.
- **R-v73-09** (§9): «seríamos tão ingratos que recusássemos» → «seríamos tão ingratos a ponto de recusar». «assez ingrats pour refuser»: a consecutiva com «tão… que» não leva subjuntivo.
- **R-v73-10** (§15): «é ainda mais comovente» → «é ainda mais impressionante». «frappant», como no v72 §8 («um fato impressionante»).
- **R-v73-11** (§17): «elas lhe sentem todo o preço» → «elas sentem todo o valor dele». «elles en sentent tout le prix»: «lhe sentem o preço» não se constrói.
- **R-v73-12** (nota 5 (1883)): «talvez isso enternecerá um pouco» → «talvez isso enterneça um pouco». «talvez» antes do verbo pede o subjuntivo (R-v49-03).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v74

**Decisões G:**

- G-01 e G-02 confirmados (ponto 2 do ciclo 7: «(Jó 9,21)», como a edição; a tradução segue a francesa).
- G-03 a G-08 confirmados («remitidos», como no v71; «pena de dano»; «Cister», como no v69; «Santa Lutgarda»).
- G-09 a G-12 confirmados (o papa a Santa Lutgarda e o pai ao filho em «tu»; o apóstrofo «mon ami» abre o «tu» da frase; «São Luís», como a edição).
- G-13 a G-16 confirmados (as almas ao pastor em «o senhor», o fiel ao pregador, R-v28-01; «ei-lo», como no v73).
- G-17 → «(passamos)» (R-v74-06; 6.5).
- G-18 a G-23 confirmados (ponto 8: «Ibid. XV.» como a edição; «Sermão» com maiúscula, como a edição).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (7):**

- **R-v74-01** (§1): «Serão das profundezas de um sepulcro?» → «Será das profundezas de um sepulcro?». «Serait-ce»: a pergunta é a da frase clivada («é… que»), invariável, como nas duas seguintes.
- **R-v74-02** (§1): «Serão do alto desse belo céu» → «Será do alto desse belo céu». «Serait-ce… que se font entendre»: na clivada o verbo «ser» fica no singular.
- **R-v74-03** (§1): «Serão do fundo dos infernos» → «Será do fundo dos infernos». idem.
- **R-v74-04** (§3): «a pessoas chafurdadas numa ignorância grosseira» → «a pessoas atoladas numa ignorância grosseira». «croupissant»: «chafurdar» não tem particípio adjetivo.
- **R-v74-05** (§5): «revoltam-se contra o céu e contra a terra» → «queixam-se ao céu e à terra». «s’en prennent au ciel et à la terre»: imputam, queixam-se; as almas do purgatório não se revoltam contra o céu, e a frase seguinte («invocam os anjos e os homens») é de súplica.
- **R-v74-06** (§12): «nós (temos) passado o tempo da sua misericórdia» → «nós (passamos) o tempo da sua misericórdia». G-17: «(avons) passé»; quando o auxiliar se funde no verbo, o parêntese envolve a palavra inteira (6.5); «temos passado» seria ação que continua.
- **R-v74-07** (nota 13 (1883)): «A segunda parte deste Sermão, sendo quase idêntica à do precedente, julgamos inútil reproduzi-la.» → «Sendo a segunda parte deste Sermão quase idêntica à do precedente, julgamos inútil reproduzi-la.». o sujeito da oração principal é «nós»; com o particípio absoluto do francês, a parte vai dentro da oração reduzida.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v75

**Decisões G:**

- G-01 o espaço antes do «;» no latim, como a edição: confirmado (ponto 2 do ciclo 7).
- G-02 → «destruísse» (R-v75-01).
- G-03 a G-11 confirmados («santo Padroeiro», como a edição; a citação sem aspa de fecho, como a edição; Jesus à mãe em «tu»; «monturo»; Deus a Moisés em «tu»; o senhor e o jardineiro em «tu», a parábola, como no v68; «Canadá»; «agradecendo-lhe»; «tostão»).
- G-12 e G-13 confirmados: «mon ami» abre o «tu» ao interlocutor até «me direz-vous». A objeção do §16 é do auditório ao pregador e vai em «o senhor» (R-v75-10; R-v28-01).
- G-14 a G-18 confirmados (a nota 15 explica «correr», ponto 7 do ciclo 7; «Santo Efrém»; «dans»; «Aix-la-Chapelle», como a edição; a 3ª pessoa do plural).
- G-19 a G-23 confirmados (pontos 3 e 4 do ciclo 7; o anjo a Elias em «tu»; «54º salmo»).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (14):**

- **R-v75-01** (epígrafe): «a fim de que eu não a destrua.» → «a fim de que eu não a destruísse.». G-02: depois de «Procurei» e de «se apresentasse», «se opusesse», a correlação pede o imperfeito; o francês usa o presente porque não emprega mais o imperfeito do subjuntivo.
- **R-v75-02** (§2): «Não teremos deixado uma cruz sem que encontremos outra.» → «Mal teremos deixado uma cruz, encontraremos outra.». «Nous n’aurons pas quitté une croix que nous en trouverons une autre»: a construção francesa diz «mal… e já».
- **R-v75-03** (§2): «para que lado que me volte» → «para onde quer que me volte». «de quel côté que je me tourne»: «para que lado que» não se constrói.
- **R-v75-04** (§9): «Eis. Devemos passar» → «Ei-las. Devemos passar». «Les voici»: «Eis» sozinho não fecha a frase; como «Ei-lo» no v73 §18 e no v74 §12.
- **R-v75-05** (§10): «Depois disso, meus irmãos, quem poderia duvidar» → «Diante disso, meus irmãos, quem poderia duvidar». «D’après cela» não é temporal; como no v70 §11 («Diante disso»).
- **R-v75-06** (§11): «Pensamos bem que Deus pedirá contas» → «Quem pensa que Deus pedirá contas». a pergunta positiva que 1883 fecha com «!» nega («ninguém pensa»); «Pensamos bem que…!» lia-se como afirmação (R-v55-19; como no v69 §13).
- **R-v75-07** (§12): «vários recusavam fazer-se cristãos a ter de se privar de tais prazeres.» → «vários preferiam não se fazer cristãos a privar-se de tais prazeres.». «refusaient… plutôt que de se priver»: «recusar… a» não se constrói; a comparação pede «preferir… a».
- **R-v75-08** (§13): «Deus não me pedirá, na hora da morte, se cumpriste» → «Deus não me perguntará, na hora da morte, se cumpriste». «demander si»: a interrogativa indireta pede «perguntar».
- **R-v75-09** (§13): «Não é preciso que isso te irrite» → «Isso não te deve irritar». «Il ne faut pas que cela vous irrite»: proibição, não ausência de necessidade.
- **R-v75-10** (§16): «dir-me-eis, dizeis mais do que há!» → «dir-me-eis, o senhor diz mais do que há!». o auditório fala ao pregador: «o senhor» (R-v28-01; 6.2).
- **R-v75-11** (§16): «até esse ponto, de querer crer» → «a ponto de querer crer». «jusqu’à ce point, que de vouloir croire»: decalque.
- **R-v75-12** (§16): «a que condições vo-lo deram?» → «sob que condições vo-lo deram?». «à quelles conditions»: em português, «sob que condições».
- **R-v75-13** (§16): «não se meditam nessas assembleias!» → «não se meditam nessas assembleias?». a edição fecha com «?»; o ponto de 1883 não se troca.
- **R-v75-14** (nota 2 (1883)): «já que, separado de vós, só se sofre.» → «já que, separado de vós, não se faz senão sofrer.». a nota cita o §2 com as mesmas palavras; a tradução da citação é a do §2.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v76

**Decisões G:**

- G-01 a G-03 confirmados (o cabeçalho em quatro linhas, como a edição; «(Mt 21,12)»; Jesus a Jerusalém em «tu», como o francês).
- G-04 → «insisto contigo» (R-v76-02).
- G-05 confirmado (Davi à sua alma em «tu», a aspa como a edição).
- G-06 → «tu» (R-v76-08 e R-v76-09): «ma sœur» e «jeune fille» são a marca de singular e abrem o «tu» (6.2; R-v27-01, R-L3-01), como nos sermões fechados. O trecho em «tu» vai de «E tu, minha irmã» a «o que te ensina Santo Ambrósio».
- G-07 a G-11 confirmados (Santo Ambrósio à mulher em «tu»; a frase inacabada e o ponto do §5, como a edição; «auriez fait»; «Ora, meus amigos»).
- G-12 confirmado: «Meu pai». O texto chama São Brício de «son disciple»; o discípulo fala ao seu mestre.
- G-13 a G-18 confirmados («Heliodoro»; a aspa que falta, como a edição; «toalhas»; «Ó Religião santa, como és bela»; a aspa do §15 lida como abertura da fala dos santos; a citação de Davi como a edição).
- G-19 → «patrões e patroas» (R-v76-26), como nos sermões fechados.
- G-20 a G-23 confirmados («Ibid., 15.» e «Ibid, 1.», como a edição; a nota 10 como a edição; «Gn 28,47.», como a edição, com o aviso).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (30):**

- **R-v76-01** (§1): «deixa hoje estourar no seu rosto» → «deixa hoje irromper no seu rosto». «laisser éclater»: «estourar» não se diz de um sentimento que aparece no rosto.
- **R-v76-02** (§1): «é em vão que te insisto» → «é em vão que insisto contigo». G-04: «insistir» não rege objeto de pessoa; «insistir com alguém».
- **R-v76-03** (§1): «é preciso que sejam horríveis as irreverências» → «quão horríveis devem ser as irreverências». «faut-il qu’elles soient affreuses… !» é exclamação, não necessidade.
- **R-v76-04** (§2): «e a nossa pouca pressa em corresponder» → «e o nosso pouco empenho em corresponder». «peu d’empressement»: «empenho», como nos sermões fechados («com empenho», «que empenho»).
- **R-v76-05** (§3): «estaremos todos preocupados com eles» → «estaremos inteiramente preocupados com eles». «l’on en sera tout préoccupé»: «tout» é advérbio, não «todos».
- **R-v76-06** (§3): «vais ir à casa do Senhor» → «vais à casa do Senhor». «tu vas aller»: em português basta «vais».
- **R-v76-07** (§4): «entretêm-se de negócios temporais até a porta» → «conversam sobre negócios temporais até a porta». «s’entretiennent d’affaires»: galicismo.
- **R-v76-08** (§4): «E vós, minha irmã, são melhores os vossos sentimentos, quando, depois de ter ocupado o vosso espírito e uma parte do vosso tempo em pensar como vos vestireis para agradar melhor ao mundo, vindes em seguida a um lugar aonde só deveríeis vir para chorar os vossos pecados? Ai, muitas vezes, o sacerdote sobe ao altar e vós ainda estais a contemplar-vos diante de um vidro de espelho, a virar-vos e revirar-vos nele.» → «E tu, minha irmã, são melhores os teus sentimentos, quando, depois de ter ocupado o teu espírito e uma parte do teu tempo em pensar como te vestirás para agradar melhor ao mundo, vens em seguida a um lugar aonde só deverias vir para chorar os teus pecados? Ai, muitas vezes, o sacerdote sobe ao altar e tu ainda estás a contemplar-te diante de um vidro de espelho, a virar-te e revirar-te nele.». G-06: «ma sœur» é a marca de singular e abre o «tu» (6.2; R-v27-01, R-L3-01), como nos sermões fechados («minha irmã, quem é o teu deus?»); o «Ó meu Deus! … que vos tomaram por modelo» fala a Deus e fica em «vós».
- **R-v76-09** (§4): «Escutai, moça, o que vos ensina Santo Ambrósio» → «Escuta, moça, o que te ensina Santo Ambrósio». G-06: «jeune fille» continua a apóstrofe a uma só ouvinte; o «tu» vai até aqui, e o relato de Santo Ambrósio e o «Quantas jovens…» já não lhe falam.
- **R-v76-10** (§5): «nós vimos bem quando podemos» → «nós vimos, sim, quando podemos». «nous venons bien»: o «bien» é concessivo.
- **R-v76-11** (§5): «que deveis fazer no sábado» → «que devíeis fazer no sábado». «que vous deviez faire»: imperfeito (o que devia ter sido feito).
- **R-v76-12** (§5): «e chegaríeis antes que» → «e teríeis chegado antes que». «vous seriez arrivés»: condicional composto, como «teríeis feito» na mesma frase.
- **R-v76-13** (§5): «se não lhes mandásseis até o último toque» → «se não lhes désseis ordens até o último toque». «si vous ne leur commandiez pas»: «mandar» sem objeto não se entende.
- **R-v76-14** (§5): «não o creio muito» → «mal o creio». «je ne le crois guère»: decalque.
- **R-v76-15** (§6): «essa pouca pressa, essa moleza» → «esse pouco empenho, essa moleza». «ce peu d’empressement»: como no §2.
- **R-v76-16** (§6): «Há de que gemer» → «Há motivo para gemer». «Il y a de quoi gémir»: decalque.
- **R-v76-17** (§9): «com santa pressa» → «com santo empenho». «avec un saint empressement»: como no §2.
- **R-v76-18** (§12): «e o gozo do céu!» → «e o gozo do céu?». a edição fecha com «?»; o ponto de 1883 não se troca.
- **R-v76-19** (§12): «Este só pensamento» → «Só este pensamento». «Cette seule pensée»: «só» antes do demonstrativo (R-v63-03).
- **R-v76-20** (§13): «mas pouco conhecida dos cristãos» → «mas demasiado pouco conhecida dos cristãos». «trop peu connu»: o «trop» caía; como no v70 §14.
- **R-v76-21** (§14): «lançar-lhe os nossos olhares» → «voltar para ele os nossos olhares». «y porter nos regards»: «lançar-lhe» não se constrói.
- **R-v76-22** (§15): «devem ser todo ardentes por Deus» → «devem ser inteiramente ardentes por Deus». «tout ardents»: «todo» invariável diante do plural não se usa.
- **R-v76-23** (§16): «de que nos fizessem conhecer a grandeza» → «de que nos dessem a conhecer a grandeza». «faire connaître» → «dar a conhecer» (R-v59-10).
- **R-v76-24** (§18): «do que pode ferir os nossos olhos» → «do que pode impressionar os nossos olhos». «frapper nos yeux»: o que se vê, não o que fere.
- **R-v76-25** (§18): «Não me as lembrareis no dia do juízo» → «Não me lembrareis delas no dia do juízo». «me as» não se escreve; «lembrar alguém de alguma coisa».
- **R-v76-26** (§19): «senhores e senhoras» → «patrões e patroas». G-19: «maîtres et maîtresses» ao lado dos criados é «patrões e patroas», como nos sermões fechados (14 vezes).
- **R-v76-27** (§20): «que tendes bem tempo» → «que tendes tempo de sobra». «vous avez bien le temps»: decalque.
- **R-v76-28** (§20): «Desde que sairdes de casa» → «Assim que sairdes de casa». «Dès que vous sortez»: «desde que» com o subjuntivo é condicional.
- **R-v76-29** (§20): «seriam todo para Deus» → «seriam inteiramente para Deus». «seraient tout pour Dieu»: como no §15.
- **R-v76-30** (nota 1 (1893)): «Jo 8.» → «Jo 8». a edição não traz ponto («Joan. VIII»).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v77

**Decisões G:**

- G-01 a G-06 confirmados («(Sl 13,1)»; o «?» depois do vocativo «O mon Dieu», seguido de imperativo, lido pelo sentido como «!»; «Se por desgraça houvesse algum»; «consumação dos séculos»; «Esmaguemos o infame!»; «não o teria ainda acabado e já o seu coração estaria pervertido»).
- G-07 → «o padre Gauthier» (R-v77-05 e R-v77-06): «l’abbé» é o título do padre secular, e «abade» em português é o superior de uma abadia. Não há precedente nos sermões fechados; a decisão vale daqui em diante.
- G-08 a G-17 confirmados (os tempos do juramento; «Já (prestastes) bem atenção», seção 6.5; «Ei-la»; as reticências e o grande parêntese, como a edição; «cadafalso»; «piche»; «Santo André»; «se houvesse alguém»; o ponto do §15, como a edição).
- G-18 confirmado: «Meu amigo» abre o «tu» ao interlocutor.
- G-19 → «só a religião faz» (R-v77-17).
- G-20 a G-23 confirmados (as aspas da nota 2, como a edição; o título traduzido e «p. 44», como no v66; «Traço já citado, p. 46.»; «Traço», como no v72).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (17):**

- **R-v77-01** (§3): «Deus o perdoou» → «Deus lhe perdoou». «perdoar a alguém»; como no v75 («perdoar-lhe», «eu lhe perdoo»).
- **R-v77-02** (§3): «que só se encontram na única religião católica» → «que só se encontram unicamente na religião católica». «dans la seule religion catholique»: «na única religião católica» dizia outra coisa (que há uma só religião católica).
- **R-v77-03** (§4): «que talvez conheçais demais» → «que talvez tenhais conhecido demais». «que peut-être vous n’avez que trop connu»: passado.
- **R-v77-04** (§4): «talvez tivésseis dito entre vós» → «talvez tivésseis dito em vós mesmos». «en vous-mêmes»: 6.2 («pensais em vós mesmos», v17); «entre vós» é «uns aos outros».
- **R-v77-05** (§5): «o senhor abade Gauthier» → «o padre Gauthier». G-07: «l’abbé» é em francês o título do padre secular; «abade» em português é o superior de uma abadia; «Monsieur» acompanha o título e não se traduz à parte.
- **R-v77-06** (§6): «o abade Gauthier» → «o padre Gauthier». como no §5 (G-07).
- **R-v77-07** (§7): «farás bem como os outros» → «hás de fazer como os outros». «tu feras bien comme les autres»: o «bien» afirma a certeza; «farás bem» lia-se «agirás bem».
- **R-v77-08** (§7): «mudarás bem de linguagem» → «hás de mudar de linguagem». como na frase anterior.
- **R-v77-09** (§7): «debitam todas essas impiedades» → «espalham todas essas impiedades». «débiter»: «debitar» é lançar em débito; como no v12 («espalhando o que sabeis»).
- **R-v77-10** (§7): «têm o cérebro virado» → «têm a cabeça transtornada». «la cervelle renversée»: decalque.
- **R-v77-11** (§10): «debitará bem as suas impiedades» → «espalhará à vontade as suas impiedades». como no §7.
- **R-v77-12** (§13): «vede a sua pressa em fazer-lhes receber» → «vede o seu empenho em fazer-lhes receber». «son empressement»: «empenho», como nos sermões fechados.
- **R-v77-13** (§13): «antes de lhe ter dado à luz» → «antes de o ter dado à luz». «dar alguém à luz»: objeto direto.
- **R-v77-14** (§15): «como se não cresseis em nada» → «como se não crêsseis em nada». ortografia: «crêsseis» (vós).
- **R-v77-15** (§15): «Fazeis-vos o menor escrúpulo» → «Tendes o menor escrúpulo». «se faire scrupule»: decalque.
- **R-v77-16** (§15): «não fazeis dificuldade em ficar» → «não hesitais em ficar». «ne pas faire difficulté de»: decalque.
- **R-v77-17** (§17): «a religião sozinha faz» → «só a religião faz». G-19: «só» antes do artigo (R-v63-03).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v78

**Decisões G:**

- G-01 e G-02 confirmados («(2Cor 1,22)», a linha francesa traduzida como a edição a dá; «Isabel», com o parêntese).
- G-03 → «tu» (R-v78-01): a apóstrofe a uma só alma vai em «tu», como nos sermões fechados («pobre alma, chora de antemão…»).
- G-04 a G-06 confirmados («malheur»; os trechos do §3 em «tu», como o francês; a oração volta ao «vós»).
- G-07 → «tu» (R-v78-05): «mon enfant» é a marca de singular e abre o «tu» (6.2; R-v27-01, R-L3-01).
- G-08 a G-11 confirmados («perdoar»; «Gregório de Tours»; «Temor de Deus»; «Juliano, o Apóstata», com o parêntese).
- G-12 → «tu» (R-v78-06 e R-v78-07): o jovem fala a uma só pessoa dentro de um relato e repreende o imperador, como a mártir ao juiz (R-v49-01) e o profeta ao rei (R-v50-15). Não é a súplica do povo ao rei, que o v73 deixou em «o senhor».
- G-13 e G-14 confirmados (a aspa de fecho que falta, como a edição; «já não era possível reconhecê-los»).
- G-15 e G-16 → «tu» (R-v78-08): «ma sœur» abre o «tu»; o «vue» no singular confirma; «Tu a quem viram...».
- G-17 → «tu» (R-v78-09 e R-v78-10): «mon frère» abre o «tu», até o fim da fala a ele.
- G-18 a G-24 confirmados («on peut»; «cenáculo», como no v21; «São Filipe Néri»; «Horeb»; «jejum»; «o santo pároco», a minúscula como a edição; «no Santo», como a edição).
- G-25 Limitação registrada.

**Correções aplicadas pelo revisor (15):**

- **R-v78-01** (§2): «Pobre alma, desde que esse Espírito de luz vos deixou, de que trevas não estais envolvida?» → «Pobre alma, desde que esse Espírito de luz te deixou, de que trevas não estás envolvida?». G-03: a apóstrofe a uma só alma vai em «tu», como nos sermões fechados («pobre alma, chora de antemão…», «pobre alma, como és infeliz…»); o singular do francês («quittée», «enveloppée») confirma.
- **R-v78-02** (§2): «– Ai, não, dizeis entre vós.» → «– Ai, não, dizeis em vós mesmos.». «dites-vous en vous-mêmes»: 6.2 («pensais em vós mesmos», v17); «entre vós» é «uns aos outros».
- **R-v78-03** (§3): «Que vais ser de ti?» → «Que vai ser de ti?». «Que vas-tu devenir ?»: «que vai ser de ti».
- **R-v78-04** (§3): «que linguagem vos farei» → «que linguagem vos dirigirei». «quel langage vous tiendrai-je»: «fazer linguagem» não se diz.
- **R-v78-05** (§4): «Meu filho, tende confiança, se estais na disposição de fazer os vossos esforços para vos tornardes digno dele, Deus terá compaixão da fraqueza da vossa alma, ouvirá os vossos suspiros, e o Espírito Santo não deixará de vir a vós,» → «Meu filho, tem confiança, se estás na disposição de fazer os teus esforços para te tornares digno dele, Deus terá compaixão da fraqueza da tua alma, ouvirá os teus suspiros, e o Espírito Santo não deixará de vir a ti,». G-07: «mon enfant» é a marca de singular e abre o «tu» (6.2; R-v27-01, R-L3-01); o «digne» no singular confirma.
- **R-v78-06** (§10): «que tornou os vossos ídolos mudos» → «que tornou os teus ídolos mudos». G-12: o jovem fala a uma só pessoa num relato e repreende o imperador, como a mártir ao juiz (R-v49-01) e o profeta ao rei (R-v50-15); vai em «tu» (6.2; R-L3-01).
- **R-v78-07** (§10): «Ó imperador, como sois cego! exclamou o jovem, vós que fostes cristão, que sabeis quanto o nosso Deus é poderoso, e que os vossos ídolos não passam de demônios que vos enganam e vos arrastam ao inferno!» → «Ó imperador, como és cego! exclamou o jovem, tu que foste cristão, que sabes quanto o nosso Deus é poderoso, e que os teus ídolos não passam de demônios que te enganam e te arrastam ao inferno!». G-12: como na frase anterior.
- **R-v78-08** (§13): «Verão em vós, minha irmã, essa simplicidade, essa modéstia, esse pudor que faz o ornamento do vosso sexo, tomar o lugar desses enfeites mundanos e desse ar de afetação nas vossas maneiras. Serão obrigados a perguntar-se se sois bem vós a quem viram tão orgulhosa e tão cheia de vaidade? Vós a quem viram...» → «Verão em ti, minha irmã, essa simplicidade, essa modéstia, esse pudor que faz o ornamento do teu sexo, tomar o lugar desses enfeites mundanos e desse ar de afetação nas tuas maneiras. Serão obrigados a perguntar-se se és bem tu a quem viram tão orgulhosa e tão cheia de vaidade? Tu a quem viram...». G-15 e G-16: «ma sœur» abre o «tu» (6.2; R-v27-01); o «vue» no singular confirma; como nos sermões fechados («minha irmã, quem é o teu deus?»).
- **R-v78-09** (§14): «Ides fazer-vos confirmar, meu irmão, está muito bem; mas isso não é tudo. É preciso que, depois de ter recebido este sacramento, já não sejais o mesmo. Como os apóstolos, é preciso que já não vos reconheçam;» → «Vais fazer-te confirmar, meu irmão, está muito bem; mas isso não é tudo. É preciso que, depois de ter recebido este sacramento, já não sejas o mesmo. Como os apóstolos, é preciso que já não te reconheçam;». G-17: «mon frère» abre o «tu» (6.2; R-v27-01); como nos sermões fechados.
- **R-v78-10** (§14): «tomem o lugar da vossa indiferença pelo serviço de Deus, do vosso pouco respeito na sua casa, e, enfim, da vossa frieza e da vossa negligência.» → «tomem o lugar da tua indiferença pelo serviço de Deus, do teu pouco respeito na sua casa, e, enfim, da tua frieza e da tua negligência.». G-17: o trecho em «tu» vai até o fim da fala ao «mon frère»; o «Ai, quantos cristãos…» já não lhe fala.
- **R-v78-11** (§15): «A primeira vez que vos zombaram» → «A primeira vez que zombaram de vós». «zombar de alguém».
- **R-v78-12** (§19): «à só voz de uma criada» → «só à voz de uma criada». «à la seule voix»: «só» antes do artigo (R-v63-03).
- **R-v78-13** (§20): «Mas, pensais entre vós» → «Mas, pensais em vós mesmos». «pensez-vous en vous-mêmes» → «pensais em vós mesmos» (6.2, v17).
- **R-v78-14** (§20): «a só considerar este mundo como» → «a considerar este mundo só como». «à ne considérer ce monde que comme»: «só» junto do que restringe (R-v63-03).
- **R-v78-15** (§25): «É uma santa pressa por tudo» → «É um santo empenho por tudo». «un saint empressement»: «empenho», como nos sermões fechados e no §25 mesmo («com empenho»).

**Veredito:** APROVADO PARA FECHAMENTO.


### Revisão (lote v79 a v85) — 2026-12-23

**Veredito: APROVADO PARA FECHAMENTO, os sete, com as 79 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os sete sermões inteiros ao lado do francês,
com as notas. A tradução é fiel e completa:

- nenhuma frase ou parágrafo omitido na leitura;
- os seis inéditos (v80 a v85) levam as linhas `@original` e `@ressalva`
  como os inéditos fechados;
- as notas estão inteiras: as de 1893 que explicam uma palavra do texto
  traduzidas, com o texto ao pé da letra (v84 notas 7, 8 e 10); as de
  Ribadeneira na forma do ponto 8 do ciclo 8 (v82 nota 21, v84 nota 11);
  as que corrigem o relato do Santo (v82 notas 4 e 6) traduzidas inteiras;
- o v85, incompleto, acaba onde a edição o deixa;
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos sete,
  `verificar-espec` e `verificar-diario` em 0 nos sete, 780 testes e 0
  falhas, um commit por sermão.

O lote saiu mais limpo, por sermão, que o do ciclo 7: 79 correções em sete
sermões, contra 126 em dez. Doze das 15 do v85 são uma só decisão, a forma
do ordinal «1º» (G-13). As lições do ciclo 7 pegaram: nenhuma correção de
«empressement», de «en vous-mêmes» nem do «tout» advérbio. As correções se
concentram em quatro pontos, que viram as lições abaixo: a pergunta
positiva que a edição fecha com «!» ou com ponto e que, em português, virou
afirmação (seis correções, três no v82); o «plutôt que de» com
infinitivo (quatro); o «il ne faut pas» de proibição vertido «não é preciso» (três); e
os decalques e palavras que não são português («entreprender»,
«equevilas», «afazeres» por «affaires»).

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, sermão por
sermão, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-vNN-xx (revisor): …». A ferramenta acertou sozinha o trecho
«traducao» de 11 dúvidas que citavam o texto corrigido; o revisor anotou
cada uma na própria dúvida com «[«traducao» acertada por R-…]»: v80, v81
(3), v83 (4), v84 (2) e v85. Outras três dúvidas citavam um trecho maior
que a correção e ficaram com o texto antigo; o revisor acertou-as à mão, com
a mesma anotação: v83 nº 20 (R-v83-12) e v85 nº 14 e 15 (R-v85-08, -13). Um
exame de aviso foi acrescentado pelo revisor: no v81, «paragrafo 10:
fórmula», porque o comparativo «um pecado mais grave» (R-v81-09) tem a forma
fixa «pecado grave» com o «mais» no meio, que a busca não reconhece. Com
isso, `medir-rascunho` sem erro e `verificar-espec` em 0 nos sete. No
fechamento do v81, o teste oficial das fórmulas fixas acusou o mesmo
comparativo, que o exame não cobria (os commits do v81 e do v82 foram
feitos com esse teste falhando). A busca da ferramenta e a do teste
passaram a aceitar «pecado mais grave», com um caso de teste, e o exame
saiu da especificação e da conferência do v81, porque o aviso deixou de
existir.

**Correção antes da aplicação.** Na primeira redação, o revisor propôs no
v82 §12 «abreviada em 40 anos» por «abreviada de 40 anos». Ao ler o v85,
conferiu o sermão fechado sobre o mesmo assunto, o v16, que diz «abreviasse
a penitência de tal penitente de tantos dias». A correção foi retirada
antes da aplicação, e o v82 e o v85 ficam com o «de», como o v16. No
motivo de R-v81-07, o precedente citado foi conferido com grep e acertado
(«um pecado maior» está no v33 e no v34). Na pergunta G-22 do v81, o
tradutor diz ter reduzido a um os dois espaços da edição; o rascunho tem
os dois, como a edição, e nada muda. Depois do registro da revisão, o
revisor acertou quatro motivos (R-v81-02, R-v82-03, R-v83-15, R-v84-10) e
duas lições (1 e 9) que diziam «1883»: os sermões v80 a v85 são inéditos
da edição de 1893 e não estão na de 1883, e a regra vale para a edição de
que o sermão é traduzido.

**O que ficou como a edição dá.** As epígrafes cujo texto está noutro
versículo: v83 «(Ez 18,6)», com o texto em Ez 18,4 e 18,20; v84 «(Ef 6,6)»,
com o texto em Ef 6,4. No v83 §14, «contado por um judeu», como a edição. No
v84 §18, «esse homem caiu», sem o «doente» que o francês também não traz.

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes contra um texto bíblico aberto. O
revisor as comparou de memória com a Vulgata, e cada caso está nas decisões
G de seu sermão.

#### Lições para o lote seguinte

Valem para o ciclo 9, se o responsável o autorizar, e não substituem as dos
ciclos 4 a 7. Os exemplos são deste lote.

1. **A pergunta positiva que a edição fecha com «!» ou com ponto nega**
   (R-v55-19). Quando o português perde a forma de pergunta, a frase vira
   afirmação e diz o contrário: «poderíamos cometê-lo com prazer; … poderíamos
   viver tranquilos!» por «pourrions-nous le commettre avec plaisir ; …
   pourrions-nous vivre tranquilles !» (v82 §1). Ponha o «não»
   («não poderíamos cometê-lo», «Não podemos imaginar», v82 §1 e §3) ou
   guarde a pergunta com o futuro de conjectura («Será mesmo possível…»,
   «haverá alguma coisa comparável…!», v82 §4, v83 §5 e §15). O mesmo no
   v81 §3 («não é uma coisa muito penosa»). Se a inversão mantém a
   pergunta («podem cristãos tornar-se culpados…!»), fica.
2. **«plutôt que de» + infinitivo não é «antes que»** (R-v43-09): «em vez
   de cometer», «em vez de tornar a cometer» (v82 §19, §20; v83 §13). Com
   «sofrer antes», o segundo termo é «do que»: «sofreria antes tudo o que
   o inferno jamais pudesse inventar de tormentos do que cometer um só» (v82 §18); «a» só com «preferir».
3. **«il ne faut pas» de proibição é «não se deve»** (R-v42-10): «Não
   devemos deixar-nos levar ao desespero» (v79 §20), «não se devem dar a
   conhecer» (v81 §7), «Não se deveria ousar agir assim» (v83 §13). «não
   é preciso» só quando é «não há necessidade» (v81 §18).
4. **Tratamento** (6.2):
   - os incisos do pregador ao auditório ficam em «vós» mesmo dentro de um
     diálogo em «tu»: «Quê? vos diz o demônio», «É, lhe dizeis, o meu
     coração» (v83 §15, R-v83-13, -14); o «tu» fica na fala da personagem;
   - o plural devolve ao «vós»: «Vous-mêmes, vous devez» → «Vós mesmos
     deveis» (v84 §22); «Si vous êtes coupables, malheureux» → «infelizes»,
     porque o «malheureux» não varia em francês e o «coupables» é plural
     (v83 §11);
   - o filho pródigo ao pai, no corpo do sermão, em «tu», ainda que a
     epígrafe fique em «vós» com o francês (v81 §1, R-v33-01);
   - «s’il vous plaît» dito a Deus é «se vos apraz» (R-v50-05; v81 §4,
     v84 §18).
5. **Palavras que não são português nem estão no francês**:
   - «entreprendre» → «empreender», nunca «entreprender» (v82 §1);
   - «affaires» das coisas que se dão ou se penhoram → «coisas», não
     «afazeres» (v84 §1; v83 §6);
   - a palavra de dialeto que a nota explica vai pela palavra portuguesa
     mais próxima, não pela francesa aportuguesada: «équevilles» → «cisco»,
     com a nota «As varreduras.» (v84 §19; ponto 5 do ciclo 6, v62);
   - «égorger les gens» → «degolar as pessoas»: «mata a gente» lê-se, no
     Brasil, «mata-nos» (v84 §16).
6. **Formas fixadas que têm precedente** (verifique com grep antes de
   dizer «sem precedente»):
   - «Hé !» → «Eh!» (v17; v83 §5, §11);
   - «Il est rapporté par X» → «Conta X que» (v30, v39; v83 §14);
   - «tout Dieu qu’il est» → «por mais Deus que seja» (v29, v31; v83 §9);
   - «tous les huit jours» → «de oito em oito dias» (v35; v85 §9);
   - os ordinais «1º», «2º», nunca «1.º» (v85 §7);
   - «Trait» → «Traço» (v72, v77; v83 notas 3 e 14).
7. **Tempo e modo do francês:**
   - «si vous aviez eu ce malheur… pourrais-je» → «se tivésseis tido» (v83
     §1); «où mettrez-vous» → «onde poreis» (v83 §11); «vous feriez» →
     «faríeis» (v84 §1);
   - o «ne» expletivo cai: «tremblez que les foudres ne viennent» → «tremei
     de que os raios venham» (v83 §11, como o v08); «não venham» diria o
     contrário.
8. **Colocação e regência:**
   - depois de «que», o pronome vai antes do auxiliar: «vós que vos
     tínheis tornado» (v83 §8);
   - com a forma em «-s», «repreendei-los», não «repreendeis-os» (v84
     §12);
   - «já não a ouviram queixar-se», com o pronome (v84 §18).
9. **Os sinais da edição não se trocam:** a pergunta «a-t-on jamais vu… ?»
   fica pergunta, «já se viu alguma vez… ?» (v83 §15, como o v29), e não
   afirmação com ponto; o ponto da edição não vira «!» (v84 §21); a nota
   do editor não ganha dois-pontos que não tem (v85 nota 2).
10. **O «du moins» e os advérbios pequenos não se perdem:** «isso ao menos
    só foi durante a sua vida mortal» (v83 §10).

#### v79

**Decisões G:**

- G-01 «vós» na epígrafe: confirmado (oração a Deus; ponto 3 do ciclo 8).
- G-02 «Il veut bien» lido pelo sentido: confirmado.
- G-03 «Ecl 5.», como a edição dá: confirmado; a citação é de Ecl 12,5, não conferida contra um texto bíblico.
- G-04 a negativa fechada com ponto afirma: confirmado (R-L3-03).
- G-05 a nota 3 explica «gagné», que fica ao pé da letra: confirmado (ponto 6 do ciclo 8).
- G-06 «óleo santo»: confirmado.
- G-07 «é como se víssemos»: confirmado.
- G-08 o «?» da edição: confirmado.
- G-09 «patrões e patroas»: confirmado (é a forma fixa já adotada).
- G-10 «vous-mêmes» lido pelo sentido: confirmado.
- G-11 «as suas botas estão engraxadas»: confirmado (a expressão popular diz do doente já ungido).
- G-12 a menina ao pai em «tu»: confirmado (a filha ao pai não está entre as deferências de 6.2).
- G-13 a G-15 confirmados («Santa Bárbara»; a frase inacabada; «Colônia», que a nota 11 corrige).
- G-16 o moribundo em «tu» do «mon ami» até o fim da fala: confirmado (R-v27-01).
- G-17 o sacerdote ao moribundo em «tu»: confirmado (o padre a um fiel, como no v63 e no v69).
- G-18 e G-19 a pontuação e as aspas da edição: confirmados.
- G-20 «tocha»: confirmado.
- G-21 «Ibid, 26,39.», com a vírgula da edição: confirmado.
- G-22 «convalvit» como a edição dá: confirmado (V19).
- G-23 «Sf 1,12.»: confirmado (Sf é a sigla de Sofonias).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (7):**

- **R-v79-01** (§3): «não como um castigo, mas como uma graça» → «não como uma punição, mas como uma graça». «non comme une punition… la mort, non comme un châtiment»: o francês usa duas palavras; «punição» já está no v14, v35 e v44, e o segundo fica «castigo».
- **R-v79-02** (§8): «o óleo de oliveira é ainda» → «o óleo de oliva é ainda». «l’huile d’olives» é o óleo do fruto, «óleo de oliva»; «oliveira» é a árvore (o ramo de oliveira, mais adiante, fica).
- **R-v79-03** (§11): «acharam-se melhores!» → «sentiram-se melhor!». «se sont trouvés mieux»: sentir-se melhor de saúde; «melhores», adjetivo, diria que ficaram pessoas melhores.
- **R-v79-04** (§20): «Não é preciso, porém, deixar-se levar ao desespero, por mais miseráveis que sejamos;» → «Não devemos, porém, deixar-nos levar ao desespero, por mais miseráveis que sejamos;». «Il ne faut pas cependant se laisser aller»: proibição, não falta de necessidade (R-v42-10, lição 4 do ciclo 4); o «sejamos» da mesma frase pede a primeira do plural.
- **R-v79-05** (§24): «e tantas curiosidades, por que o pecado entrou» → «e tantas curiosidades, pelos quais o pecado entrou». «par lesquels»: o relativo «pelos quais»; «por que» se leria «por que motivo».
- **R-v79-06** (§27): «para examinar todos os seus pregueados e dobras[^14]» → «para examinar todas as suas dobras e redobras[^14]». «tous les plis et replis»: a locução portuguesa é «dobras e redobras»; «pregueados» é termo de costura.
- **R-v79-07** (§28): «e que trazia dois ou três fios de colares;» → «e que trazia essas duas ou três fileiras de golas;». «ces deux ou trois rangs de collerettes»: a «collerette» é a gola de renda franzida, não o colar (as joias vêm antes, «de riches bijoux»); o «ces» fica.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v80

**Decisões G:**

- G-01 «SERMÕES INÉDITOS[^1]» com a chamada na primeira linha: confirmado (ponto 2 do ciclo 8; a chamada fica onde a edição a põe).
- G-02 «se perderá»: confirmado.
- G-03 «ascondit» e «conse-quetur» como a edição dá: confirmado (V19).
- G-04 «l’état» e «fautes» lidos pelo sentido: confirmado.
- G-05 «Urias»: confirmado.
- G-06 «se atola»: confirmado.
- G-07 «Saint-Esprit» lido pelo sentido: confirmado.
- G-08 Jesus ao cego em «tu»: confirmado (como nas Bíblias; o cego a Jesus fica em «vós»).
- G-09 e G-10 o travessão e «remplies» lidos pelo sentido: confirmados.
- G-11 o anacoluto desfeito («aos que só raramente se confessam é preciso mais tempo»): confirmado.
- G-12 o ponto suprido depois de «falam»: confirmado.
- G-13 «prenez-en» lido pelo sentido: confirmado.
- G-14 «o senhor» do penitente ao confessor: confirmado (o leigo ao padre, 6.2).
- G-15 «Confesso a Deus… É minha culpa»: confirmado (o nome da oração como no v48, «o Confesso a Deus»; as palavras ao pé da letra).
- G-16 a G-19 confirmados.
- G-20 → «latrocínios» (R-v80-07).
- G-21 «dia assinalado»: confirmado.
- G-22 «2Rs 11, X 1.», como a edição dá: confirmado (os Reis na numeração da Vulgata; a forma estranha não foi corrigida por conjectura).
- G-23 «Não deixar de lembrar» e «(Nota do Santo.)»: confirmados (ponto 7 do ciclo 8).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (8):**

- **R-v80-01** (§5): «sem se censurar nem o seu adultério nem o seu homicídio» → «sem se censurar nem pelo seu adultério nem pelo seu homicídio». «sans se reprocher ni son adultère, ni son homicide»: em português censura-se alguém «por» alguma coisa; sem a preposição, a frase não se constrói.
- **R-v80-02** (§18): «Esse só pensamento deve fazer-nos» → «Só esse pensamento deve fazer-nos». «Cette seule pensée»: «só» antes do demonstrativo (R-v63-03).
- **R-v80-03** (§18): «uma parte dos cristãos não vê os seus pecados» → «uma parte dos cristãos não veem os seus pecados». O francês dá o plural («ne voient pas»), e os verbos seguintes da mesma frase já estão no plural («não velam», «não querem»); com o singular, a frase muda de número no meio.
- **R-v80-04** (§19): «o tempo que Deus ainda quer nos dar» → «o tempo que Deus ainda se digna dar-nos». «veut bien encore nous donner»: «vouloir bien» é «dignar-se», como no §1 do v79; «quer» perde a condescendência.
- **R-v80-05** (§24): «Esse só pensamento fazia tremer» → «Só esse pensamento fazia tremer». «Cette seule pensée»: «só» antes do demonstrativo (R-v63-03).
- **R-v80-06** (§29): «desde que tempo sois culpados» → «desde quando sois culpados». «depuis quel temps»: em português, «desde quando»; «desde que» se lê como conjunção («contanto que» ou «a partir do momento em que»).
- **R-v80-07** (§32): «não fizera senão banditismo» → «não fizera senão latrocínios». G-20: «brigandages», no plural, são os roubos à mão armada; «latrocínios» guarda o plural e o sentido, e «banditismo» nomeia a condição, não os atos.
- **R-v80-08** (§32): «diante de todos todos os pecados» → «diante de toda a gente todos os pecados». «devant tout le monde tous les péchés»: o «todos todos» seguido faz tropeçar; «toda a gente» é o «tout le monde» do francês.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v81

**Decisões G:**

- G-01 → a epígrafe fica em «vós», como a linha francesa (v39); a fala do pródigo ao pai no §1 passa a «tu» (R-v81-01), como no R-v33-01 e no v32.
- G-02 e G-03 «parler» e «5°» lidos pelo sentido: confirmados.
- G-04 e G-05 «pobre alma» e «meu amigo» abrem o «tu»: confirmados (R-v27-01, R-L3-01).
- G-06 «é essa uma confissão humilde.», com o ponto da edição: confirmado (a resposta «Vedes claramente que não» segue; a inversão já faz a pergunta).
- G-07 «meu padre… o senhor» do penitente ao confessor: confirmado (6.2).
- G-08 «Poderia eu ficar…!»: confirmado (a inversão guarda a pergunta que nega; R-v55-19). No §3, onde a pergunta se perdera, entra o «não» (R-v81-02).
- G-09 → «um pecado maior» para «plus grand péché» e «um pecado mais grave» para «plus gros péché» (R-v81-07 a R-v81-09).
- G-10 a aspa sem fechamento, como a edição: confirmado.
- G-11 a 1ª do plural: confirmado.
- G-12 a pontuação posta pelo sentido: confirmado.
- G-13 «II.» lido pelo sentido: confirmado.
- G-14 e G-15 os trechos em «tu» e a volta ao «vós» no plural marcado: confirmados.
- G-16 «Ananias»: confirmado.
- G-17 «É o que vos desejo.»: confirmado (é o fecho dos outros sermões).
- G-18 a G-20 as referências como a edição dá: confirmadas.
- G-21 → «11º domingo» (R-v81-14), como «10º» e «17º» nas notas já fechadas.
- G-22 os dois espaços da edição ficam: o rascunho já os tem, ao contrário do que a pergunta diz; nada a mudar.
- G-23 «Assim que»: confirmado (fórmula fixa).
- G-24 Limitação registrada.

**Correções aplicadas pelo revisor (14):**

- **R-v81-01** (§1): «nem a vós como meu pai, pois vos desprezei tão horrivelmente; mas serei feliz demais se quiserdes pôr-me no número dos vossos servos.» → «nem a ti como meu pai, pois te desprezei tão horrivelmente; mas serei feliz demais se te dignares pôr-me no número dos teus servos.». G-01: na fala do filho pródigo ao pai, dentro do sermão, o «vous» a uma só pessoa é «tu» (R-v33-01, o mesmo pródigo; v32, «que fazes? Pequei contra o céu e diante de ti»); a epígrafe, versículo citado, fica em «vós» como a linha francesa (v39). «si vous voulez bien» é «dignar-se».
- **R-v81-02** (§3): «Mas olhemos essa humilhação com os olhos da fé: é uma coisa muito penosa trocar» → «Mas olhemos essa humilhação com os olhos da fé: não é uma coisa muito penosa trocar». «est-ce une chose bien pénible que de changer… !»: a pergunta positiva que a edição fecha com «!» nega (R-v55-19); sem a pergunta e sem o «não», o português afirmava que a troca é penosa.
- **R-v81-03** (§4): «ponde, por favor, uma guarda» → «ponde, se vos apraz, uma guarda». «s’il vous plaît» dito a Deus → «se vos apraz» (R-v50-05; 6.2). O «por favor» do §6, dito ao confessor, fica.
- **R-v81-04** (§6): «e eu receio descobrir as chagas» → «e eu recearia descobrir as chagas». «et moi je craindrais»: o condicional do francês faz a pergunta indignada; o presente afirma um receio que o penitente tem.
- **R-v81-05** (§6): «Se não vos sentis a coragem de declarar» → «Se não vos sentis com coragem de declarar». «si vous ne vous sentez pas le courage»: em português «sentir-se com coragem»; «sentir-se a coragem» é decalque.
- **R-v81-06** (§7): «que não é preciso dar a conhecer os pecados dos outros sem necessidade» → «que não se devem dar a conhecer os pecados dos outros sem necessidade». «qu’il ne faut pas faire connaître»: proibição, não falta de necessidade (R-v42-10); a frase seguinte («às vezes é necessário») só se entende assim.
- **R-v81-07** (§10): «falou mal diante de vários, cometeu um mais grave pecado do que aquele» → «falou mal diante de vários, cometeu um pecado maior do que aquele». G-09: «un plus grand péché» → «um pecado maior», na ordem do português («um pecado maior» já está nos sermões fechados, como no v33 e no v34); «mais grave pecado» antes do nome soa forçado.
- **R-v81-08** (§10): «cometeu um mais grave pecado do que se não tivesse» → «cometeu um pecado maior do que se não tivesse». G-09: «un plus grand péché», como no anterior.
- **R-v81-09** (§10): «num domingo é um mais grave pecado do que num dia de trabalho» → «num domingo é um pecado mais grave do que num dia de trabalho». G-09: «un plus gros péché» → «um pecado mais grave», com o adjetivo depois do nome. A ferramenta de fórmulas avisa, porque só reconhece «pecado grave» e «grave pecado»; o aviso fica registrado.
- **R-v81-10** (§12): «“Não muitas, sempre às vezes.”» → «“Não muitas, em todo caso algumas vezes.”». «Pas souvent, toujours quelquefois»: o «toujours» popular é «em todo caso»; «sempre às vezes» diz coisa contraditória.
- **R-v81-11** (§17): «Qual é a preparação de certos?» → «Qual é a preparação de alguns?». «de certains», pronome: em português «alguns»; «certos» sem nome fica truncado.
- **R-v81-12** (§18): «não deveríamos relegá-los ao fundo» → «não deveríamos relegá-las ao fundo». «les reléguer»: são as moças que se vestem para dar lugar aos maus pensamentos (a frase anterior); o masculino as trocava pelos pensamentos.
- **R-v81-13** (§20): «Espero que um dia vos falarei delas.» → «Espero falar-vos delas um dia.». «J’espère qu’un jour je vous en parlerai»: com o mesmo sujeito, o português usa o infinitivo; «espero que… falarei» fica entre o desejo e a certeza.
- **R-v81-14** (nota 10 (1893)): «no 3º sermão para o décimo primeiro domingo depois de Pentecostes, t.II.» → «no 3º sermão para o 11º domingo depois de Pentecostes, t. II.». G-21: o ordinal romano «XIe» das notas passa a algarismo, como «Xe» → «10º» e «xviie» → «17º» nas notas já fechadas; «t. II.» com o espaço da edição.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v82

**Decisões G:**

- G-01 «Vœ» e «Ai de nós»: confirmados (V19; «ai de» é a fórmula das Bíblias).
- G-02 «(Lm 5,16)»: confirmado.
- G-03 a G-05 «péché», os dois-pontos e «M.F.,» postos pelo sentido: confirmados.
- G-06 «rezar-vos»: confirmado («orar-vos» já está nos sermões fechados; o pronome é o da oração a Deus).
- G-07 e G-08 «lascivo» e «arrebatado»: confirmados.
- G-09 o «tu» ao «malheureux» até o fim do parágrafo: confirmado.
- G-10 «Amasias»: confirmado.
- G-11 a aspa sem fechamento, como a edição: confirmado.
- G-12 o rei ao profeta em «tu»: confirmado (não está entre as deferências de 6.2; o profeta ao rei também fica em «tu», R-v50-15).
- G-13 e G-14 «Eliseu» e o «vós» aos soldados, plural: confirmados.
- G-15 Natã a Davi em «tu»: confirmado (v34, v61).
- G-16 «Sedecias» e «Anastácio»: confirmados.
- G-17 «só lhe resta o inferno!»: confirmado («plus que l’enfer» é «plus rien que l’enfer»).
- G-18 o ponto final acrescentado: confirmado.
- G-19 «em que te tornaste?»: confirmado.
- G-20 «meninos» e «Santa Regina»: confirmados (v33, v45, v61, v63; v45, v65).
- G-21 o ponto acrescentado e a aspa sem fechamento: confirmados.
- G-22 «responder-vos-á ele»: confirmado (é o narrador que fala aos ouvintes).
- G-23 «idumeus», «Laquis» e os números como a edição dá: confirmados.
- G-24 «Dotã»: confirmado.
- G-25 «4Rs 6.»: confirmado (os Reis na numeração da Vulgata, como manda INSTRUCOES-SONNET.md).
- G-26 Ribadeneira em francês: confirmado (ponto 8 do ciclo 8).
- G-27 Limitação registrada.

**Correções aplicadas pelo revisor (8):**

- **R-v82-01** (§1): «ousarei eu entreprender falar-vos» → «ousarei eu empreender falar-vos». «entreprendre» é «empreender»; «entreprender» não existe em português.
- **R-v82-02** (§1): «é querer entreprender destruir» → «é querer empreender destruir». O mesmo «entreprendre» → «empreender».
- **R-v82-03** (§1): «poderíamos cometê-lo com prazer; e, depois de o ter cometido, poderíamos viver tranquilos!» → «não poderíamos cometê-lo com prazer; e, depois de o ter cometido, não poderíamos viver tranquilos!». «pourrions-nous le commettre… pourrions-nous vivre tranquilles !»: a pergunta positiva que a edição fecha com «!» nega (R-v55-19); sem a inversão nem o «não», o português afirmava que se poderia pecar com prazer.
- **R-v82-04** (§3): «Podemos, meus irmãos, imaginar uma malícia mais negra» → «Não podemos, meus irmãos, imaginar uma malícia mais negra». «Pouvons-nous… nous figurer une plus noire malice… !»: a pergunta positiva fechada com «!» nega (R-v55-19).
- **R-v82-05** (§4): «É bem possível que uma vil criatura ouse revoltar-se» → «Será mesmo possível que uma vil criatura ouse revoltar-se». «Est-il bien possible qu’une vile créature ose…» fecha com ponto: a pergunta positiva sem interrogação nega (R-v55-19); «É bem possível» afirmava o contrário. O futuro de conjectura guarda o espanto sem pôr o «?» que a edição não traz.
- **R-v82-06** (§18): «de tormentos a cometer um só» → «de tormentos do que cometer um só». «elle souffrirait plutôt tout… que d’en commettre un seul»: com «sofreria antes», o segundo termo pede «do que»; o «a» só serve com «preferir» (R-v45-11).
- **R-v82-07** (§19): «escolheríamos mil vezes a morte antes que cometer um só» → «escolheríamos mil vezes a morte em vez de cometer um só». «plutôt que d’en commettre un seul»: «antes que + infinitivo» não se diz (R-v43-09).
- **R-v82-08** (§20): «percamos tudo antes que tornar a cometer» → «percamos tudo em vez de tornar a cometer». «plutôt que de recommettre»: «antes que + infinitivo» não se diz (R-v43-09).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v83

**Decisões G:**

- G-01 «(Ez 18,6)» como a edição dá: confirmado (a referência não se corrige; fica registrado que o texto está em Ez 18,4 e 18,20).
- G-02 a fala de São Paulo sem aspas, como a edição: confirmado.
- G-03 «horribilidade»: confirmado.
- G-04 a frase sem verbo principal traduzida ao pé da letra: confirmado.
- G-05 «comungante»: confirmado.
- G-06 o «tu» de Jesus a Judas e ao comungante: confirmado.
- G-07 «Santo Sepulcro»: confirmado.
- G-08 «Hé !»: há precedente, «Eh!» no v17 → R-v83-02 e R-v83-07.
- G-09 e G-10: confirmados.
- G-11 «Quê!»: confirmado.
- G-12 o «tu» aberto por «mon fils» e o «vós» devolvido pelos «ingrats»: confirmado.
- G-13 confirmado; o «malheureux» de «Si vous êtes coupables» é plural → R-v83-08.
- G-14 a G-18: confirmados.
- G-19 o «tu» fica na fala do pecador ao demônio; os incisos do pregador voltam ao «vós» → R-v83-13 e R-v83-14.
- G-20 a G-23: confirmados.
- G-24 «Traço» e «t. II»: confirmados («Traço» no v72 e no v77).
- G-25 e G-26: confirmados (o ponto final como na nota 11 do v82).
- G-27 o título do v44: confirmado.
- G-28 Limitação registrada.

**Correções aplicadas pelo revisor (16):**

- **R-v83-01** (§1): «se tivestes essa desgraça, meus irmãos,» → «se tivésseis tido essa desgraça, meus irmãos,». «si vous aviez eu ce malheur… de quels termes pourrais-je»: o mais-que-perfeito com o condicional é hipótese; o pretérito do indicativo fazia dela um fato.
- **R-v83-02** (§5): «Ora! grande Deus! há alguma coisa comparável ao indigno comungante!» → «Eh! grande Deus! haverá alguma coisa comparável ao indigno comungante!». «Hé !» → «Eh!», como no v17 (G-08); e «y a-t-il… !»: a pergunta positiva fechada com «!» nega (R-v55-19); o futuro de conjectura guarda a pergunta, como no v82.
- **R-v83-03** (§8): «vós que, pelo Batismo, tínheis vos tornado meus filhos» → «vós que, pelo Batismo, vos tínheis tornado meus filhos». Depois de «que», o pronome vai antes do auxiliar; «tínheis vos tornado» não se escreve.
- **R-v83-04** (§9): «sendo Deus como é, jamais o fará» → «por mais Deus que seja, jamais o fará». «tout Dieu qu’il est» é concessivo: «por mais Deus que seja», como no v29 e no v31; «sendo Deus como é» lia-se como causa.
- **R-v83-05** (§10): «isso só foi durante a sua vida mortal» → «isso ao menos só foi durante a sua vida mortal». «ce ne fut du moins que pendant»: faltava o «du moins», que faz o contraste com o que vem depois.
- **R-v83-06** (§11): «mas onde pondes, pois, o vosso Deus?» → «mas onde poreis, pois, o vosso Deus?». «où mettrez-vous donc»: futuro.
- **R-v83-07** (§11): «Ora! grande Deus, uma boca» → «Eh! grande Deus, uma boca». «Hé !» → «Eh!», como no v17 (G-08).
- **R-v83-08** (§11): «Se sois culpados, infeliz, não avanceis» → «Se sois culpados, infelizes, não avanceis». «Si vous êtes coupables, malheureux»: o plural «coupables» faz plural o «malheureux», que não varia em francês.
- **R-v83-09** (§11): «tremei que os raios do céu não venham precipitar-se» → «tremei de que os raios do céu venham precipitar-se». «tremblez que… ne viennent»: o «ne» expletivo não passa ao português, onde «não venham» diria o contrário (v08: «tremeria de que esta desgraça nos aconteça»).
- **R-v83-10** (§13): «morreríamos mil vezes antes que cometê-lo» → «morreríamos mil vezes em vez de cometê-lo». «plutôt mille fois que de le commettre»: «antes que + infinitivo» não se diz (R-v43-09).
- **R-v83-11** (§13): «Não seria preciso, pois, meus irmãos, ousar agir assim.» → «Não se deveria, pois, meus irmãos, ousar agir assim.». «Il ne faudrait donc point… oser»: é proibição (R-v42-10).
- **R-v83-12** (§14): «Conta-se, por São Godofredo, que era bispo de Amiens, que tinha proibido» → «Conta São Godofredo, que era bispo de Amiens, que tinha proibido». «Il est rapporté par saint Godefroi»: com o autor do relato, «Conta X que», como no v30 («Conta o Papa Pio II que») e no v39 («Conta São João Clímaco que»).
- **R-v83-13** (§15): «– Quê? diz-te o demônio» → «– Quê? vos diz o demônio». G-19: «vous dit le démon» e «lui dites-vous» são do pregador aos ouvintes, a quem acabou de falar no plural («lorsque vous êtes si aveugles et si téméraires»); o «tu» fica só na fala do pecador ao demônio («Prepara-te… vinga-te»).
- **R-v83-14** (§15): «– É, lhe dizes, o meu coração.» → «– É, lhe dizeis, o meu coração.». A mesma razão da correção anterior.
- **R-v83-15** (§15): «mas jamais se viu fazer os criminosos comerem a sua sentença de condenação e, dessa sorte, da sua condenação e deles mesmos não fazer senão uma só coisa.» → «mas já se viu alguma vez fazer os criminosos comerem a sua sentença de condenação e, dessa sorte, da sua condenação e deles mesmos não fazer senão uma só coisa?». «a-t-on jamais vu… ?»: a edição dá a pergunta, com «?»; o rascunho fizera dela afirmação e trocara o sinal. «Já se viu alguma vez», como no v29.
- **R-v83-16** (§15): «Meu Deus, é bem possível conhecer o seu estado» → «Meu Deus, será mesmo possível conhecer o seu estado». «est-il bien possible… sortir.» fecha com ponto: a pergunta positiva sem interrogação nega (R-v55-19); o futuro de conjectura guarda o espanto, como no v82.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v84

**Decisões G:**

- G-01 «(Ef 6,6)» como a edição dá: confirmado (o texto citado está em Ef 6,4; fica registrado).
- G-02 «patrões» e «criados»: confirmados.
- G-03 → R-v84-01.
- G-04 «Tomás de Vilanova»: confirmado (é a forma portuguesa do nome).
- G-05 o rei ao oficial em «tu»: confirmado («mon ami» abre o «tu»; não é caso de deferência de 6.2).
- G-06 a G-09: confirmados (as notas 7 e 8 explicam a palavra do texto, ponto 5 do ciclo 6).
- G-10 o pregador ao pai de família em «vós»: confirmado.
- G-11 o filho ao pai em «tu»: confirmado (R-v33-01).
- G-12 a G-15: confirmados.
- G-16 «juradores»: confirmado (o v34 tem «esses que juram», com o demonstrativo; aqui a série de adjetivos pede o nome).
- G-17 confirmado.
- G-18 o apóstolo ao bispo em «tu» e o bispo ao apóstolo em «o senhor»: confirmados (o bispo fala como o monge ao superior).
- G-19 a G-22: confirmados (a menina ao homem e à vizinha não é caso da lista de 6.2).
- G-23 → R-v84-09.
- G-24 a G-29: confirmados.
- G-30 Limitação registrada.

**Correções aplicadas pelo revisor (11):**

- **R-v84-01** (§1): «deixo-vos a pensar, meus irmãos,» → «deixo-vos considerar, meus irmãos,». G-03: «deixo-vos a pensar» decalca «je vous laisse à penser»; fica a alternativa do próprio tradutor.
- **R-v84-02** (§1): «que não lhes prodigalizeis tantos afazeres, e que fareis muito melhor» → «que não lhes prodigalizeis tantas coisas, e que faríeis muito melhor». «ne pas tant leur prodiguer d’affaires»: «affaires» são as coisas que se dão aos filhos (como «les affaires» do penhor no v83 §6, «as coisas»), não «afazeres»; e «vous feriez beaucoup mieux» é condicional.
- **R-v84-03** (§11): «é perdido, por causa» → «está perdido, por causa». «c’est perdu»: é o estado, «está perdido».
- **R-v84-04** (§12): «repreendeis-os, e fazeis» → «repreendei-los, e fazeis». Depois da forma em «-s», o pronome é «-los» e o «s» cai.
- **R-v84-05** (§16): «mata a gente para a roubar» → «degola as pessoas para as roubar». «égorge les gens»: «degola», como no v83 («degolavam-se uns aos outros»); «mata a gente» lê-se, no Brasil, «mata-nos».
- **R-v84-06** (§18): «mostrar-vos-ia em filhos toda a iniquidade» → «mostrar-vos-ia em alguns filhos toda a iniquidade». «dans des enfants… et dans d’autres»: o «alguns» faz o par com «em outros».
- **R-v84-07** (§18): «Meu Deus, perdoai-me, por favor.» → «Meu Deus, perdoai-me, se vos apraz.». «s’il vous plaît» dito a Deus → «se vos apraz» (R-v50-05).
- **R-v84-08** (§18): «já não se ouviu queixar-se» → «já não a ouviram queixar-se». «on ne l’entendit plus se plaindre»: faltava o pronome da mulher.
- **R-v84-09** (§19): «entre as equevilas[^12]» → «entre o cisco[^12]». G-23: «equevilas» não é português; o texto leva a palavra mais próxima e a nota 12 («As varreduras.») a explica, como no v62 («nabal», «vencilho»).
- **R-v84-10** (§21): «que não cessam de vomitar-vos em cima!» → «que não cessam de vomitar-vos em cima.». A edição fecha a frase com ponto; o «!» não está nela.
- **R-v84-11** (§22): «Tu mesmo deves pedir a Deus que abençoe a tua correção» → «Vós mesmos deveis pedir a Deus que abençoe a vossa correção». «Vous-mêmes, vous devez»: o plural «vous-mêmes» devolve ao «vós» (R-v27-01).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v85

**Decisões G:**

- G-01 a chamada da nota 1 no cabeçalho, como a edição: confirmado.
- G-02 a G-12: confirmados (G-09: a dupla negação diz o que a edição quer dizer, que da confissão não passaram mais de oito dias).
- G-13 «1.º» → «1º», a forma dos sermões fechados → R-v85-02 a R-v85-13.
- G-14 a G-28: confirmados.
- G-29 e G-30 o título da obra em francês e «padre Collomb»: confirmados.
- G-31 confirmado.
- G-32 Limitação registrada.

**Correções aplicadas pelo revisor (15):**

- **R-v85-01** (§4): «Contudo há às vezes em que» → «Contudo há vezes em que». «il y a quelquefois que»: «há vezes em que»; «há às vezes em que» não se constrói.
- **R-v85-02** (§7): «ganhamos 1.º as» → «ganhamos 1º as». G-13: «1°» → «1º», a forma das instruções e de todos os sermões fechados; não há nenhum «1.º» em `portugues/`.
- **R-v85-03** (§7): «; 2.º» → «; 2º». A mesma razão (G-13).
- **R-v85-04** (§7): «; 3.º» → «; 3º». A mesma razão (G-13).
- **R-v85-05** (§7): «; 4.º» → «; 4º». A mesma razão (G-13).
- **R-v85-06** (§7): «; 5.º» → «; 5º». A mesma razão (G-13).
- **R-v85-07** (§7): «; 6.º» → «; 6º». A mesma razão (G-13).
- **R-v85-08** (§7): «; 7.º» → «; 7º». A mesma razão (G-13).
- **R-v85-09** (§7): «; 8.º» → «; 8º». A mesma razão (G-13).
- **R-v85-10** (§7): «; 9.º» → «; 9º». A mesma razão (G-13).
- **R-v85-11** (§7): «; 10.º» → «; 10º». A mesma razão (G-13).
- **R-v85-12** (§7): «; 11.º» → «; 11º». A mesma razão (G-13).
- **R-v85-13** (§7): «; 12.º» → «; 12º». A mesma razão (G-13).
- **R-v85-14** (§9): «confessando-nos todos os oito dias» → «confessando-nos de oito em oito dias». «tous les huit jours»: «de oito em oito dias», como no v35.
- **R-v85-15** (nota 2 (1893)): «entre os pecadores e as almas do purgatório: os primeiros» → «entre os pecadores e as almas do purgatório que os primeiros». «cette différence… que les premiers»: a edição não tem os dois-pontos; o «que» liga a diferença ao que ela é, como na nota 20 («Há esta diferença… que ela remete»).

**Veredito:** APROVADO PARA FECHAMENTO.

### Revisão (lote v01 a v04 e textos de abertura) — 2026-12-23

**Veredito: APROVADO PARA FECHAMENTO, os seis, com as 103 correções do revisor aplicadas.**

**Juízo geral.** O revisor leu os seis textos inteiros ao lado do francês,
com as notas: os quatro sermões do Advento, que abrem o tomo 1, e os dois
textos de abertura da edição de 1893, o prefácio e as aprovações. A tradução
é fiel e completa:

- nenhuma frase ou parágrafo omitido na leitura;
- os textos de abertura levam o cabeçalho de metadados sem tomo e sem
  ordem, com a ressalva do texto de 1893 (ponto 6 da preparação);
- as notas estão inteiras, com o latim letra por letra;
- o v04, cortado na edição, acaba onde a edição o deixa;
- as verificações da entrega passam: `medir-rascunho` com 0 erros nos seis,
  `verificar-espec` e `verificar-diario` em 0 nos seis, 801 testes e 0
  falhas, um commit por texto.

O lote pediu mais correções por texto que o do ciclo 8: 103 em seis textos
(v01 13, v02 18, v03 19, v04 36, prefácio 5, aprovações 12), contra 79 em
sete. Várias lições dos ciclos anteriores não pegaram neste lote, e as
correções se concentram nelas:

- o «me» de «me direz-vous» caiu onze vezes (v03 6, v04 5); a forma dos
  sermões fechados é «dir-me-eis» (168 vezes em `portugues/`);
- as vírgulas de 6.4 (dezoito): a vírgula antes de «et» que o francês põe
  caiu, a relativa sem vírgula no francês ganhou vírgula, e o «;» ou a
  vírgula entre o sujeito e o verbo ficou;
- o sentido das perguntas que a edição fecha com ponto ou com «!» (cinco:
  R-L3-03 e R-v55-19);
- o número no tratamento (seis): o vocativo no singular sem o «tu», e um
  «tu» que continuou sem vocativo (v03 §11);
- as formas da casa: «Ei-lo/Ei-la» (quatro), «dignar-se» (três), «dar
  esmola» (três), «Olha» por «Tenez» (uma);
- o tempo e o modo do francês (seis, lição 7 do ciclo 8).

Nos textos de abertura, as correções são de vocabulário de cartas: «l’assurance
de mes sentiments» → «a certeza» (quatro), «félicitations» → «felicitações»
(duas).

**Como foram aplicadas.** Com `traducao.py aplicar-revisao`, texto por
texto, de uma vez. Cada correção virou mudança da especificação, com o
motivo «R-…-xx (revisor): …». O trecho «traducao» de 22 dúvidas citava o
texto corrigido; foi acertado (pela ferramenta ou pelo revisor) e cada uma
leva a anotação «[«traducao» acertada por R-…]»: v01 (6), v02 (3), v03 (5),
v04 (6) e aprovações (2). Dois exames de aviso saíram da especificação,
porque o aviso deixou de existir com a correção: no v03, «paragrafo 11:
razao» (R-v03-08, o parágrafo em «vós»), e nas aprovações, «paragrafo 30:
razao» (R-v00-aprovacoes-1893-05, «a expressão delas»). Com isso,
`medir-rascunho` sem erro e `verificar-espec` em 0 nos seis.

**Achado na imagem de 1883: v04 §22, «!OO jours».** O texto francês
(`frances/v04.txt`) traz «!OO jours». O tradutor o leu «300 dias», pela nota
7. A imagem de 1883 (tomo 1, p. 102 do PDF) traz «100 jours»: o «1» dessa
fonte parece um «!», e «OO» são zeros. Na mesma página a imagem confirma o
«200 jours» do texto (G-18). A tradução segue a imagem: «há 100 dias»
(R-v04-29). Os registros da Etapa 1 não tratam desse ponto. O texto francês,
fechado na Etapa 1, fica como está até decisão do responsável.

Depois do fechamento, o responsável autorizou a correção («Corrigir para
100», 2026-12-23): o texto francês traz agora «100 jours» (tarefa 2-19,
`revisao-1883/correcao-pos-etapa1.json`), a conferência do v04 foi
registrada de novo, e o exame do aviso de algarismos do §22, que deixou de
existir, saiu da especificação.

**Limitação.** Nem o tradutor nem o revisor conferiram as referências
bíblicas das notas e das epígrafes, o latim do processo (prefácio, nota 1)
nem o latim de São Bernardo (aprovações, §37) contra um texto aberto. O
prefácio e as aprovações são da edição de 1893 e não estão na de 1883; foram
conferidos só com o texto francês de trabalho.

#### Lições do lote

Este é o último lote da tradução: com ele, os 85 sermões e os dois textos de
abertura estão traduzidos. As lições ficam registradas para uma revisão
futura e não substituem as dos ciclos 4 a 8. Os exemplos são deste lote.

1. **«me direz-vous» é «dir-me-eis»**, e «me diras-tu» dentro de um «tu» é
   «dir-me-ás» (v03 §9). O «me» não cai (v03 §6, §7, §10, §16, §17; v04
   §9, §17, §19).
2. **As vírgulas de 6.4:**
   - a vírgula antes de «et» fica: «cai sobre ele, e o esmaga» (v01 §6),
     «meritórias, e dignas» (v04 §21), «mal construídas, e, portanto,»
     (prefácio §6);
   - a relativa sem vírgula no francês fica sem vírgula: «a vida que está
     cheia de tantas misérias» (v02 §6), «as indulgências que são» (v04
     §9); a explicativa com vírgula a guarda: «de um espírito, que era»
     (prefácio §9);
   - o «;» ou a vírgula entre o sujeito e o verbo sai: «a caça mais
     terrível às feras pintou-lhe» (v01 §22), «não pede as luzes do
     Espírito Santo só pode fazer» (v04 nota 1).
3. **O sentido da pergunta que a edição fecha com ponto ou com «!»:** a
   negativa afirma, com «bem»: «Bem tinha eu razão» (v02 §13), «Jesus Cristo
   bem nos disse» (v03 §16), «bem parece natural» (v03 §18) (R-L3-03); a
   positiva nega: «Meu Deus! não podemos deixar perecer» (v04 §19,
   R-v55-19).
4. **Número no tratamento** (6.2; lição 2 do ciclo 5):
   - o vocativo no singular marca o singular: «Ah! infeliz, dir-te-á Jesus
     Cristo» (v01 §18), «Dize antes, pecador» (v01 §21), «miserável,
     presta-me contas» (v02 §25), «Dize-me, miserável» (v02 §28);
   - sem vocativo, o particípio ou o adjetivo que só concorda com o «vous»
     vai ao plural, e o «tu» aberto por um «mon ami» fecha com o parágrafo
     (v03 §11).
5. **Formas da casa:** «Le/La voici» → «Ei-lo/Ei-la» (v01 §26, v02 §25, v03
   §22, v04 §17); «vouloir bien» → «dignar-se» (v02 §17, §25; v04 §14);
   «faire l’aumône» → «dar esmola» (v04 §17, §19, §24); «Tenez» interjeição
   → «Olha» (v03 §23); «se garder bien de» → «guardar-se bem de» (v03 §14);
   «vous n’y pensez pas» → «não pensais nisso» (v04 §9); «ravissement» →
   «arrebatamento» (v01 §8).
6. **Tempo e modo do francês** (lição 7 do ciclo 8): «me perdoou» (v01 §25),
   «dizem entre si» (v02 §20), «só podíamos» (v03 §4), «dos que tivessem
   omitido» (v04 §12), «que devíamos sofrer» (v04 §22), «Confessar-vos-ei»
   (aprovações §45); «como se fosse» (v04 §23).
7. **Decalques:** «há bem com que fazer» → «há muito que fazer» (v03 §16,
   §17); «Se vos achais de ter» → «Se vos acontece ter» (v04 §14); «só
   demasiado verdadeiro» → «por demais verdadeiro» (v04 §19); «no último
   ponto» → «ao último ponto» (v04 §21); «Davi pecou bem» → «Davi bem pecou»
   (v02 §14).
8. **Colocação:** a frase não começa por pronome átono; com o futuro, a
   mesóclise: «Ter-vos-á mandado» (v04 §13), «disseram-vos» (v02 §12);
   «Conhecei-los» (v04 §18).
9. **Cartas:** «l’assurance de mes sentiments» → «a certeza dos meus
   sentimentos»; «félicitations» → «felicitações», não «cumprimentos»;
   «auditeurs étrangers» → «ouvintes de fora» (aprovações §22, §29, §37,
   §38, §50, §70).

#### v01

**Decisões G:**

- G-01 «o Filho de Deus» na linha francesa da epígrafe: confirmado (ponto 3 da preparação); o latim fica.
- G-02 «talvez… ouçamos»: confirmado.
- G-03 «fracard» lido «fracas», «estrondo»: confirmado (erro da edição lido pelo sentido).
- G-04 «secarão de pavor sobre a planta dos seus pés»: confirmado; é a imagem do pregador, que a repete no §7.
- G-05 «viu todas as vossas ações»: confirmado.
- G-06 «não poderíeis… sem derramar»: confirmado (R-v55-19).
- G-07 a frase sem sujeito próprio («Querendo… a arca de Noé»): confirmado, como a edição.
- G-08 «Josefo», «cutelo»: confirmados.
- G-09 → R-v01-03 («nos caos do mar»).
- G-10 «côvados»: confirmado.
- G-11 «ouviremos… veremos»: confirmado.
- G-12 o corpo em «tu» e os membros em «vós»: confirmado; mas «vous y verrez… votre cœur» volta ao corpo → R-v01-05.
- G-13 → R-v01-04 («arrebatamento», precedente).
- G-14 «Vedes todas essas virgens…»: confirmado. É convite a olhar, não pergunta que nega; R-v55-19 não se aplica.
- G-15 o plural «almas» fica; o recíproco → R-v01-06.
- G-16 a pergunta com «quem» fechada com ponto: confirmada.
- G-17 «que tanto desprezou» (3ª pessoa da edição): confirmado.
- G-18 «Aí vem ele»: confirmado.
- G-19 «maldades» para o plural «noirceurs»: confirmado. O singular «noirceur» tem precedente, «negrura» (v11, v20, v34…), e o §18 já o usa.
- G-20 «os pecados dos teus filhos são os teus»: confirmado, como a edição; a nota 2 cita a frase.
- G-21 «juramentos»: confirmado (v07, v09).
- G-22 «Vede-los, estes maus cristãos»: confirmado (lição 8 do ciclo 8).
- G-23 → R-v01-07 e R-v01-09 («tu» no §18 e no §21, pelo vocativo singular). O §19 fica no plural: a própria edição dá o plural a essa fala («leur dira le Seigneur», «pécheurs ingrats et aveugles»), e o «maudit… criminel» do fim segue esse plural.
- G-24 «Meu amigo» sem segunda pessoa até o plural «êtes-vous allés»: confirmado.
- G-25 «Mas vedes bem que…»: confirmado (R-L3-03).
- G-26 «tiraríamos proveito disso»: confirmado.
- G-27 → R-v01-11 (o «;» entre sujeito e verbo sai, não vira vírgula).
- G-28 «já tinha pago a metade»: confirmado.
- G-29 → R-v01-12 («me perdoou»).
- G-30 registrado: as referências ficam como a edição dá, normalizadas no padrão brasileiro; esta revisão não as conferiu com um texto bíblico.

**Correções aplicadas pelo revisor (13):**

- **R-v01-01** (§1): «pelo eclipse do sol e da lua, pela queda das estrelas e por um completo transtorno da natureza» → «pelo eclipse do sol, da lua, pela queda das estrelas, e por um completo transtorno da natureza». «par l’éclipse du soleil, de la lune, par la chute des étoiles, et par…»: o «e» entre «sol» e «lua» não está no francês, e a vírgula antes de «et» fica (6.4).
- **R-v01-02** (§6): «cai sobre ele e o esmaga» → «cai sobre ele, e o esmaga». «lui tombe dessus, et l’écrase»: a vírgula antes de «et» fica (6.4).
- **R-v01-03** (§7): «As árvores e as casas serão arrastadas no caos do mar[^1]» → «As árvores e as casas serão arrastadas nos caos do mar[^1]». G-09: «dans les chaos de la mer»: «caos» é invariável e o plural fica no artigo, como no §8 («nos seus caos»); a nota 1 cita a expressão sem artigo («Caos do mar») e não muda.
- **R-v01-04** (§8): «num arroubamento contínuo» → «num arrebatamento contínuo». G-13: «ravissement» → «arrebatamento», como nos sermões fechados (v26, v29, v65).
- **R-v01-05** (§8): «Ah! vós vereis ali Aquele que, tantas vezes, veio repousar no vosso coração.» → «Ah! tu verás ali Aquele que, tantas vezes, veio repousar no teu coração.». G-12: «votre cœur», um só coração: depois dos olhos, dos ouvidos, dos pés e das mãos, a alma volta a falar ao corpo, em «tu» como no começo da fala (R-L3-01); o §12 confirma, com «Viens, maudit corps… tu seras».
- **R-v01-06** (§12): «estas malditas almas darão umas às outras mil e mil maldições» → «estas malditas almas se darão mutuamente mil e mil maldições». G-15: «se donneront» é recíproco entre o corpo e a alma (no §8, «darão mil e mil bênçãos um ao outro»); «umas às outras» punha as almas a se maldizerem entre si. O plural «almas» fica como a edição.
- **R-v01-07** (§18): «Ah! infelizes, dir-vos-á Jesus Cristo, se tivésseis nascido entre as nações idólatras que jamais ouviram falar do verdadeiro Deus, ainda poderíeis um pouco desculpar-vos com a vossa ignorância; mas vós, cristãos, que tivestes a felicidade de nascer no seio da minha Igreja, (de ser) criados no centro da luz, vós a quem falam da vossa felicidade eterna? Desde a vossa infância, ensinavam-vos tudo o que era preciso fazer para a conseguir, vós a quem jamais deixaram de instruir, de exortar e de repreender, ousais desculpar-vos com a vossa ignorância! Ah! infelizes, se vivíeis na ignorância, era bem porque não tínheis querido instruir-vos; era bem porque não tínheis querido aproveitar as instruções ou porque as tínheis fugido. Ide, infelizes! ide, as vossas desculpas só vos tornam ainda mais dignos de maldições! Ide, malditos filhos, para os infernos arder com a vossa ignorância.» → «Ah! infeliz, dir-te-á Jesus Cristo, se tivesses nascido entre as nações idólatras que jamais ouviram falar do verdadeiro Deus, ainda poderias um pouco desculpar-te com a tua ignorância; mas tu, cristão, que tiveste a felicidade de nascer no seio da minha Igreja, (de ser) criado no centro da luz, tu a quem falam da tua felicidade eterna? Desde a tua infância, ensinavam-te tudo o que era preciso fazer para a conseguir, tu a quem jamais deixaram de instruir, de exortar e de repreender, ousas desculpar-te com a tua ignorância! Ah! infeliz, se vivias na ignorância, era bem porque não tinhas querido instruir-te; era bem porque não tinhas querido aproveitar as instruções ou porque as tinhas fugido. Vai, infeliz! vai, as tuas desculpas só te tornam ainda mais digno de maldições! Vai, maldito filho, para os infernos arder com a tua ignorância.». G-23: o vocativo marca o singular (lição 2 do ciclo 5): «vous, chrétien», «maudit enfant», com «né», «élevé» e «plus digne». Cristo responde a um só pecador, o que se desculpa com a ignorância: «tu» de «Ah! infeliz» até o fim do parágrafo (6.2, o «vous» a uma pessoa dentro de um relato). A convocação antes («Vinde, pecadores orgulhosos… Não sabíeis, dizeis») fica no plural.
- **R-v01-08** (§19): «É que só rezastes por rotina ou hábito.» → «E é que só rezastes por rotina ou hábito.». «Et c’est que…»: o «E» do francês não se perde.
- **R-v01-09** (§21): «Dizei antes, pecadores, que tínheis preferido seguir a via larga que vos conduziu a esta desgraça em que vos encontrais, ao caminho que o Filho de Deus traçou ele mesmo. A verdadeira causa das vossas quedas e da vossa reprovação não vem, pois, nem dos maus exemplos, nem das ocasiões, nem das vossas fraquezas, nem das graças que vos faltavam; mas somente das más disposições do vosso coração que não quisestes reprimir. Se fizestes o mal, é porque bem o quisestes. A vossa perda só vem, pois, de vós.» → «Dize antes, pecador, que tinhas preferido seguir a via larga que te conduziu a esta desgraça em que te encontras, ao caminho que o Filho de Deus traçou ele mesmo. A verdadeira causa das tuas quedas e da tua reprovação não vem, pois, nem dos maus exemplos, nem das ocasiões, nem das tuas fraquezas, nem das graças que te faltavam; mas somente das más disposições do teu coração que não quiseste reprimir. Se fizeste o mal, é porque bem o quiseste. A tua perda só vem, pois, de ti.». G-23: «Dites plutôt, pécheur»: o vocativo marca o singular (lição 2 do ciclo 5), com «qui vous a conduit»; «tu» do vocativo até o fim do parágrafo.
- **R-v01-10** (§22): «a sua bondade e a sua misericórdia passaram para vós» → «a sua bondade e a sua misericórdia acabaram para vós». «sont passées pour vous»: passaram, isto é, acabaram para vós; «passaram para vós» dizia que foram dadas a vós.
- **R-v01-11** (§22): «a caça mais terrível às feras, pintou-lhe» → «a caça mais terrível às feras pintou-lhe». G-27: o «;» de 1883 está entre o sujeito («un peintre chrétien à qui…») e o verbo («lui peignit»): sai, como a vírgula entre sujeito e verbo (6.4); não vira vírgula.
- **R-v01-12** (§25): «até que o bom Deus me perdoasse» → «até que o bom Deus me perdoou». G-29: «jusqu’à ce que le bon Dieu m’a pardonné»: o indicativo de 1883 diz o perdão como fato; o subjuntivo fazia dele um fim ainda não alcançado.
- **R-v01-13** (§26): «Aqui está: é que» → «Ei-lo: é que». «Le voici :» → «Ei-lo:», a forma da casa já fixada nas lições («Le/La/Les voici» → «Ei-lo/Ei-la/Ei-los»).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v02

**Decisões G:**

- G-01 «novíssimos»: confirmado (v08, v26).
- G-02 «Quem é aquele que»: confirmado (v55).
- G-03 «para dizer melhor»: confirmado (v05, v28).
- G-04 «seria preciso mais alguma coisa?»: confirmado.
- G-05 «II voit» lido «Il voit»: confirmado; «Ah ! Ciel !» → R-v02-03 («Céus!»).
- G-06 «canteiros»: confirmado.
- G-07 «mostrar-no-lo»: confirmado.
- G-08 Santo Ambrósio ao imperador em «tu»: confirmado; o bispo ao imperador não está entre as deferências de 6.2.
- G-09 «arranca… e toma»: confirmado (o «et» que falta, lido pelo sentido).
- G-10 «se me perguntardes»: confirmado.
- G-11 as duas perguntas fechadas com ponto: confirmadas. A positiva do começo do §15 nega, como está («não poderíamos viver», R-v55-19); as que começam por «Quem é aquele que» ficam como perguntas com o ponto da edição, como no v01 (G-16).
- G-12 «eles» → «vós» como a edição: confirmado.
- G-13 «meus amigos» em «vós»: confirmado.
- G-14 «Santo Padre»: confirmado.
- G-15 «morada de prantos e de lágrimas»: confirmado.
- G-16 «cobertos» e a maiúscula: confirmados (erros da edição lidos pelo sentido).
- G-17 «grilhões», «pelos nas pálpebras»: confirmados.
- G-18 o superior a São João Clímaco em «tu», com «meu pai»: confirmado.
- G-19 → R-v02-14 (o presente da edição fica: «dizem entre si»).
- G-20 «mornos»: confirmado (v56).
- G-21 «bons pensamentos»: confirmado.
- G-22 → R-v02-15 («miserável… presta-me contas», vocativo singular).
- G-23 «negócios do tempo»: confirmado.
- G-24 «ó que engano»: confirmado.
- G-25 o futuro do indicativo da edição: confirmado.
- G-26 «formos»: confirmado.
- G-27 → R-v02-18 («tu», vocativo e predicado no singular).
- G-28 a frase cortada: confirmada, como a edição.
- G-29 o título «L’Échelle sainte» em francês e «quinto degrau»: confirmados (ponto 4 da preparação).
- G-30 registrado: as referências ficam como a edição dá, normalizadas no padrão brasileiro; esta revisão não as conferiu com um texto bíblico.

**Correções aplicadas pelo revisor (18):**

- **R-v02-01** (§6): «poderíamos apegar-nos à vida, que está cheia de tantas misérias?» → «poderíamos apegar-nos à vida que está cheia de tantas misérias?». «la vie qui est remplie…»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v02-02** (§10): «não está mais adiantado do que ele, que acaba de entrar» → «não está mais adiantado do que ele que acaba de entrar». «que lui qui ne fait que d’entrer»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v02-03** (§10): «Ah! Céu! que desgraça!» → «Ah! Céus! que desgraça!». G-05: «Ciel !», exclamação: em português, «Céus!». Não há outro «Ciel !» nos sermões fechados.
- **R-v02-04** (§11): «Os bons grãos, que são os justos, o Pai eterno os porá no seu celeiro, que é o céu; os maus grãos e a palha, que são os pecadores, serão atados em feixes e os lançarão no fogo, que é o inferno;» → «Os bons grãos que são os justos, o Pai eterno os porá no seu celeiro que é o céu; os maus grãos e a palha que são os pecadores serão atados em feixes e os lançarão no fogo que é o inferno;». As quatro relativas não têm vírgula no francês e ficam sem ela (6.4); a vírgula de 1883 entre o sujeito («la paille qui sont les pécheurs») e o verbo («seront liés») sai (6.4).
- **R-v02-05** (§12): «E por quê? vos disseram.» → «E por quê? disseram-vos.». «vous a-t-on dit»: o inciso começa pelo verbo, com o pronome depois, como «diz-nos ele», «disse-me»; o pronome átono não abre a oração.
- **R-v02-06** (§13): «Que teríeis de chorar em vão durante toda a eternidade» → «Que em vão choraríeis durante toda a eternidade». «vous auriez beau pleurer»: choraríeis em vão; «teríeis de chorar» punha uma obrigação que o francês não tem.
- **R-v02-07** (§13): «Eu tinha razão em vos dizer que» → «Bem tinha eu razão em vos dizer que». «N’avais je pas raison de vous dire… .»: a pergunta negativa que a edição fecha com ponto afirma, com «bem» (R-L3-03).
- **R-v02-08** (§13): «Quando viestes aqui na vossa infância, disseram-vos que,» → «Quando viestes aqui na vossa infância, disseram-vos bem que,». «ne vous a-t-on pas dit qu’… .»: a pergunta negativa que a edição fecha com ponto afirma, com «bem» (R-L3-03).
- **R-v02-09** (§14): «na casa daquele que ousara ultrajar» → «na casa Daquele que ousara ultrajar». «la maison de Celui qu’il avait osé outrager»: a maiúscula de 1883 para Deus fica, como «Aquele» no v01 §8.
- **R-v02-10** (§14): «Davi pecou bem, e o Senhor bem o perdoou.» → «Davi bem pecou, e o Senhor bem o perdoou.». «David a bien péché, et le Seigneur l’a bien pardonné»: o «bien» reforça o verbo, «de fato pecou»; «pecou bem» dizia que pecou com habilidade.
- **R-v02-11** (§17): «para ver se o bom Deus quererá perdoar-me» → «para ver se o bom Deus se dignará perdoar-me». «si le bon Dieu voudra bien me pardonner»: «vouloir bien» é «dignar-se» (decalques, lição 3 do ciclo 4).
- **R-v02-12** (§17): «Assim passavam a vida, que não era senão um martírio contínuo.» → «Assim passavam a vida que não era senão um martírio contínuo.». «leur vie qui n’était qu’un martyre continuel»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v02-13** (§20): «que será, então, da nossa sorte, de nós que, sendo tão pecadores, e nenhuma penitência?» → «qual será, então, a sorte de nós que, sendo tão pecadores, e nenhuma penitência?». «que sera donc notre sort à nous qui…»: qual será a nossa sorte; «que será da nossa sorte» perguntava o que vai acontecer à sorte.
- **R-v02-14** (§20): «Façamos, diziam, como os ninivitas.» → «Façamos, dizem entre si, como os ninivitas.». G-19: «Faisons, se disent-ils»: o presente da edição fica (lição 7 do ciclo 8, tempo e modo do francês), e o «se» recíproco não se perde, como em «ils se disaient les uns aux autres» logo antes.
- **R-v02-15** (§25): «Pois bem, miseráveis, prestai-me contas de tudo o que a minha misericórdia fez por vós!» → «Pois bem, miserável, presta-me contas de tudo o que a minha misericórdia fez por ti!». G-22: «Eh bien ! misérable, rendez-moi compte»: o vocativo singular marca o singular (lição 2 do ciclo 5); Cristo fala a um só pecador, em «tu» (6.2), como no v01 §18 e §21.
- **R-v02-16** (§25): «as graças que a bondade de Deus quer ainda conceder-nos hoje» → «as graças que a bondade de Deus se digna ainda conceder-nos hoje». «que la bonté de Dieu veut bien encore nous accorder»: «vouloir bien» é «dignar-se» (decalques, lição 3 do ciclo 4).
- **R-v02-17** (§25): «Eis: Ah! diremos» → «Ei-la: Ah! diremos». «Le voici :» (o «langage»): «Ei-la:», a forma da casa já fixada nas lições («Le/La/Les voici» → «Ei-lo/Ei-la/Ei-los»).
- **R-v02-18** (§28): «Dizei-me, miseráveis, que há tantos anos tendes pecados escondidos nas vossas confissões, que sois culpados de tantos sacrilégios quantas comunhões fizestes; ai, se nisso cresseis um pouquinho, morreríeis de horror de vós mesmos, pensando a todo momento que estais expostos a ir prestar contas» → «Dize-me, miserável, que há tantos anos tens pecados escondidos nas tuas confissões, que és culpado de tantos sacrilégios quantas comunhões fizeste; ai, se nisso cresses um pouquinho, bem morrerias de horror de ti mesmo, pensando a todo momento que estás exposto a ir prestar contas». G-27: o vocativo singular «misérable» e o predicado «coupable» marcam o singular (lição 2 do ciclo 5): «tu» até o fim da frase, com «exposé»; o «vós» volta com «Oui, M.F.». «ne mourriez-vous pas… .»: a negativa que a edição fecha com ponto afirma, com «bem» (R-L3-03).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v03

**Decisões G:**

- G-01 «scandatizatus» como a edição: confirmado (o latim da edição fica letra por letra).
- G-02 «não tomar» (futuro do subjuntivo): confirmado.
- G-03 «vanglória», «limitado»: confirmados.
- G-04 «sejamos tão covardes que… violamos»: confirmado (modo do francês, lição 7 do ciclo 8).
- G-05 «Infelizes!» no plural (fala aos perseguidores, que são muitos) e o ponto da pergunta com «que»: confirmados.
- G-06 o «tu» do 1º «mon ami» do §4 até o fim do parágrafo: confirmado (R-v27-01).
- G-07 «não devemos falar disso com eles»: confirmado.
- G-08 «tende bem a certeza»: confirmado.
- G-09 «podemos… escravos» para o «peut-on»: confirmado.
- G-10 «onde se comia carne»: confirmado.
- G-11 o plural antes do «mon ami» do §10: confirmado (lição 2 do ciclo 5).
- G-12 «. –»: confirmado.
- G-13 → R-v03-08: o §11 vai para «vós». Os particípios no singular só concordam com o «vous» e não marcam uma pessoa (lição 2 do ciclo 5); o «tu» aberto pelo «mon ami» fecha com o parágrafo, e o §11 acaba no plural «pauvres esclaves».
- G-14 Mt 6,24 em «vós» dentro do «tu»: confirmado (a palavra citada é a de Cristo aos discípulos).
- G-15 «Não é verdade que ficas muito bem…!»: confirmado.
- G-16 «Pobre cego! como és digno de lástima!»: confirmado (vocativo no singular).
- G-17 «ma tragas»: confirmado.
- G-18 «Vai… vai cortar» (Herodes ao carrasco, uma pessoa num relato): confirmado.
- G-19 «São Máximo»: confirmado, sem acréscimo.
- G-20 a frase ao pé da letra: confirmada.
- G-21 → R-v03-13: a negativa fechada com «!» afirma, com «bem» (R-L3-03).
- G-22 → R-v03-16: a afirmação com o ponto fica, mas leva «bem» (R-L3-03).
- G-23 «desarrazoar»: confirmado.
- G-24 «vós» para a religião personificada: confirmado.
- G-25 o «tu» do «mon ami» do §23 até o fim do parágrafo: confirmado.
- G-26 «Não estão eles pesarosos…» com o ponto: confirmado (R-v55-19).
- G-27 «só procura Deus»: confirmado.
- G-28 «Conf. lib. II, c. II, 7.» como a edição: confirmado.
- G-29 limitação registrada; esta revisão também não conferiu as referências com um texto bíblico.

**Correções aplicadas pelo revisor (19):**

- **R-v03-01** (§4): «só passaram a vida a vomitar, pelos seus escritos, tudo o que» → «só passaram a vida a vomitar pelos seus escritos tudo o que». «qu’à vomir par leurs écrits tous ce que»: o francês não separa o verbo do objeto com vírgulas (6.4).
- **R-v03-02** (§4): «e que, abandonando-a, só poderíamos ser infelizes?» → «e que, abandonando-a, só podíamos ser infelizes?». «nous ne pouvions être que malheureux»: o imperfeito do francês (lição 7 do ciclo 8).
- **R-v03-03** (§6): «Mas, direis agora:» → «Mas, dir-me-eis agora:». «me direz-vous»: «dir-me-eis», a forma dos sermões fechados (168 vezes); o «me» tinha caído.
- **R-v03-04** (§6): «um miserável que dirão e de não temer» → «um miserável que dirão, e de não temer». «qu’en-dira-t-on, et de ne pas craindre»: a vírgula antes de «et» fica (6.4).
- **R-v03-05** (§7): «É verdade, direis, que» → «É verdade, dir-me-eis, que». «me direz-vous»: «dir-me-eis» (o «me» tinha caído).
- **R-v03-06** (§9): «Ah! dirás, farei muito mais mal» → «Ah! dir-me-ás, farei muito mais mal». «me direz-vous», dentro do «tu» do «mon ami»: «dir-me-ás» (o «me» tinha caído).
- **R-v03-07** (§10): «– Mas, direis, somos bem forçados» → «– Mas, dir-me-eis, somos bem forçados». «me direz-vous»: «dir-me-eis» (o «me» tinha caído).
- **R-v03-08** (§11): «Quantas vezes este maldito respeito humano te impediu de assistir ao catecismo, à oração da noite? Quantas vezes, estando em tua casa e fazendo algumas orações ou algumas leituras de piedade, te escondeste ao ver chegar alguém. Quantas vezes o respeito humano te fez violar a lei do jejum ou da abstinência, não ousando assim dizer que jejuavas, ou que não comias carne? Quantas vezes não ousaste dizer o teu Angelus diante dos outros, ou te contentaste em dizê-lo no teu coração, ou saíste para dizê-lo fora? Quantas vezes não fizeste orações de manhã ou à noite, porque te encontravas com pessoas que não as faziam; e tudo isso por receio de que zombassem de ti.» → «Quantas vezes este maldito respeito humano vos impediu de assistir ao catecismo, à oração da noite? Quantas vezes, estando em vossa casa e fazendo algumas orações ou algumas leituras de piedade, vos escondestes ao ver chegar alguém. Quantas vezes o respeito humano vos fez violar a lei do jejum ou da abstinência, e não ousando assim dizer que jejuáveis, ou que não comíeis carne? Quantas vezes não ousastes dizer o vosso Angelus diante dos outros, ou vos contentastes em dizê-lo no vosso coração, ou saístes para dizê-lo fora? Quantas vezes não fizestes orações de manhã ou à noite, porque vos encontrastes com pessoas que não as faziam; e tudo isso por receio de que zombassem de vós.». G-13: sem vocativo no singular, os particípios «caché», «contenté», «sorti» só concordam com o «vous» e vão para o plural (lição 2 do ciclo 5); o «tu» do «mon ami» do §10 fecha com o parágrafo, e o §11 acaba no plural «Allez, pauvres esclaves du monde». Junto: «, et n’osant» → «, e não ousando» (6.4); «parce que vous vous êtes trouvé» → «vos encontrastes» (tempo do francês, lição 7 do ciclo 8).
- **R-v03-09** (§12): «não procures nem sigas senão um senhor» → «não procures, e não sigas senão um senhor». «ne cherchez, et ne suivez qu’un maître»: a vírgula e o «et» do francês ficam (6.4).
- **R-v03-10** (§14): «Mas a infeliz não se atreveu a pedi-la» → «Mas a infeliz guardou-se bem de lha pedir». «se garda bien de la lui demander»: «guardar-se bem de», como em v41 e v47; «não se atrever» muda o sentido.
- **R-v03-11** (§15): «Quantos que são mais reservados nas suas palavras e mais modestos na igreja» → «Quantas que são mais reservadas nas suas palavras e mais modestas na igreja». «Combien qui sont plus réservées … et plus modestes»: o feminino do francês (as pessoas).
- **R-v03-12** (§16): «Mas, direis, há bem com que fazer para que o mundo» → «Mas, dir-me-eis, há muito que fazer para que o mundo». «me direz-vous»: «dir-me-eis»; «il y a bien de quoi faire» é «há muito que fazer», como «Il y a bien à faire» no §23; «há bem com que fazer» é decalque.
- **R-v03-13** (§16): «Além disso, Jesus Cristo nos disse: Bem-aventurados» → «Além disso, Jesus Cristo bem nos disse: Bem-aventurados». G-21: a pergunta negativa que a edição fecha com «!» afirma, com «bem» (R-L3-03).
- **R-v03-14** (§17): «Mas, direis, há ainda bem com que fazer.» → «Mas, dir-me-eis, há ainda muito que fazer.». Como no §16: «dir-me-eis» e «há muito que fazer».
- **R-v03-15** (§17): «por mais que soframos, nada os pode deter» → «por mais que sofram, nada os pode deter». «ils ont beau souffrir»: terceira pessoa do plural, não «nós».
- **R-v03-16** (§18): «Como, meus irmãos, não parece natural que» → «Como, meus irmãos, bem parece natural que». G-22: a pergunta negativa fechada com ponto afirma, com «bem» (R-L3-03).
- **R-v03-17** (§22): «quereis uma prova? eis.» → «quereis uma prova? ei-la.». «la voici»: «ei-la», forma da casa.
- **R-v03-18** (§22): «Está bem convencida de que só» → «Está por demais convencida de que só». «Elle est trop bien convaincue»: o «trop» tinha caído.
- **R-v03-19** (§23): «Toma, meu amigo, escuta-me» → «Olha, meu amigo, escuta-me». «Tenez», interjeição: «Olha/Olhai», como em v12, v19, v31, v42, v43, v47, v50; «Toma» só quando se entrega algo (v48, v84).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v04

**Decisões G:**

- G-01 a linha francesa da epígrafe sem ponto final, como a edição: confirmado.
- G-02 «remitidos»: confirmado (v74; os sermões fechados usam «perdoar» e «remitir»).
- G-03 → R-v04-01 («com a condição de sofrermos»).
- G-04 «quarta disposição»: confirmado (é a palavra do francês).
- G-05 o ponto da edição: confirmado.
- G-06 os parênteses do original: confirmados.
- G-07 «escavam», «de carnaval»: confirmados.
- G-08 «était pas» lido «n’était pas»; «(as obras mais)»: confirmados.
- G-09 «Não se deve deixar nada»: confirmado.
- G-10 «vos perdoará os nossos pecados», como a edição: confirmado.
- G-11 os singulares no plural do auditório: confirmado (lição 2 do ciclo 5).
- G-12 «tostões»: confirmado (R-L3-02).
- G-13 a referência no corpo e a nota 4: confirmadas as duas, como a edição.
- G-14 «patrões e patroas», «criados»: confirmados.
- G-15 «este pobre rapaz»: confirmado.
- G-16 o «!» fica; o sentido → R-v04-22 (a pergunta positiva fechada com «!» nega, R-v55-19).
- G-17 → R-v04-28 («Cabe a nós», a alternativa).
- G-18 «200 dias» no texto: confirmado na imagem de 1883 (tomo 1, p. 102 do PDF), que traz «200 jours»; a nota 6 dá 300 e fica como está.
- G-19 → R-v04-29: a imagem de 1883 (mesma página) traz «100 jours». O «!OO» do texto francês é o «1» dessa fonte lido como «!», e «OO» são zeros; os registros da Etapa 1 não tratam desse ponto. A tradução segue a imagem; o texto francês fica como está até decisão do responsável.
- G-20 «via-sacra»: confirmado.
- G-21 «denegristes»: confirmado.
- G-22 o sermão cortado, como a edição: confirmado.
- G-23 «Pio IX», «Loreto», «Pio VII»: confirmados.
- G-24 os nomes das ladainhas em português e «S. Cong. dos Ritos»: confirmados.
- G-25 limitação registrada; esta revisão também não conferiu as referências com um texto bíblico.

**Correções aplicadas pelo revisor (36):**

- **R-v04-01** (§1): «com a condição de que sofrermos uma pena temporal» → «com a condição de sofrermos uma pena temporal». G-03: «à condition que nous subirons»: o futuro do subjuntivo não cabe depois de «de que»; o infinitivo pessoal «de sofrermos» guarda a pessoa e o futuro da condição.
- **R-v04-02** (§1): «vou mostrar-vos o que é a satisfação, que é a quarta disposição» → «vou mostrar-vos o que é a satisfação que é a quarta disposição». «la satisfaction qui est la quatrième disposition»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v04-03** (§3): «como diz o vosso catecismo» → «como vos diz o vosso catecismo». «comme vous dit votre catéchisme»: o «vous» tinha caído.
- **R-v04-04** (§7): «Ele diz mesmo que vai descer» → «Ele mesmo diz que vai descer». «Il dit lui-même»: «ele mesmo diz»; «diz mesmo» é «chega a dizer».
- **R-v04-05** (§9): «Mas, direis, quais são, então,» → «Mas, dir-me-eis, quais são, então,». «me direz-vous»: «dir-me-eis», a forma dos sermões fechados; o «me» tinha caído.
- **R-v04-06** (§9): «e a quinta, as indulgências, que são (as obras mais) fáceis» → «e a quinta, as indulgências que são (as obras mais) fáceis». «les indulgences qui sont»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v04-07** (§9): «mas não pensais bem!» → «mas não pensais nisso!». «vous n’y pensez pas !»: «não pensais nisso», como em v34 e v84.
- **R-v04-08** (§12): «Mas só falo aqui dos que omitiram toda a sua penitência ou uma parte considerável, e não dos que a esqueceram ou que não puderam fazê-la» → «Mas só falo aqui dos que tivessem omitido toda a sua penitência ou uma parte considerável, e não dos que a tivessem esquecido ou que não tivessem podido fazê-la». «ceux qui auraient omis… qui l’auraient oubliée ou qui n’auraient pas pu»: o condicional do francês é hipótese; o pretérito perfeito o fazia fato (lição 7 do ciclo 8).
- **R-v04-09** (§13): «Por exemplo, vos terá ordenado» → «Por exemplo, ter-vos-á ordenado». Com o futuro, a mesóclise, como «dir-vos-ei»; a frase seguinte começava pelo pronome átono.
- **R-v04-10** (§13): «Vos terá mandado mortificar-vos» → «Ter-vos-á mandado mortificar-vos». A frase não começa por pronome átono; com o futuro, a mesóclise.
- **R-v04-11** (§14): «não é senão por receio que tem de nos desgostar» → «não é senão pelo receio que tem de nos desgostar». «dans la crainte qu’il a»: a relativa pede o artigo.
- **R-v04-12** (§14): «Se vos achais de ter alguma coisa para comer» → «Se vos acontece ter alguma coisa para comer». «Si vous vous trouvez d’avoir»: «achar-se de» é decalque; o sentido é «acontecer».
- **R-v04-13** (§14): «Fomos negligentes no serviço de Deus, imponhamo-nos» → «Se fomos negligentes no serviço de Deus, imponhamo-nos». «Avons-nous été négligent…, imposons-nous»: a inversão do francês vale condição, como «Sentons-nous quelque répugnance…, jetons», que o rascunho verteu «Se sentimos…» no §15.
- **R-v04-14** (§14): «queira perdoar-nos todas as nossas negligências» → «se digne perdoar-nos todas as nossas negligências». «veuille bien nous pardonner»: «dignar-se» (lição 3 do ciclo 4).
- **R-v04-15** (§15): «Se esperarmos depois da nossa morte» → «Se esperarmos para depois da nossa morte». «Si nous attendons après notre mort»: deixar para depois da morte; «esperar depois da morte» diz outra coisa.
- **R-v04-16** (§17): «Mas eis as que dizem respeito à alma, que são ainda» → «Mas eis as que dizem respeito à alma que são ainda». «celles qui regardent l’âme qui sont encore»: a relativa sem vírgula no francês fica sem vírgula (6.4).
- **R-v04-17** (§17): «Mas, direis, como fazemos a esmola espiritual? Eis: é quando» → «Mas, dir-me-eis, como damos a esmola espiritual? Ei-lo: é quando». «me direz-vous»: «dir-me-eis»; «faire l’aumône»: «dar esmola» (lição 3 do ciclo 5); «Le voici»: «Ei-lo», forma da casa.
- **R-v04-18** (§17): «e a consolais com palavras cheias de bondade» → «vós a consolais com as vossas palavras cheias de bondade». «vous la consolez par vos paroles pleines de bonté»: o «e» não está no francês, e o possessivo de «vos paroles» tinha caído.
- **R-v04-19** (§18): «Conheceis-os um pouco?» → «Conhecei-los um pouco?». «conheceis» + «os» → «conhecei-los».
- **R-v04-20** (§18): «Meu Deus! quantas crianças perdidas por ignorância!» → «Meu Deus! quantos filhos perdidos por ignorância!». «que d’enfants perdus»: são os filhos do parágrafo («vos enfants» → «os vossos filhos»); com «crianças», «instruí-los», «confiá-los» e «deixando-os» não concordavam.
- **R-v04-21** (§19): «Pago-lhe o salário, direis,» → «Pago-lhe o salário, dir-me-eis,». «me direz-vous»: «dir-me-eis» (o «me» tinha caído).
- **R-v04-22** (§19): «Meu Deus! podemos deixar perecer almas tão preciosas» → «Meu Deus! não podemos deixar perecer almas tão preciosas». G-16: o «!» fica, mas a pergunta positiva que a edição fecha com «!» nega (R-v55-19).
- **R-v04-23** (§19): «Mas, direis, isso é bom de dizer.» → «Mas, dir-me-eis, isso é bom de dizer.». «me direz-vous»: «dir-me-eis» (o «me» tinha caído).
- **R-v04-24** (§19): «Isso é só demasiado verdadeiro.» → «Isso é por demais verdadeiro.». «Cela n’est que trop vrai»: «só demasiado» é decalque do «ne… que trop».
- **R-v04-25** (§19): «Mas, direis, longe de ter rezado» → «Mas, dir-me-eis, longe de ter rezado». «me direz-vous»: «dir-me-eis» (o «me» tinha caído).
- **R-v04-26** (§21): «todas as nossas ações meritórias e dignas de suprimir» → «todas as nossas ações meritórias, e dignas de suprimir». «méritoires, et dignes»: a vírgula antes de «et» fica (6.4).
- **R-v04-27** (§21): «estando cegos, no último ponto, sobre o nosso bem» → «estando cegos, ao último ponto, sobre o nosso bem». «au dernier point»: «ao último ponto» (ao extremo); «no último ponto» é decalque.
- **R-v04-28** (§21): «É próprio de nós, meus irmãos, sermos tão cegos» → «Cabe a nós, meus irmãos, sermos tão cegos». G-17: «Est-ce à nous… d’être»: «cabe a nós», a alternativa do tradutor; «é próprio de nós» diria que é o nosso costume.
- **R-v04-29** (§22): «há 300 dias[^7]» → «há 100 dias[^7]». G-19: a imagem de 1883 (tomo 1, p. 102 do PDF) traz «100 jours»; o «!OO» do texto francês é o «1» dessa fonte lido como «!», com «O» por zero. A nota 7, do editor, dá 300 dias e não muda o texto. O texto francês fica como está até decisão do responsável.
- **R-v04-30** (§22): «de todas as penas que deveríamos sofrer no purgatório» → «de todas as penas que devíamos sofrer no purgatório». «que nous devions souffrir»: o imperfeito do francês (lição 7 do ciclo 8).
- **R-v04-31** (§23): «por palavras injuriosas ou desprezíveis» → «por palavras injuriosas ou desdenhosas». «méprisantes»: que mostram desprezo; «desprezíveis» é «méprisables».
- **R-v04-32** (§23): «como se foi por maledicência» → «como se fosse por maledicência». «comme si c’était»: «como se» pede o imperfeito do subjuntivo.
- **R-v04-33** (nota 1 (1883)): «não pede as luzes do Espírito Santo, só pode fazer» → «não pede as luzes do Espírito Santo só pode fazer». A vírgula entre o sujeito e o verbo sai (6.4), e a citação fica igual à frase do corpo (§2).
- **R-v04-34** (nota 1 (1883)): «não pede as luzes do Espírito Santo, se expõe» → «não pede as luzes do Espírito Santo se expõe». A vírgula entre o sujeito e o verbo sai (6.4).
- **R-v04-35** (§19): «que esmola fazeis a esses pobres criados» → «que esmola dais a esses pobres criados». «quelle aumône faites-vous»: «dar esmola» (lição 3 do ciclo 5).
- **R-v04-36** (§24): «se negligenciastes fazer alguma esmola» → «se negligenciastes dar alguma esmola». «faire quelque aumône»: «dar esmola» (lição 3 do ciclo 5).

**Veredito:** APROVADO PARA FECHAMENTO.

#### v00-prefacio-1893

**Decisões G:**

- G-01 «PREFÁCIO»: confirmado.
- G-02 «Santo Cura d’Ars»: confirmado (ponto 7 da preparação).
- G-03 «Sua Grandeza o Senhor Bispo de Belley»: confirmado (6.2).
- G-04 «sufrágios» (aprovações, adesões): confirmado.
- G-05 «Sagrada Congregação dos Ritos» por extenso, como a edição: confirmado.
- G-06 o plural «foram compostos»: confirmado.
- G-07 «Ribadeneyra» com a grafia da edição: confirmado; cada texto segue o seu francês.
- G-08 «compêndios»: confirmado.
- G-09 «prédicas»: confirmado.
- G-10 «o padre Vianney» para «M. Vianney»: confirmado.
- G-11 «remetido»: confirmado.
- G-12 a 1ª do plural do editor: confirmada.
- G-13 «muita gente… tinha recusado»: confirmado.
- G-14 a pergunta com «?» da edição: confirmada.
- G-15 → R-v00-prefacio-1893-05: a vírgula entre o sujeito e o verbo sai, mas a da relativa explicativa fica (6.4).
- G-16 a citação sem dois-pontos e sem referência, como a edição: confirmada.
- G-17 «4 de agosto de 1893» e «Saint-Antoine (Isère)»: confirmados.
- G-18 «santo servo de Deus» em minúsculas: confirmado (o adjetivo antes do nome comum vai em minúscula em português; o §1 guarda «Servo de Deus», título do processo).
- G-19 «1º processo: Test.»: confirmado.
- G-20 o latim sem espaço antes de «;»: confirmado (é tipografia, não texto).
- G-21 a vírgula antes de «sur les vertus» sai: confirmado (separava o nome do seu complemento).
- G-22 os nomes próprios como a edição: confirmados.
- G-23 limitação registrada (o texto de 1893 não está na edição de 1883).
- G-24 limitação registrada; esta revisão também não conferiu a citação da Escritura nem o latim do processo.

**Correções aplicadas pelo revisor (5):**

- **R-v00-prefacio-1893-01** (§3): «Quais foram as fontes habituais onde foi buscar?» → «Quais foram as fontes habituais em que hauriu?». «où il puisa»: «puiser» é haurir, como no §8 («haurir na fonte»); «onde foi buscar» ficava sem objeto.
- **R-v00-prefacio-1893-02** (§3): «escritas da mão do Santo» → «escritas pela mão do Santo». «écrites de la main du Saint»: em português, «pela mão».
- **R-v00-prefacio-1893-03** (§5): «sem encorajamentos vindos do alto» → «sem encorajamentos vindos de cima». «venus de haut» (sem «en»): das autoridades da Igreja; «do alto» em português sugere o céu, que seria «d’en haut».
- **R-v00-prefacio-1893-04** (§6): «mal construídas e, portanto, ininteligíveis» → «mal construídas, e, portanto, ininteligíveis». «mal construites, et, partant inintelligibles»: a vírgula antes de «et» fica (6.4).
- **R-v00-prefacio-1893-05** (§9): «de um espírito que era ainda pouco cultivado» → «de um espírito, que era ainda pouco cultivado». G-15: a vírgula entre o sujeito e o verbo sai (6.4), mas a da relativa explicativa «d’un esprit, qui était peu cultivé encore» fica, como a edição.

**Veredito:** APROVADO PARA FECHAMENTO.

#### v00-aprovacoes-1893

**Decisões G:**

- G-01 «VIG. GER.»: confirmado.
- G-02 «ARCEBISPADO»: confirmado.
- G-03 «Arcipreste»: confirmado.
- G-04 «Santo Cura d’Ars»: confirmado (ponto 7 da preparação).
- G-05 «pároco d’Ars» para o cargo: confirmado.
- G-06 «nunca falaram»: confirmado.
- G-07 «o santo padre Vianney»: confirmado. «padre» é a forma escolhida para «M. Vianney» (prefácio, G-10), e o nome logo depois tira a confusão com o «Santo Padre».
- G-08 → R-v00-aprovacoes-1893-05 («Queirais aceitar a expressão delas»).
- G-09 «Lausanne», «Genebra»: confirmados.
- G-10 «Vicente de Paulo»: confirmado.
- G-11 «Mons.» para «Mgr»: confirmado (a abreviatura segue a edição).
- G-12 o título de Chocarne em português: confirmado.
- G-13 «vós» na carta de Montalembert: confirmado.
- G-14 → R-v00-aprovacoes-1893-10 («por defeito de incapacidade», a alternativa).
- G-15 «prédicas»: confirmado.
- G-16 «R.-P. Monnin» como a edição: confirmado.
- G-17 «curas d’Ars»: confirmado.
- G-18 a vírgula depois de «Sermons», erro evidente da edição, não passa: confirmado.
- G-19 a 3ª do plural para o «on»: confirmado.
- G-20 «o senhor vosso irmão»: confirmado.
- G-21 «São Sulpício»: confirmado.
- G-22 o fragmento como bloco à parte, como a edição: confirmado.
- G-23 «o senhor Bispo» e o «;» onde falta pontuação: confirmados (sem pontuação, a frase portuguesa ficaria sem sentido; o ponto fica registrado).
- G-24 «O padre TOCCANIER»: confirmado.
- G-25 as datas sem o «le»: confirmadas.
- G-26 os nomes próprios como a edição: confirmados.
- G-27 limitação registrada (o texto de 1893 não está na edição de 1883).
- G-28 limitação registrada; esta revisão também não conferiu o latim de São Bernardo.

**Correções aplicadas pelo revisor (12):**

- **R-v00-aprovacoes-1893-01** (§6): «que abrase os nossos corações no amor e na dedicação que animavam» → «que abrase os nossos corações do amor e da dedicação que animavam». «d’embraser nos cœurs de l’amour et du dévouement»: «abrasar de», a regência do francês e a do português («abrasado de amor»).
- **R-v00-aprovacoes-1893-02** (§22): «a segurança dos meus sentimentos» → «a certeza dos meus sentimentos». «l’assurance de mes sentiments»: na fórmula de carta, «a certeza»; «segurança» não tem esse sentido.
- **R-v00-aprovacoes-1893-03** (§29): «e junto aos ouvintes estrangeiros que atraía» → «e junto aos ouvintes de fora que atraía». «auditeurs étrangers»: os de fora da paróquia, atraídos pela fama do santo; «estrangeiros» diria de outro país.
- **R-v00-aprovacoes-1893-04** (§29): «e os nossos sinceros cumprimentos.» → «e as nossas sinceras felicitações.». «nos sincères félicitations»: «felicitações»; «cumprimentos» são saudações.
- **R-v00-aprovacoes-1893-05** (§30): «Queirais aceitá-la, Senhor Pároco,» → «Queirais aceitar a expressão delas, Senhor Pároco,». G-08: «Veuillez en agréer l’expression»: o «-la» não tinha a que se referir; «a expressão delas» retoma as felicitações do parágrafo anterior.
- **R-v00-aprovacoes-1893-06** (§37): «os meus agradecimentos e os meus cumprimentos» → «os meus agradecimentos e as minhas felicitações». «mes félicitations»: «felicitações».
- **R-v00-aprovacoes-1893-07** (§37): «As qualidades que reclamava São Bernardo nele resplandecem» → «As qualidades que reclamava São Bernardo aí resplandecem». «Les qualités que réclamait saint Bernard y éclatent»: o «y» são os volumes (os sermões), não o santo.
- **R-v00-aprovacoes-1893-08** (§38): «a segurança dos meus sentimentos reconhecidos» → «a certeza dos meus sentimentos reconhecidos». «l’assurance»: como no §22.
- **R-v00-aprovacoes-1893-09** (§45): «Confesso-vos também, Senhor Padre,» → «Confessar-vos-ei também, Senhor Padre,». «Je vous l’avouerai aussi»: o futuro do francês (lição 7 do ciclo 8).
- **R-v00-aprovacoes-1893-10** (§46): «por falta de capacidade» → «por defeito de incapacidade». G-14: a alternativa guarda as palavras da carta e faz sentido em português («por defeito de», por causa da falha de); «falta de capacidade» emendava o texto do bispo.
- **R-v00-aprovacoes-1893-11** (§50): «a segurança dos meus sentimentos mais afetuosos» → «a certeza dos meus sentimentos mais afetuosos». «l’assurance»: como no §22.
- **R-v00-aprovacoes-1893-12** (§70): «a nova segurança da minha muito afetuosa dedicação» → «a nova certeza da minha muito afetuosa dedicação». «la nouvelle assurance»: como no §22.

**Veredito:** APROVADO PARA FECHAMENTO.
