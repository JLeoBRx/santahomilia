# Revisão da oficina (Catena Aurea, João, Etapa 2)

Caderno do revisor. Aqui ficam o plano dos lotes, a próxima tarefa do
tradutor, as lições de cada revisão e, para cada capítulo revisto, o veredito e
as correções aplicadas (itens `R-joNN-01`…, com o antes, o depois e o motivo).
O tradutor lê este caderno e não o altera (`INSTRUCOES-TRADUTOR.md`, seção 2).

## Plano dos lotes

Proposto na tarefa 2-02 (27/12/2026), na ordem do calendário, como o
responsável aprovou com o piloto: cada lote traz os capítulos que o site lê
primeiro, a partir do Natal de 2026. O «primeiro dia» é o primeiro dia de
28/12/2026 em diante cujo Evangelho, nas leituras que o site mostra para o dia
(índice das leituras, `dados/leituras/indice.json`, e o calendário do site), é
desse capítulo; os «dias» contam os dias de 25/12/2026 a 31/12/2027. As
palavras são as do latim de trabalho (sem o cabeçalho e sem as linhas `@`).
Cada lote depende da autorização do responsável.

| Ciclo | Capítulos | Palavras latinas | Primeiro dia (dias no período) | Observação |
|---|---|---|---|---|
| 1 | jo01 (seções 5 a 27) | cerca de 19.700 | jo01: 31/12/2026 (8) | lote de calibragem: o primeiro do tradutor em João; Jo 1 é lido em 31/12, 2/1 e 17/1 |
| 2 | jo03, jo02, jo09 | cerca de 20.300 | jo03: 9/1/2027 (6); jo02: 28/2 (3); jo09: 7/3 (1) | |
| 3 | jo04, jo05 | cerca de 22.100 | jo04: 8/3 (1); jo05: 9/3 (3) | Quaresma, 4ª semana |
| 4 | jo07, jo12 | cerca de 15.000 | jo07: 12/3 (3); jo12: 14/3 (5) | jo12 também no Domingo de Ramos (B) e na Semana Santa |
| 5 | jo08, jo11 | cerca de 21.100 | jo08: 15/3 (4); jo11: 20/3 (1) | Quaresma, 5ª semana |
| 6 | jo13, jo18, jo19 | cerca de 22.700 | jo13: 23/3 (3); jo18 e jo19: 26/3 (2 cada) | Semana Santa (a Paixão de Sexta-feira Santa é Jo 18–19) |
| 7 | jo20, jo21, jo06 | cerca de 24.600 | jo20: 28/3 (7); jo21: 2/4 (3); jo06: 9/4 (12) | Páscoa e Tempo Pascal |
| 8 | jo10, jo14, jo15 | cerca de 21.800 | jo10: 18/4 (3); jo14: 23/4 (5); jo15: 25/4 (7) | Tempo Pascal |
| 9 | jo16, jo17 | cerca de 14.700 | jo16: 4/5 (6); jo17: 11/5 (3) | Tempo Pascal; último lote |

São cerca de 182.000 palavras latinas nos nove ciclos, mais as 3.700 do piloto
(jo00 e jo01, seções 1 a 4). O capítulo 1 é o maior de João; o ciclo 1 é só
ele.

## Lições herdadas de Marcos (valem desde o ciclo 1)

Todas as seções «Lições» de `../marcos/oficina/revisao.md`, do piloto ao fecho
da Etapa 2, valem para João: o tradutor as lê antes do ciclo 1
(`INSTRUCOES-TRADUTOR.md`, seção 4). As que mais pesaram nas revisões de Marcos:

1. **Construção antes de vocabulário.** Quem faz e quem recebe, com que palavra
   concorda cada particípio e adjetivo, a que antecedente volta cada relativo,
   onde acaba a frase (Marcos, ciclo 3, lição 1; ciclo 4, lições 1 e 2; ciclo
   5, lições 1 e 2).
2. **A testemunha citada tem de ser a que a busca mostra**, e o que não foi
   achado diz-se «não achado» (mc02, lição 8; ciclo 3, lição 2).
3. **Forma impossível não se traduz ao pé da letra**: pergunta na parte G, com o
   que cada testemunha traz; os dois OCR leem a mesma imagem (ciclo 2, lições 1
   e 2).
4. **Precedentes antes de escolher**: `grep` em `portugues/` (de João e de
   Marcos) e nas tabelas de `TRADUCAO.md` (ciclo 4, lição 4; ciclo 5, lição 4).
