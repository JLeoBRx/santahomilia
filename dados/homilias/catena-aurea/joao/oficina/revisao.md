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

## Próxima tarefa

**Ciclo 1 (jo01, seções 5 a 27): aguarda a autorização do responsável.** Quando
autorizado, o tradutor:

1. lê os documentos da seção 4 de `INSTRUCOES-TRADUTOR.md`, inclusive as lições
   de Marcos e as do piloto de João, acima;
2. continua `oficina/rascunhos/jo01.txt` a partir da seção 5 (Jo 1,3), sem
   mudar as seções 1 a 4, com commits intermediários `@parcial` a cada três ou
   quatro seções;
3. acrescenta as suas dúvidas e os erros de Parma das seções 5 a 27 a
   `oficina/especificacoes/jo01.json`, sem tirar os do piloto;
4. escreve `## jo01 — capítulo 1, seções 5 a 27 (ciclo 1)` no seu diário, com as
   partes A a H;
5. entrega com `medir-rascunho`, `verificar-espec` e `verificar-diario` em 0 e os
   testes em `fail 0`, e para.

## Revisões