5. **Ligações e trechos curtos palavra por palavra** (ciclo 4, lição 3).
6. **O glossário se confere palavra latina por palavra latina**, e a vírgula da
   fórmula fixa também é a fórmula (fecho, lições 1 e 2).
7. **Rótulo do bloco copiado da ferramenta** (mc02, lição 9; ciclo 2, lição 10;
   ciclo 3, lição 9).

## Lições do piloto de João (valem desde o ciclo 1)

1. **O lema manda, também no verbo.** «erat» de Jo 1,1-2 é «era» nas quatro
   frases, porque os trechos comentam o próprio verbo (`TRADUCAO.md`, «O verbo
   do prólogo», e a nota de tradução). Antes de fixar um versículo, leia os
   trechos que o comentam (lição 2 do piloto de Marcos).
2. **Verbo, verbo e palavras.** «Verbo» para Cristo, com a caixa de Parma;
   «verbo» na analogia do verbo humano e na gramática; «palavras» para «verba».
   Onde Parma imprime «verbum» com minúscula ao falar de Cristo, ainda numa
   citação do lema, a tradução guarda a minúscula e registra a dúvida
   (`TRADUCAO.md`, «Verbum e verbum em João»).
3. **O latim de João foi revisto na imagem, e mesmo assim tem erros de Parma
   novos.** O piloto achou «similitudinem» por «similitudinum» (jo01, seção 1),
   que a tabela D5 não tinha: o genitivo plural é o que a frase pede («in illo
   autem genere similitudinum»), como no mesmo trecho, poucas linhas antes («in
   uno genere similitudinum»). Uma palavra que quebra a construção é pergunta na
   parte G, mesmo que pareça certa (Marcos, ciclo 1, lição 4).
4. **Ponto de Parma no meio da frase.** Quando a frase continua com minúscula
   depois do ponto («narrantem. dicta», jo00), a tradução põe a vírgula e
   registra a dúvida. Não é erro D5.
5. **Sinais de fonte dentro do trecho** («Ex Gestis Concilii ephesini.», «(Cap.
   6).») traduzem-se no lugar, com as formas das indicações; o trecho não se
   divide.
6. **Palavras nomeadas como palavras** ficam sem aspas, como em Parma, e o artigo
   as faz nomes em português («o era com o fez»).

## Lições do ciclo 1 de João (valem desde o ciclo 2)

Da revisão de jo01, seções 5 a 27 (29/12/2026; revisão completa abaixo):

- Ligar cada relativo e cada ablativo ao seu termo antes de traduzir a frase: «ea … condescensione» é ablativo, «eam» retoma a voz, «quod … Verbo» é o Verbo que nos criou, «dantis» é genitivo. Quando a frase portuguesa fica obscura, o erro costuma estar aí.
- Seguir as regras e os precedentes de Marcos, que valem para João: a vírgula de Parma antes das palavras citadas fica; «Quia» que abre a fala é «Que» («e confessou, Que eu não sou o Cristo»); «quia» depois de «testimonium perhibui» é «de que»; «vir» é «varão» (também no Evangelho), «marido» só para o esposo; «conservus» é «conservo»; «in nov. exempl.» é «nos exemplares novos»; «al.» fica como a edição o dá.
- Não inverter o alcance de uma negação («nequaquam … suspicantur»: suspeitam que nem os anjos veem a Deus de modo algum) nem o de «só» («solum Christum»: só Cristo).
- Conferir número e pessoa: «sequentibus» é plural; «intelligas» é «entendas»; «crederent» de oração consecutiva é «acreditariam».
- «intantum … inquantum» é «nessa medida … na medida em que»; «scilicet» não entra no meio de uma oração relativa («Aquele, a saber, a quem estava desposada»).
- Antes de ler uma forma estranha como erro, procurar a grafia medieval: «dieta» é «diaeta», o regime de vida.
- Quando o latim traz um sinal solto ou uma aspa sem par, perguntar (como se fez) e não corrigir; o revisor confere na imagem. Neste ciclo 14 desses casos eram falhas do OCR, e as aspas soltas, quase sempre, uma aspa de abertura perdida ou uma letra quebrada.

## Próxima tarefa

**Ciclo 2 (jo03, jo02, jo09): autorizado pelo responsável em 29/12/2026.** O
ciclo 1 (jo01, seções 5 a 27) foi entregue em 28/12/2026, revisto e fechado pelo
revisor em 29/12/2026 (revisão abaixo) e aprovado pelo responsável no mesmo dia:
jo01 inteiro está em `portugues/jo01.txt`. O tradutor:

1. lê as lições acima, as de Marcos, as do piloto e as do ciclo 1, e a revisão
   do ciclo 1 (abaixo), com as respostas às suas perguntas;
2. traduz os capítulos na ordem do plano, jo03, jo02 e jo09, um por vez e
   completo, cada um do zero: rascunho em `oficina/rascunhos/joNN.txt`,
   especificação em `oficina/especificacoes/joNN.json` e seção `## joNN` no
   diário de trabalho, com as partes A a H (`INSTRUCOES-TRADUTOR.md`, seções
   5, 7, 8 e 11);
3. faz commits intermediários `@parcial` a cada três ou quatro seções e, ao fim
   de cada capítulo, o commit do capítulo;
4. entrega o lote com `medir-rascunho`, `verificar-espec` e `verificar-diario`
   em 0 e os testes em `fail 0`, com o commit «Catena João 2-03 (oficina):
   lote jo03, jo02 e jo09 entregue para revisão (ciclo 2)», e para.

## Revisões

### Revisão do ciclo 1, jo01 (seções 5 a 27) — 2026-12-29

**Entrega.** O tradutor entregou as seções 5 a 27 de jo01 em 28/12/2026, com seis commits parciais (d6dee48, 4f1a99d, a94ac97, d981e14, 387076f, 164e9d0) e o commit de entrega (c97d318), e parou como mandam as instruções. Só arquivos da oficina mudaram (rascunho, especificação e diário de trabalho). As seções 1 a 4 do piloto ficaram intactas; só mudaram as linhas `@traducao` e `@parcial`.

**Verificações.** Na entrega, `medir-rascunho`: 328 blocos, 0 erros, 5 avisos (secao 3 trecho 6, do piloto; secao 7 trecho 2; secao 18 trecho 10; secao 24 trecho 9; secao 26 trecho 2), todos examinados na especificação. `verificar-espec`: 0 problemas; `verificar-diario`: 0 citações fora dos textos; testes: 916 aprovados e 1 reprovado, o do piloto, que exigia `@parcial` (jo01-G-127; o revisor o mudou para conferir o hash das seções 1 a 4). A seção H do diário de trabalho dá 187 dúvidas, 21 erros de Parma e 4 exames: são os das seções 5 a 27; a especificação, com o piloto, tem 217, 24 e 5. Os números batem.

**Leitura.** As seções 5 a 27 lidas ao lado do latim, bloco a bloco; as leituras duvidosas conferidas na imagem de Parma (archive.org, p. 258 e 262 a 283), ampliada três vezes. A tradução é completa e fiel na maior parte; o tradutor registrou cada escolha, perguntou as formas suspeitas com o que cada testemunha traz (127 perguntas) e não acrescentou palavra onde o latim falhava. Os erros que ficaram são sobretudo de construção: relativos e ablativos mal ligados («ea … condescensione», «quod … Verbo», «eam» que retoma a voz, «dantis» genitivo); o alcance de uma negação invertido («nequaquam … suspicantur»); singular e plural («sequentibus»); «intantum» («nessa medida»); objetos trocados («originale et singulorum superaddita», «virtutem … et desiderium»); o «scilicet» posto dentro da oração relativa; e regras e precedentes de Marcos não seguidos: a vírgula de Parma antes da fala, «Quia» que abre a fala como «Que», «vir» como «varão», «conservo», «nos exemplares novos». Uma forma suspeita foi mal resolvida: «dieta», que Parma imprime e é o regime de vida, foi lida «dicta».

**Veredito: APROVADO PARA FECHAMENTO**, com 121 correções aplicadas pelo revisor (`aplicar-revisao`: `R-jo01-01` a `R-jo01-121`) e as notas de 10 dúvidas completadas com a correção do latim. jo01 fechado pelo revisor: `portugues/jo01.txt` (o capítulo inteiro, seções 1 a 27), conferência registrada em `revisao-traducao/jo01.json` (328 blocos, 0 erros, 5 avisos examinados), entrada no diário oficial (`DIARIO-DA-TRADUCAO.md`). Depois das correções, `verificar-diario` acusa 66 citações do diário do tradutor que já não estão no texto: é o esperado (o diário do tradutor registra o que foi entregue; o diário oficial, o que ficou).

**Correções do latim de trabalho (regra D6).** 14 decisões de leitura em `revisao/decisoes.tsv`, cada uma vista na imagem ampliada três vezes e listada no diário oficial com a página: a aspa de abertura perdida pelo OCR («Initio», «factus»); aspas e sinais que Parma não imprime («non «esse», «possunt?.», «tamen.», «in» aqua», «meam:».», «A.», «ei?», «quod;»); letras e caixa («Ft», «itt», «joannis», «Videtur»). Nenhuma palavra reposta e nenhum erro de impressão novo. O latim foi gerado de novo (`colacao_joao.py gerar`: 10.703 decisões, 0 dúvidas pendentes), e a diferença de palavras com o anterior são exatamente as 14.

**Tabelas de João.** As formas de indicação novas que o tradutor fixou e o revisor confirmou foram postas na tabela de `TRADUCAO.md` («Indicações das fontes de João»), e os termos fixados neste ciclo, no glossário de João (vir, conservus, dieta, documentum, innatus, Dei genitrix, zelotype e os nomes de lugar e de pessoa).

**Perguntas do tradutor (G).**

- jo01-G-01: aceita: a decisão da Etapa 1 fica. («comprehendit»).
- jo01-G-02: aceita.
- jo01-G-03: aceita.
- jo01-G-04: (a) corrigida: a imagem de Parma mostra «« Initio», com a aspa de abertura (p. 262, ampliada três vezes); o latim foi corrigido (D6), e a tradução abre a aspa (R-jo01-02). (b) e (c) aceitas.
- jo01-G-05: aceita.
- jo01-G-06: (a) aceita; (b) corrigida: «reddidit» é «restituiu»: «Restituiu o autor» (R-jo01-03). «não nascido» entra no glossário de João.
- jo01-G-07: aceita.
- jo01-G-08: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-09: corrigida: «prava» é predicativo de «non entia»: «o Apóstolo chama não entes às coisas perversas» (R-jo01-04).
- jo01-G-10: corrigida: a imagem de Parma mostra «non esse» (p. 263, ampliada três vezes); o latim foi corrigido (D6); o «e» quebrado na impressão tinha sido lido como aspa. A aspa sai da tradução (R-jo01-117).
- jo01-G-11: aceita.
- jo01-G-12: aceita: é a forma da tabela de Marcos. («aliq. ante finem» → «um tanto antes do fim»)
- jo01-G-13: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-14: aceita.
- jo01-G-15: aceita: é a forma da tabela de Marcos.
- jo01-G-16: aceita.
- jo01-G-17: aceita.
- jo01-G-18: aceita; no mesmo trecho, «compreendeu» e «excetuou», no tempo de «excepit» (R-jo01-08, R-jo01-09).
- jo01-G-19: aceita: é a regra de Marcos («super X» → «sobre: X»).
- jo01-G-20: aceita.
- jo01-G-21: aceita.
- jo01-G-22: aceita.
- jo01-G-23: aceita.
- jo01-G-24: aceita.
- jo01-G-25: aceita.
- jo01-G-26: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-27: aceita.
- jo01-G-28: aceita: o número fica como a edição o dá (regra de Marcos).
- jo01-G-29: aceita.
- jo01-G-30: corrigida: «não é indicativo do processo para o ser» (R-jo01-18); no mesmo trecho, R-jo01-16, R-jo01-17.
- jo01-G-31: aceita.
- jo01-G-32: aceita.
- jo01-G-33: aceita.
- jo01-G-34: aceita.
- jo01-G-35: corrigida: o objeto de «illuminabat» é aquele por quem queria ser mostrado: «Ele mesmo, pois, iluminava aquele por quem» (R-jo01-19); na mesma frase, «não precisaria ser iluminado» (R-jo01-20).
- jo01-G-36: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-37: aceita: a imagem de Parma mostra «quod il-», sem sinal (p. 267, ampliada três vezes); o latim foi corrigido (D6); a tradução fica.
- jo01-G-38: aceita: a vírgula final é a do latim de trabalho, e a tradução não completa a frase.
- jo01-G-39: corrigida: «se cessasse de proferir o seu Verbo» (R-jo01-21); no mesmo trecho, «a totalidade das coisas» e «não se afasta de coisa alguma» (R-jo01-22, R-jo01-23).
- jo01-G-40: aceita.
- jo01-G-41: aceita.
- jo01-G-42: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-43: corrigida: «vir» é «varão», regra do glossário de Marcos, também no Evangelho («nem da vontade do varão»), e em todo o capítulo (R-jo01-43, R-jo01-45, R-jo01-46, R-jo01-47, R-jo01-44, R-jo01-50, R-jo01-71, R-jo01-78, R-jo01-79, R-jo01-80, R-jo01-81, R-jo01-109); «marido» fica só para o esposo («super virum», «pro marito»).
- jo01-G-44: aceita.
- jo01-G-45: corrigida: «ea … condescensione» é ablativo, e «hoc» é o objeto de «operatus est» (R-jo01-26).
- jo01-G-46: aceita.
- jo01-G-47: aceita.
- jo01-G-48: corrigida: «hoc quidem … illud vero»: «isto, de fato, é de Deus, a saber, dar a graça; aquilo, porém, é do homem» (R-jo01-42).
- jo01-G-49: aceita: a imagem de Parma mostra «possunt ?», sem ponto (p. 268, ampliada três vezes); o latim foi corrigido (D6).
- jo01-G-50: aceita.
- jo01-G-51: aceita; no mesmo trecho, «eam» retoma a voz: «assumindo-a, na qual» (R-jo01-30).
- jo01-G-52: aceita: é a regra de Marcos (a indicação como a edição a dá).
- jo01-G-53: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md). As referências ficam como a edição as dá.
- jo01-G-54: corrigida: «quo ad unionem» vai com «collatae»: «as naturezas reunidas para a união» (R-jo01-32).
- jo01-G-55: (a) aceita: é a forma da tabela de Marcos. (b) corrigida: «a causa da origem humana, mais que o mistério», sujeito de «animaverit» (R-jo01-33). (c) aceita.
- jo01-G-56: aceita; a forma entra no glossário de João (TRADUCAO.md).
- jo01-G-57: aceita.
- jo01-G-58: corrigida a forma: «nos exemplares novos», como na tabela de Marcos (R-jo01-118); o resto entra na tabela de João.
- jo01-G-59: aceita.
- jo01-G-60: aceita.
- jo01-G-61: aceita: a decisão da Etapa 1 fica. No mesmo trecho, «por gratidão», «tomada de antemão» e «aceitável» (R-jo01-34, R-jo01-35, R-jo01-48, R-jo01-49).
- jo01-G-62: aceita.
- jo01-G-63: aceita.
- jo01-G-64: (a) aceita: a imagem de Parma mostra «Joannis» (p. 271, ampliada três vezes); o latim foi corrigido (D6); a tradução fica. (b) corrigida: «fore» vale «esse», e o sujeito é o do Evangelho: «conjecturo que é primeiro que eu» (R-jo01-36). (c) aceita.
- jo01-G-65: corrigida: o primeiro «huic» retoma a Lei, que na frase portuguesa é a mais distante: «e àquela acrescenta: Foi dada» (R-jo01-51).
- jo01-G-66: aceita.
- jo01-G-67: aceita.
- jo01-G-68: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-69: corrigida: «nos exemplares novos» (R-jo01-119) e «cap. 38 al. 28», com «al.» como a edição o dá (R-jo01-120), formas de Marcos.
- jo01-G-70: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-71: aceita.
- jo01-G-72: aceita.
- jo01-G-73: aceita.
- jo01-G-74: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-75: aceita.
- jo01-G-76: aceita: a imagem de Parma mostra «Et», com o braço de baixo do «E» apagado (p. 258, ampliada três vezes); o latim foi corrigido (D6). No mesmo Evangelho, a vírgula de Parma antes da fala fica, e «Quia» que abre a fala é «Que» (R-jo01-53, R-jo01-52, R-jo01-56, R-jo01-58).
- jo01-G-77: aceita.
- jo01-G-78: (a) corrigida: Parma imprime «dieta» (vista na imagem), grafia de «diaeta», o regime de vida; não é «dicta»: «dieta comum» (R-jo01-57). (b), (c) e (d) aceitas.
- jo01-G-79: aceita: a imagem de Parma mostra só uma mancha à meia altura da linha depois de «nec tamen», não um ponto (p. 274, ampliada três vezes); o latim foi corrigido (D6); a tradução não muda.
- jo01-G-80: (a) e (c) aceitas; (b) corrigida: a imagem de Parma mostra a aspa de abertura no começo da linha («« factus est timor») (p. 274, ampliada três vezes); o latim foi corrigido (D6), e a tradução abre a aspa no mesmo lugar (R-jo01-62). No mesmo trecho, «não tratava de se» e «tendo surgido» (R-jo01-61, R-jo01-63).
- jo01-G-81: corrigida: «verbo» é o instrumento: «destruindo com a palavra as suspeitas que não eram» (R-jo01-65); nada acrescentado.
- jo01-G-82: aceita: a imagem de Parma mostra «ut» em itálico (p. 275, ampliada três vezes); o latim foi corrigido (D6); a tradução já lia «para que».
- jo01-G-83: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-84: aceita.
- jo01-G-85: corrigida: «praedicamenta» são as pregações: «com as pregações da vida» (R-jo01-66).
- jo01-G-86: aceita.
- jo01-G-87: aceita.
- jo01-G-88: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-89: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-90: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-91: (a) corrigida: «pridem» é «antes» (a visitação é anterior) (R-jo01-72); (b) aceita: o número fica como a edição o dá.
- jo01-G-92: (a) aceita: é a forma da tabela de Marcos. (b) aceita, sem acrescentar o verbo; no mesmo trecho, «nestas coisas que foram, a saber, antes» e «o que foi dito antes» (R-jo01-74, R-jo01-75). (c) aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-93: aceita.
- jo01-G-94: (a) aceita; (b) aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-95: corrigida: «originale et singulorum superaddita» são os dois objetos de «dimittit»: «o qual pecado original, de fato, e os acrescentados por cada um, Cristo perdoa» (R-jo01-77); nada acrescentado.
- jo01-G-96: aceita.
- jo01-G-97: (a) aceita: a decisão da Etapa 1 (D5) fica. (b) corrigida: a imagem de Parma mostra «in aqua», sem aspa (p. 278, ampliada três vezes); o latim foi corrigido (D6), e a aspa sai da tradução (R-jo01-82).
- jo01-G-98: corrigida: «conservo», como em secao 16 trecho 2 («conservos») (R-jo01-83); a palavra entra no glossário de João.
- jo01-G-99: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-100: aceita: o genitivo com «indigere» está certo; a tradução fica.
- jo01-G-101: corrigida: «invenis» é «encontras» (R-jo01-90); «achas» se leria «pensas». No mesmo trecho, «e não quis que o servo pusesse a esperança no servo» (R-jo01-91).
- jo01-G-102: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-103: aceita.
- jo01-G-104: aceita.
- jo01-G-105: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-106: aceita.
- jo01-G-107: aceita.
- jo01-G-108: aceita.
- jo01-G-109: aceita.
- jo01-G-110: aceita: Parma não imprime a aspa de abertura (vista na imagem); a tradução fica com a de fecho só, no mesmo lugar.
- jo01-G-111: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-112: aceita; a forma entra no glossário de João (TRADUCAO.md).
- jo01-G-113: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-114: aceita; a forma entra na tabela das indicações de João (TRADUCAO.md).
- jo01-G-115: aceita.
- jo01-G-116: corrigida: a imagem de Parma mostra «meam: » sed», sem ponto (p. 282, ampliada três vezes); o latim foi corrigido (D6), e a vírgula sai da tradução (R-jo01-102). No mesmo trecho, «quando se menciona» (R-jo01-101).
- jo01-G-117: aceita: a imagem de Parma mostra «A Nazareth», sem ponto (p. 258, ampliada três vezes); o latim foi corrigido (D6); a tradução fica. No Evangelho da seção, «encontramos Jesus», sem sinal, como Parma (R-jo01-103).
- jo01-G-118: aceita.
- jo01-G-119: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-120: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-121: corrigida: «forte» em pergunta retórica é «acaso»: «Acaso não tinha pecado? Acaso não lhe era necessário o médico?» (R-jo01-110).
- jo01-G-122: corrigida: a imagem de Parma mostra «ei Nathanael:», sem interrogação (p. 283, ampliada três vezes); o latim foi corrigido (D6), e o sinal sai da tradução (R-jo01-111).
- jo01-G-123: aceita: a decisão da Etapa 1 (D5) fica.
- jo01-G-124: aceita: «al.» como a edição o dá, com o ponto de abreviatura (regra de Marcos).
- jo01-G-125: (a) corrigida: «e está aqui, no alto em si, embaixo nos seus» (R-jo01-116); (b) e (c) aceitas.
- jo01-G-126: aceita; os nomes entram no glossário de João (TRADUCAO.md).
- jo01-G-127: aceita: o teste do piloto foi mudado pelo revisor: confere o hash das seções 1 a 4, e o capítulo inteiro tem a sua conferência.

**Lições.** Na seção «Lições do ciclo 1 de João (valem desde o ciclo 2)», acima.
