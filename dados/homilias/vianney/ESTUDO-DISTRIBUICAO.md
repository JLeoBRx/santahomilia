# Estudo da distribuição dos sermões de São João Maria Vianney no calendário (Etapa 3, tarefa 3-01)

> Gerado por `ferramentas/homilias/vianney/estudo_distribuicao.mjs` a partir de `dados/homilias/vianney/estudo-distribuicao.json`. Não edite à mão.

**Situação:** estudo concluído; decisões P1 a P10 tomadas pelo responsável («Aprovo simm» (responsável, 2026-12-23), em resposta à pergunta «Aprova as recomendações de P1 a P10?», depois do relatório do estudo (3-01).). Nada aplicado ao site: a aplicação, com prévia e aprovação antes do merge, depende de nova autorização.

## Critério do responsável

> Pela ocasião para a qual o sermão foi pregado, registrada na edição: «qual homilia Vianney trazia para aquele dia. E achar a correspondência.» O sermão vai para a celebração do seu título, mesmo que trate de outro assunto: «este era Dia de Santo Estevão, mas ele falava de Maria, mas aqui está registrado que foi pregado em dia de Santo Estevão, então vai para Santo Estevão.» Nenhuma correspondência só pelo assunto: «Ir só pelo contexto: fala de Pecado, então vamos colocar aqui .. não faremos.»

Ficou para estudar: a correspondência atual dos dias que não existem mais com as mesmas leituras (domingos depois da Epifania e de Pentecostes, Septuagésima, Sexagésima, festas suprimidas ou mudadas) e o lugar dos sermões sem ocasião (sacramentos, inéditos).

Autorização: «Iniciar estudo Etapa 3» (responsável, 2026-12-23), em resposta à pergunta «Autoriza começar pelo estudo da distribuição no calendário (Etapa 3)?».

## Fontes

- **Ocasião:** título de cada sermão na edição de 1883 (catalogo.json, «cabecalho»); nos inéditos, o da edição de 1893 («cabecalho_1893»).
- **Evangelho dos domingos antigos:** Missale Romanum, edição de 1962; archive.org, identificador «missale-romanum-1962», texto OCR (Missale Romanum 1962_djvu.txt). Lê-se o Evangelho de cada domingo («Sequentia sancti Evangelii…») e a referência impressa ao lado; como o OCR troca algarismos, o início e o fim de cada Evangelho foram conferidos com o texto da Vulgata Clementina, versículo a versículo.
- **Vulgata:** Vulgata Clementina; texto do Clementine Text Project, na tabela vul.tsv do repositório público theunpleasantowl/vul-complete (GitHub).
- **Calendário de hoje:** dados/calendario/santoral.json e js/liturgical-calendar.js (calendário do Brasil, o do site).
- **Leituras de hoje:** dados/leituras/indice.json (seção «Evangelho» de cada dia).
- **Correspondência pela leitura:** os mesmos de São Gregório e de Santo Antônio (D1 de Santo Antônio, dados/homilias/antonio/distribuicao.json): (a) ao menos 90% do Evangelho antigo é lido no dia; ou (b) ao menos 90% do Evangelho do dia está no antigo, e ele tem ao menos 5 versículos ou cobre ao menos metade do antigo.

**Limites.**

- O uso litúrgico da diocese de Belley, onde fica Ars, no tempo de Vianney não foi conferido: os Evangelhos são os do Missal Romano, conferidos no de 1962 e em duas edições do século XIX (1835 e 1853, seção «Conferência num missal do século XIX»). A seção «Epígrafe e Evangelho do dia» mostra em quantos sermões a epígrafe está dentro desse Evangelho, o que o confirma naqueles domingos; quando a epígrafe é de outro texto, isso não o contradiz.
- Os números de versículo das leituras de hoje são os do lecionário do site; os da Vulgata podem diferir em poucos lugares; nos 37 Evangelhos deste estudo, a contagem foi feita com ferramentas/homilias/referencias.mjs, como para São Gregório e Santo Antônio.

## Resumo

| Classe | O que é | Sermões | Decisão |
|---|---|---|---|
| A | A mesma celebração existe hoje | 16 (v05, v06, v08, v14, v21, v22, v28, v29, v65, v67, v68, v70, v71, v72, v73, v74) | — (vai para a celebração) |
| B | Domingo do Advento ou da Quaresma que existe hoje com o mesmo nome | 9 (v01, v02, v03, v04, v15, v16, v17, v18, v19) | P1 |
| B2 | O mesmo domingo existe hoje com outro nome ou número | 5 (v20, v23, v24, v25, v26) | P2 |
| C | Domingo que não existe mais | 39 (v09, v10, v11, v12, v13, v30, v31, v32, v33, v34, v35, v36, v37, v38, v39, v40, v41, v42, v43, v44, v45, v46, v47, v48, v49, v50, v51, v52, v53, v54, v55, v56, v57, v58, v59, v60, v61, v62, v63) | P3 |
| D | Festa mudada, suprimida ou sem data fixa | 7 (v07, v27, v64, v66, v69, v75, v76) | P4 a P9 |
| E | Sem ocasião no título | 9 (v77, v78, v79, v80, v81, v82, v83, v84, v85) | P10 |
| | **Total** | **85** | |

## Classe A — a mesma celebração existe hoje

Sem decisão: o sermão vai para a celebração do seu título.

| Sermão | Título | Celebração no calendário do site |
|---|---|---|
| v05 | PARA O DIA DE NATAL — Sobre o Mistério | Natal do Senhor (`natal`) |
| v06 | PARA O DIA DE NATAL — (Segundo Sermão) — Sobre o Mistério | Natal do Senhor (`natal`) |
| v08 | EPIFANIA | Epifania do Senhor (`epifania`) |
| v14 | QUARTA-FEIRA DE CINZAS — Sobre a Penitência | Quarta-feira de Cinzas (`cinzas`) |
| v21 | QUINTA-FEIRA SANTA | Quinta-feira Santa — Ceia do Senhor (`ceiadosenhor`) |
| v22 | SEXTA-FEIRA SANTA — O pecado renova a paixão de Jesus Cristo | Sexta-feira da Paixão do Senhor (`paixaodosenhor`) |
| v28 | PARA O DIA DA ASCENSÃO | Ascensão do Senhor (`ascensaodosenhor`) |
| v29 | CORPUS CHRISTI | Santíssimo Corpo e Sangue de Cristo (`corpuschristi`) |
| v65 | 24 DE JUNHO — FESTA DE SÃO JOÃO BATISTA | Nascimento de São João Batista (24/06) (`saojoao`) |
| v67 | 15 DE AGOSTO — FESTA DA ASSUNÇÃO DA SANTA VIRGEM — Sobre as grandezas de Maria | Assunção da Bem-aventurada Virgem Maria (15/08) (`assuncao`) |
| v68 | 8 DE SETEMBRO — FESTA DA NATIVIDADE DA SANTA VIRGEM | Natividade da Bem-aventurada Virgem Maria (08/09) (`natividade`) |
| v70 | 2 DE OUTUBRO — FESTA DOS SANTOS ANJOS DA GUARDA | Santos Anjos da Guarda (02/10) (`anjos`) |
| v71 | 1º DE NOVEMBRO — FESTA DE TODOS OS SANTOS — Sobre a Santidade | Todos os Santos (01/11) (`todosossantos`) |
| v72 | SEGUNDO SERMÃO — PARA A — FESTA DE TODOS OS SANTOS — Sobre o culto dos Santos e das santas Imagens | Todos os Santos (01/11) (`todosossantos`) |
| v73 | 2 DE NOVEMBRO — COMEMORAÇÃO DOS MORTOS | Comemoração de Todos os Fiéis Defuntos (02/11) (`fieisdefuntos`) |
| v74 | OUTRO SERMÃO — PARA O DIA DOS MORTOS | Comemoração de Todos os Fiéis Defuntos (02/11) (`fieisdefuntos`) |

## Classe B — domingos do Advento e da Quaresma que existem hoje com o mesmo nome

Decisão P1. A coluna «Pela leitura» mostra os anos em que o Evangelho de hoje desse domingo é o do Missal antigo (opção b) e os outros dias que o leem.

| Sermão | Título | Dia antigo e Evangelho | Domingo de hoje (opção a) | Pela leitura: anos desse domingo | Outros dias que leem o Evangelho |
|---|---|---|---|---|---|
| v01 | PRIMEIRO DOMINGO DO ADVENTO — Sobre o Juízo final | 1º domingo do Advento: Lc 21,25-33 | `ADV-1-domingo` (anos A, B e C) | nenhum | Sexta-feira da 34ª semana do Tempo Comum, Ano I; Sexta-feira da 34ª semana do Tempo Comum, Ano II |
| v02 | PRIMEIRO DOMINGO DO ADVENTO — (Segundo Sermão) — Sobre as verdades eternas | 1º domingo do Advento: Lc 21,25-33 | `ADV-1-domingo` (anos A, B e C) | nenhum | Sexta-feira da 34ª semana do Tempo Comum, Ano I; Sexta-feira da 34ª semana do Tempo Comum, Ano II |
| v03 | SEGUNDO DOMINGO DO ADVENTO — Sobre o respeito humano | 2º domingo do Advento: Mt 11,2-10 | `ADV-2-domingo` (anos A, B e C) | nenhum | 3º Domingo do Advento, Ano A |
| v04 | QUARTO DOMINGO DO ADVENTO — Sobre a Satisfação | 4º domingo do Advento: Lc 3,1-6 | `ADV-4-domingo` (anos A, B e C) | nenhum | 2º Domingo do Advento, Ano C |
| v15 | PRIMEIRO DOMINGO DA QUARESMA — Sobre as Tentações | 1º domingo da Quaresma: Mt 4,1-11 | `QUA-1-domingo` (anos A, B e C) | Ano A | — |
| v16 | PRIMEIRO DOMINGO DA QUARESMA — Sobre as Indulgências | 1º domingo da Quaresma: Mt 4,1-11 | `QUA-1-domingo` (anos A, B e C) | Ano A | — |
| v17 | SEGUNDO DOMINGO DA QUARESMA — Sobre a esmola | 2º domingo da Quaresma: Mt 17,1-9 | `QUA-2-domingo` (anos A, B e C) | Ano A | Transfiguração do Senhor (06/08); Transfiguração do Senhor (06/08), quando cai em domingo, Ano A |
| v18 | QUARTO DOMINGO DA QUARESMA — Sobre a morte do pecador — (Inacabado) | 4º domingo da Quaresma: Jo 6,1-15 | `QUA-4-domingo` (anos A, B e C) | nenhum | Sexta-feira da 2ª semana da Páscoa; 17º Domingo do Tempo Comum, Ano B |
| v19 | QUARTO DOMINGO DA QUARESMA — Adiamento da Conversão | 4º domingo da Quaresma: Jo 6,1-15 | `QUA-4-domingo` (anos A, B e C) | nenhum | Sexta-feira da 2ª semana da Páscoa; 17º Domingo do Tempo Comum, Ano B |

## Classe B2 — o mesmo domingo existe hoje com outro nome ou número

Decisão P2. A coluna «Pela leitura» mostra os anos em que o Evangelho de hoje desse domingo é o do Missal antigo (opção b) e os outros dias que o leem.

| Sermão | Título | Dia antigo e Evangelho | Domingo de hoje (opção a) | Pela leitura: anos desse domingo | Outros dias que leem o Evangelho |
|---|---|---|---|---|---|
| v20 | DOMINGO DA PAIXÃO — Sobre a Contrição | domingo da Paixão (1º da Paixão): Jo 8,46-59 | `QUA-5-domingo` (anos A, B e C) | nenhum | Quinta-feira da 5ª semana da Quaresma |
| v23 | DOMINGO DE QUASÍMODO — Sobre a Confissão pascal | domingo de Quasímodo (in Albis): Jo 20,19-31 | `divinamisericordia` (anos A, B e C) | Ano A, Ano B, Ano C | Pentecostes; São Tomé, Apóstolo (03/07) |
| v24 | SEGUNDO DOMINGO DEPOIS DA PÁSCOA — Sobre a Perseverança | 2º domingo depois da Páscoa: Jo 10,11-16 | `PAS-3-domingo` (anos A, B e C) | nenhum | 4º Domingo da Páscoa, Ano B; Segunda-feira da 4ª semana da Páscoa |
| v25 | TERCEIRO DOMINGO DEPOIS DA PÁSCOA — Sobre as Aflições | 3º domingo depois da Páscoa: Jo 16,16-22 | `PAS-4-domingo` (anos A, B e C) | nenhum | Quinta-feira da 6ª semana da Páscoa |
| v26 | QUINTO DOMINGO DEPOIS DA PÁSCOA — Sobre a Oração | 5º domingo depois da Páscoa: Jo 16,23-30 | `PAS-6-domingo` (anos A, B e C) | nenhum | Sábado da 6ª semana da Páscoa |

## Classe C — domingos que não existem mais

Decisão P3. 39 sermões de 26 domingos antigos; todos têm ao menos um dia de hoje que lê o mesmo Evangelho.

- Opção (a), todos os dias: 100 ligações (sermão × dia).
- Opção (b), só domingos quando houver: 53 ligações; 11 domingos antigos só têm dia de semana (3º domingo depois da Epifania; 4º domingo depois da Epifania; domingo da Sexagésima; 2º domingo depois de Pentecostes; 6º domingo depois de Pentecostes; 7º domingo depois de Pentecostes; 9º domingo depois de Pentecostes; 16º domingo depois de Pentecostes; 18º domingo depois de Pentecostes; 20º domingo depois de Pentecostes; 23º domingo depois de Pentecostes).

| Dia antigo | Evangelho (Missal de 1962) | Sermões | Dias de hoje que leem o Evangelho |
|---|---|---|---|
| 2º domingo depois da Epifania | Jo 2,1-11 | v09 (Sobre o Matrimônio) | 7 de janeiro (tempo do Natal) [Jo 2,1-11]; 2º Domingo do Tempo Comum, Ano C [Jo 2,1-11] **(domingo)**; Bem-aventurada Virgem Maria da Conceição Aparecida (12/10) [Jo 2,1-11] |
| 3º domingo depois da Epifania | Mt 8,1-13 | v10 (Sobre a oração de um pecador que não quer deixar o pecado); v11 (Sobre o inferno dos cristãos) | Segunda-feira da 1ª semana do Advento [Mt 8,5-11] |
| 4º domingo depois da Epifania | Mt 8,23-27 | v12 (Sobre os inimigos da nossa salvação) | Terça-feira da 13ª semana do Tempo Comum, Ano I [Mt 8,23-27]; Terça-feira da 13ª semana do Tempo Comum, Ano II [Mt 8,23-27] |
| domingo da Sexagésima | Lc 8,4-15 | v13 (Sobre a palavra de Deus) | Sábado da 24ª semana do Tempo Comum, Ano I [Lc 8,4-15]; Sábado da 24ª semana do Tempo Comum, Ano II [Lc 8,4-15] |
| 2º domingo depois de Pentecostes | Lc 14,16-24 | v30 (Sobre a santa Missa) | Terça-feira da 31ª semana do Tempo Comum, Ano I [Lc 14,15-24]; Terça-feira da 31ª semana do Tempo Comum, Ano II [Lc 14,15-24] |
| 3º domingo depois de Pentecostes | Lc 15,1-10 | v31 (Sobre a misericórdia de Deus); v32 (Sobre a misericórdia de Deus para com o Pecador) | 24º Domingo do Tempo Comum, Ano C [Lc 15,1-32] **(domingo)**; Quinta-feira da 31ª semana do Tempo Comum, Ano I [Lc 15,1-10]; Quinta-feira da 31ª semana do Tempo Comum, Ano II [Lc 15,1-10]; Sagrado Coração de Jesus, Ano C [Lc 15,3-7] |
| 4º domingo depois de Pentecostes | Lc 5,1-11 | v33 (Sobre a Esperança) | Quinta-feira da 22ª semana do Tempo Comum, Ano I [Lc 5,1-11]; Quinta-feira da 22ª semana do Tempo Comum, Ano II [Lc 5,1-11]; 5º Domingo do Tempo Comum, Ano C [Lc 5,1-11] **(domingo)** |
| 5º domingo depois de Pentecostes | Mt 5,20-24 | v34 (Sobre o segundo Mandamento de Deus) | Sexta-feira da 1ª semana da Quaresma [Mt 5,20-26]; Quinta-feira da 10ª semana do Tempo Comum, Ano I [Mt 5,20-26]; Quinta-feira da 10ª semana do Tempo Comum, Ano II [Mt 5,20-26]; 6º Domingo do Tempo Comum, Ano A [Mt 5,17-37] **(domingo)** |
| 6º domingo depois de Pentecostes | Mc 8,1-9 | v35 (Sobre a Comunhão) | Sábado da 5ª semana do Tempo Comum, Ano I [Mc 8,1-10]; Sábado da 5ª semana do Tempo Comum, Ano II [Mc 8,1-10] |
| 7º domingo depois de Pentecostes | Mt 7,15-21 | v36 (Sobre a falsa e a verdadeira Virtude); v37 (Sobre a Mentira); v38 (Sobre a necessidade de fazer boas obras) | Quarta-feira da 12ª semana do Tempo Comum, Ano I [Mt 7,15-20]; Quarta-feira da 12ª semana do Tempo Comum, Ano II [Mt 7,15-20] |
| 8º domingo depois de Pentecostes | Lc 16,1-9 | v39 (Sobre o juízo particular) | 25º Domingo do Tempo Comum, Ano C [Lc 16,1-13] **(domingo)**; Sexta-feira da 31ª semana do Tempo Comum, Ano I [Lc 16,1-8]; Sexta-feira da 31ª semana do Tempo Comum, Ano II [Lc 16,1-8] |
| 9º domingo depois de Pentecostes | Lc 19,41-47 | v40 (Sobre as lágrimas de Jesus Cristo) | Quinta-feira da 33ª semana do Tempo Comum, Ano I [Lc 19,41-44]; Quinta-feira da 33ª semana do Tempo Comum, Ano II [Lc 19,41-44] |
| 10º domingo depois de Pentecostes | Lc 18,9-14 | v41 (Sobre o Orgulho) | Sábado da 3ª semana da Quaresma [Lc 18,9-14]; 30º Domingo do Tempo Comum, Ano C [Lc 18,9-14] **(domingo)** |
| 11º domingo depois de Pentecostes | Mc 7,31-37 | v42 (Sobre o Juízo temerário); v43 (Sobre a Maledicência); v44 (Sobre os pecados escondidos na confissão) | 23º Domingo do Tempo Comum, Ano B [Mc 7,31-37] **(domingo)**; Sexta-feira da 5ª semana do Tempo Comum, Ano I [Mc 7,31-37]; Sexta-feira da 5ª semana do Tempo Comum, Ano II [Mc 7,31-37] |
| 12º domingo depois de Pentecostes | Lc 10,23-37 | v45 (Sobre o primeiro Mandamento de Deus); v46 (Sobre o primeiro Mandamento de Deus — (Segundo Sermão)); v47 ((Terceiro Sermão) — Sobre o amor do próximo) | 15º Domingo do Tempo Comum, Ano C [Lc 10,25-37] **(domingo)**; Segunda-feira da 27ª semana do Tempo Comum, Ano I [Lc 10,25-37]; Segunda-feira da 27ª semana do Tempo Comum, Ano II [Lc 10,25-37] |
| 13º domingo depois de Pentecostes | Lc 17,11-19 | v48 (Sobre a Absolvição) | 28º Domingo do Tempo Comum, Ano C [Lc 17,11-19] **(domingo)**; Quarta-feira da 32ª semana do Tempo Comum, Ano I [Lc 17,11-19]; Quarta-feira da 32ª semana do Tempo Comum, Ano II [Lc 17,11-19] |
| 14º domingo depois de Pentecostes | Mt 6,24-33 | v49 (Sobre o serviço de Deus); v50 (Sobre o Mundo) | Sábado da 11ª semana do Tempo Comum, Ano I [Mt 6,24-34]; Sábado da 11ª semana do Tempo Comum, Ano II [Mt 6,24-34]; 8º Domingo do Tempo Comum, Ano A [Mt 6,24-34] **(domingo)** |
| 15º domingo depois de Pentecostes | Lc 7,11-16 | v51 (Sobre o pensamento da morte) | 10º Domingo do Tempo Comum, Ano C [Lc 7,11-17] **(domingo)**; Terça-feira da 24ª semana do Tempo Comum, Ano I [Lc 7,11-17]; Terça-feira da 24ª semana do Tempo Comum, Ano II [Lc 7,11-17] |
| 16º domingo depois de Pentecostes | Lc 14,1-11 | v52 (Sobre a Humildade) | Sábado da 30ª semana do Tempo Comum, Ano I [Lc 14,1.7-11]; Sábado da 30ª semana do Tempo Comum, Ano II [Lc 14,1.7-11]; Sexta-feira da 30ª semana do Tempo Comum, Ano I [Lc 14,1-6]; Sexta-feira da 30ª semana do Tempo Comum, Ano II [Lc 14,1-6] |
| 17º domingo depois de Pentecostes | Mt 22,34-46 | v53 (Sobre o amor de Deus); v54 (Sobre a Caridade — (Fragmentos)); v55 (Sobre a pureza) | Sexta-feira da 20ª semana do Tempo Comum, Ano I [Mt 22,34-40]; Sexta-feira da 20ª semana do Tempo Comum, Ano II [Mt 22,34-40]; 30º Domingo do Tempo Comum, Ano A [Mt 22,34-40] **(domingo)** |
| 18º domingo depois de Pentecostes | Mt 9,1-8 | v56 (Sobre a Tibieza); v57 (Sobre a Inveja) | Quinta-feira da 13ª semana do Tempo Comum, Ano I [Mt 9,1-8]; Quinta-feira da 13ª semana do Tempo Comum, Ano II [Mt 9,1-8] |
| 19º domingo depois de Pentecostes | Mt 22,1-14 | v58 (Sobre a Impureza) | Quinta-feira da 20ª semana do Tempo Comum, Ano I [Mt 22,1-14]; Quinta-feira da 20ª semana do Tempo Comum, Ano II [Mt 22,1-14]; 28º Domingo do Tempo Comum, Ano A [Mt 22,1-14] **(domingo)** |
| 20º domingo depois de Pentecostes | Jo 4,46-53 | v59 (Dever dos pais para com os filhos); v60 (Sobre a Embriaguez) | Segunda-feira da 4ª semana da Quaresma [Jo 4,43-54] |
| 21º domingo depois de Pentecostes | Mt 18,23-35 | v61 (Sobre a Cólera) | Terça-feira da 3ª semana da Quaresma [Mt 18,21-35]; Quinta-feira da 19ª semana do Tempo Comum, Ano I [Mt 18,21-19,1]; Quinta-feira da 19ª semana do Tempo Comum, Ano II [Mt 18,21-19,1]; 24º Domingo do Tempo Comum, Ano A [Mt 18,21-35] **(domingo)** |
| 22º domingo depois de Pentecostes | Mt 22,15-21 | v62 (Sobre a Restituição) | 29º Domingo do Tempo Comum, Ano A [Mt 22,15-21] **(domingo)** |
| 23º domingo depois de Pentecostes | Mt 9,18-26 | v63 (Sobre a morte do justo) | Segunda-feira da 14ª semana do Tempo Comum, Ano I [Mt 9,18-26]; Segunda-feira da 14ª semana do Tempo Comum, Ano II [Mt 9,18-26] |

## Classes D e E — festas mudadas, suprimidas ou sem data, e sermões sem ocasião

| Sermão | Título | Classe | Decisão |
|---|---|---|---|
| v07 | PRIMEIRO DOMINGO DO ANO | D | P9 |
| v27 | SOBRE AS ROGAÇÕES, AS PROCISSÕES, — A Abstinência e as Quatro Têmporas | D | P8 |
| v64 | 3 DE MAIO — INVENÇÃO DA SANTA CRUZ — Sobre a Cruz | D | P4 |
| v66 | 1º DE AGOSTO — SOBRE O MARTÍRIO DOS MACABEUS | D | P5 |
| v69 | PRIMEIRO DOMINGO DE OUTUBRO — FESTA DO SANTO ROSÁRIO | D | P6 |
| v75 | SERMÃO — PARA A FESTA DO SANTO PADROEIRO | D | P8 |
| v76 | SERMÃO — PARA — A FESTA DA DEDICAÇÃO — Do respeito que se deve ter nas igrejas | D | P7 |
| v77 | SOBRE A RELIGIÃO | E | P10 |
| v78 | SERMÃO — SOBRE A CONFIRMAÇÃO — Disposições que é preciso ter para receber este sacramento | E | P10 |
| v79 | SERMÃO — SOBRE A EXTREMA-UNÇÃO | E | P10 |
| v80 | SERMÕES INÉDITOS — SERMÃO — SOBRE O EXAME DE CONSCIÊNCIA | E | P10 |
| v81 | SERMÃO — SOBRE AS QUALIDADES DA CONFISSÃO | E | P10 |
| v82 | SERMÃO — SOBRE O PECADO MORTAL | E | P10 |
| v83 | SERMÃO — SOBRE A COMUNHÃO INDIGNA | E | P10 |
| v84 | SERMÃO — SOBRE OS DEVERES DOS PAIS | E | P10 |
| v85 | SERMÃO — SOBRE AS INDULGÊNCIAS | E | P10 |

## Epígrafe e Evangelho do dia

Em 30 dos 53 sermões com dia antigo, a epígrafe está dentro do Evangelho desse dia no Missal de 1962: v01, v03, v09, v10, v11, v12, v15, v25, v26, v31, v32, v36, v37, v38, v39, v40, v41, v43, v44, v46, v47, v49, v50, v51, v54, v57, v58, v59, v61, v62.

Nos outros 23, a epígrafe é de outro texto (o critério manda seguir o título): v02 (Eclo 7,40), v04 (Lc 3,8), v13 (Lc 11,28), v16 (Lc 11,24), v17 (Lc 11,41), v18 (Jo 8,21), v19 (Jo 8,21), v20 (sem referência), v23 (Jo 6,4), v24 (Mt 10,22), v30 (Ml 1,11), v33 (Mt 22,37), v34 (sem referência), v35 (Jo 6,52), v42 (Lc 18,11), v45 (Dt 6,5), v48 (Jo 20,23), v52 (Lc 18,14), v53 (Lc 10,27), v55 (Mt 5,8), v56 (Ap 3,16), v60 (Ef 5,18), v63 (Sl 115,15).

## Conferência num missal do século XIX

Tarefa 3-02 (2026-12-23): proposta no estudo («Se o critério pela leitura for aprovado, proponho conferir os Evangelhos num missal do século XIX antes da aplicação»), aprovada com as recomendações.

- **1835:** Missale Romanum (Baltimore, F. Lucas, 1835); archive.org, «missaleromanume00cath», texto OCR.
- **1853:** Missale Romanum (ex Typographia Simoniana, 1853); archive.org, «bub_gb_2yTVQk3kNXEC», texto OCR.

Para cada domingo antigo, procura-se o título do domingo no texto OCR e o primeiro Evangelho depois dele, e confere-se o início (primeiro versículo) e o fim (último versículo) com a Vulgata Clementina: «início e fim» quer dizer que os dois foram achados. Onde o OCR juntou palavras ou perdeu o título, o título e o início do Evangelho foram lidos no texto (coluna «Lido no texto»)

**Resultado:** os 37 Evangelhos do Missal de 1962 são os mesmos dos domingos correspondentes no século XIX, em ao menos uma das duas edições (início e fim em 31, só o início, lido no texto, em 6).

| Dia antigo | Evangelho | 1835 | 1853 | Lido no texto |
|---|---|---|---|---|
| 1º domingo do Advento | Lc 21,25-33 | início e fim | início e fim | — |
| 2º domingo do Advento | Mt 11,2-10 | — | início e fim | — |
| 4º domingo do Advento | Lc 3,1-6 | início e fim | — | — |
| 2º domingo depois da Epifania | Jo 2,1-11 | início e fim | — | — |
| 3º domingo depois da Epifania | Mt 8,1-13 | — | — | 1835: «Dominica tertia post Epiphaniam»; o Evangelho começa «Cum descendisset Jesus de monte» (Mt 8,1) |
| 4º domingo depois da Epifania | Mt 8,23-27 | início e fim | início e fim | — |
| domingo da Sexagésima | Lc 8,4-15 | início e fim | — | — |
| 1º domingo da Quaresma | Mt 4,1-11 | início e fim | — | — |
| 2º domingo da Quaresma | Mt 17,1-9 | — | — | 1853: «Dominica secunda in Quadragesima»; o Evangelho começa «Assumpsit Jesus Petrum et Jacobum» (Mt 17,1) |
| 4º domingo da Quaresma | Jo 6,1-15 | início e fim | — | — |
| domingo da Paixão (1º da Paixão) | Jo 8,46-59 | início e fim | início e fim | — |
| domingo de Quasímodo (in Albis) | Jo 20,19-31 | início e fim | início e fim | — |
| 2º domingo depois da Páscoa | Jo 10,11-16 | início e fim | início e fim | — |
| 3º domingo depois da Páscoa | Jo 16,16-22 | início e fim | — | — |
| 5º domingo depois da Páscoa | Jo 16,23-30 | início e fim | início e fim | — |
| 2º domingo depois de Pentecostes | Lc 14,16-24 | — | — | 1835: depois de «Dominica I. post Pentecosten» e da festa de Corpus Christi, sob «Dominica infra Octavam Corporis Christi» e antes de «Dominica III. post Pentecosten»; o Evangelho é Lc 14, «Homo quidam fecit coenam magnam» (Lc 14,16) |
| 3º domingo depois de Pentecostes | Lc 15,1-10 | início e fim | — | — |
| 4º domingo depois de Pentecostes | Lc 5,1-11 | início e fim | início e fim | — |
| 5º domingo depois de Pentecostes | Mt 5,20-24 | início e fim | — | — |
| 6º domingo depois de Pentecostes | Mc 8,1-9 | início e fim | — | — |
| 7º domingo depois de Pentecostes | Mt 7,15-21 | — | início e fim | — |
| 8º domingo depois de Pentecostes | Lc 16,1-9 | início e fim | início e fim | — |
| 9º domingo depois de Pentecostes | Lc 19,41-47 | — | — | 1835: «Dominica IX post Pentecosten»; o Evangelho começa «Cum appropinquaret Jesus Jerusalem, videns civitatem» (Lc 19,41) |
| 10º domingo depois de Pentecostes | Lc 18,9-14 | início e fim | — | — |
| 11º domingo depois de Pentecostes | Mc 7,31-37 | início e fim | — | — |
| 12º domingo depois de Pentecostes | Lc 10,23-37 | início e fim | — | — |
| 13º domingo depois de Pentecostes | Lc 17,11-19 | início e fim | início e fim | — |
| 14º domingo depois de Pentecostes | Mt 6,24-33 | início e fim | — | — |
| 15º domingo depois de Pentecostes | Lc 7,11-16 | início e fim | — | — |
| 16º domingo depois de Pentecostes | Lc 14,1-11 | início e fim | — | — |
| 17º domingo depois de Pentecostes | Mt 22,34-46 | — | — | 1835: «Dominica XVII post Pentecosten»; o Evangelho começa «Accesserunt ad Jesum pharisaei» (Mt 22,34) |
| 18º domingo depois de Pentecostes | Mt 9,1-8 | — | início e fim | — |
| 19º domingo depois de Pentecostes | Mt 22,1-14 | início e fim | — | — |
| 20º domingo depois de Pentecostes | Jo 4,46-53 | — | — | 1835: «Dominica XX post Pentecosten»; o Evangelho começa «Erat quidam regulus» (Jo 4,46) |
| 21º domingo depois de Pentecostes | Mt 18,23-35 | início e fim | — | — |
| 22º domingo depois de Pentecostes | Mt 22,15-21 | início e fim | — | — |
| 23º domingo depois de Pentecostes | Mt 9,18-26 | início e fim | início e fim | — |

## Decisões do responsável

### P1 — Domingos do Advento e da Quaresma que existem hoje com o mesmo nome: o sermão vai para esse domingo em todos os anos, ou só nos anos em que o Evangelho de hoje é o de então?

Sermões: v01, v02, v03, v04, v15, v16, v17, v18, v19.

- (a) Pela ocasião: o mesmo domingo de hoje, nos três anos (A, B e C). **Recomendada.**
- (b) Pela leitura: só nos anos cujo Evangelho é o do Missal antigo (como a D6 de Santo Antônio); o quadro da seção «Classe B» mostra o resultado.

Por quê: É o critério registrado: o sermão vai para a celebração do seu título, mesmo que trate de outro assunto. Pela leitura, os sermões do 1º, do 2º e do 4º domingo do Advento e do 4º da Quaresma não ficariam em nenhum ano desses domingos; os do 1º e do 2º da Quaresma, só no Ano A.

**Decidido (2026-12-23):** opção (a).

### P2 — Domingos que existem hoje com outro nome ou número (o domingo da Paixão é hoje o 5º domingo da Quaresma; Quasímodo, o 2º domingo da Páscoa; o 2º, o 3º e o 5º depois da Páscoa, o 3º, o 4º e o 6º domingos da Páscoa): vão para o mesmo domingo de hoje?

Sermões: v20, v23, v24, v25, v26.

- (a) O mesmo domingo de hoje, nos três anos, com uma nota que explica o nome antigo. **Recomendada.**
- (b) Pela leitura, como na opção (b) da P1.

Por quê: É o mesmo domingo no ano litúrgico (no Missal de 1962, o domingo da Paixão é o «Dominica I Passionis», antes do «Dominica II Passionis seu in Palmis»; o Quasímodo é o «Dominica in Albis in octava Paschae», e os domingos «post Pascha» vêm depois dele). Hoje «Domingo da Paixão» é o nome do Domingo de Ramos: a nota evita a confusão.

**Decidido (2026-12-23):** opção (a).

### P3 — Domingos que não existem mais (depois da Epifania, Sexagésima, depois de Pentecostes): o sermão vai para os dias de hoje que leem o Evangelho daquele domingo?

Sermões: v09, v10, v11, v12, v13, v30, v31, v32, v33, v34, v35, v36, v37, v38, v39, v40, v41, v42, v43, v44, v45, v46, v47, v48, v49, v50, v51, v52, v53, v54, v55, v56, v57, v58, v59, v60, v61, v62, v63.

- (a) Pela leitura, em todos os dias de hoje que leem esse Evangelho (domingos e dias de semana), com a nota «Pregado para o … domingo depois de Pentecostes, cujo Evangelho (…) se lê hoje neste dia». **Recomendada.**
- (b) Pela leitura, só nos domingos; nos dias de semana só quando nenhum domingo lê esse Evangelho.
- (c) Só no catálogo geral, sem data.

Por quê: É a «correspondência atual dos dias que não existem mais com as mesmas leituras» que ficou para estudar, e os limiares são os do site. Todos os 26 domingos antigos dessa classe têm ao menos um dia de hoje; a correspondência é com o dia em que Vianney pregou, nunca com o assunto do sermão.

**Decidido (2026-12-23):** opção (a).

### P4 — v64, «Invenção da Santa Cruz» (3 de maio): onde fica?

Sermões: v64.

- (a) Só no catálogo geral. **Recomendada.**
- (b) Na Exaltação da Santa Cruz (14 de setembro), com uma nota sobre a festa de 3 de maio.

Por quê: O calendário de hoje não tem essa festa (em 3 de maio está São Filipe e São Tiago); a Exaltação é outra festa da Cruz, em outro dia. Em Santo Antônio, a Circuncisão não foi posta em Santa Maria, Mãe de Deus, como celebração (D4b).

**Decidido (2026-12-23):** opção (a).

### P5 — v66, «Martírio dos Macabeus» (1º de agosto): onde fica?

Sermões: v66.

- (a) Só no catálogo geral. **Recomendada.**
- (b) Em 1º de agosto, com uma nota (o dia de hoje é Santo Afonso Maria de Ligório).

Por quê: Os santos Macabeus não estão no calendário de hoje do site.

**Decidido (2026-12-23):** opção (a).

### P6 — v69, «Festa do Santo Rosário» (primeiro domingo de outubro): vai para Nossa Senhora do Rosário (7 de outubro)?

Sermões: v69.

- (a) Nossa Senhora do Rosário, 7 de outubro, com a nota de que o título de 1883 a põe no primeiro domingo de outubro. **Recomendada.**
- (b) O primeiro domingo de outubro.

Por quê: É a mesma celebração em outra data, como São Filipe e São Tiago em Santo Antônio (D4c).

**Decidido (2026-12-23):** opção (a).

### P7 — v76, «Festa da Dedicação»: onde fica?

Sermões: v76.

- (a) Só no catálogo geral. **Recomendada.**
- (b) Na Dedicação da Basílica do Latrão (9 de novembro), com uma nota.

Por quê: O sermão é para a festa da dedicação da igreja do lugar, que não tem data fixa no calendário; a Dedicação da Basílica do Latrão é outra celebração.

**Decidido (2026-12-23):** opção (a).

### P8 — v27 (Rogações, procissões, abstinência e Quatro Têmporas) e v75 (festa do Santo Padroeiro): onde ficam?

Sermões: v27, v75.

- (a) Só no catálogo geral. **Recomendada.**
- (b) Um dia que o responsável indicar.

Por quê: O título não indica um dia; as Rogações e as Quatro Têmporas não estão no calendário de hoje, e a festa do padroeiro muda de lugar para lugar.

**Decidido (2026-12-23):** opção (a).

### P9 — v07, «Primeiro domingo do ano»: onde fica?

Sermões: v07.

- (a) No primeiro domingo de janeiro (no calendário do site, é a Epifania, que cai no domingo entre 2 e 8 de janeiro, salvo quando 1º de janeiro é domingo). **Recomendada.**
- (b) Em 1º de janeiro (Santa Maria, Mãe de Deus).
- (c) Só no catálogo geral.

Por quê: O título dá o dia, o primeiro domingo do ano, que existe hoje; o sermão fala do ano novo. Na Epifania ficaria ao lado do v08.

**Decidido (2026-12-23):** opção (a).

### P10 — Sermões sem ocasião (sobre a religião, os sacramentos e os inéditos de 1893): ficam só no catálogo geral?

Sermões: v77, v78, v79, v80, v81, v82, v83, v84, v85.

- (a) Só no catálogo geral. **Recomendada.**
- (b) Um dia que o responsável indicar para algum deles.

Por quê: O título não indica dia, e o critério exclui a ligação só pelo assunto (como a D7 de Santo Antônio).

**Decidido (2026-12-23):** opção (a).

## Observações (sem decisão, salvo indicação do responsável)

- Vários sermões no mesmo dia: todos aparecem, como em Santo Antônio (D5).
- Festas que o Brasil transfere para o domingo (Epifania, Ascensão, Assunção, Todos os Santos): o sermão vai com a celebração, onde o calendário do site a põe.
- Quando a epígrafe não é do Evangelho do dia antigo, vale o título (critério do responsável). O v42 tem o título do 11º domingo depois de Pentecostes e a epígrafe do Evangelho do 10º (Lc 18,9-14): fica no 11º.

## Os 85 sermões

| Sermão | Tomo | Título | Epígrafe | Classe | Dia antigo | Celebração de hoje | Decisão |
|---|---|---|---|---|---|---|---|
| v01 | 1 | PRIMEIRO DOMINGO DO ADVENTO — Sobre o Juízo final | Lc 21,27 | B | 1º domingo do Advento | `ADV-1-domingo` | P1 |
| v02 | 1 | PRIMEIRO DOMINGO DO ADVENTO — (Segundo Sermão) — Sobre as verdades eternas | Eclo 7,40 | B | 1º domingo do Advento | `ADV-1-domingo` | P1 |
| v03 | 1 | SEGUNDO DOMINGO DO ADVENTO — Sobre o respeito humano | Mt 11,6 | B | 2º domingo do Advento | `ADV-2-domingo` | P1 |
| v04 | 1 | QUARTO DOMINGO DO ADVENTO — Sobre a Satisfação | Lc 3,8 | B | 4º domingo do Advento | `ADV-4-domingo` | P1 |
| v05 | 1 | PARA O DIA DE NATAL — Sobre o Mistério | Lc 2,10 | A | — | `natal` | — |
| v06 | 1 | PARA O DIA DE NATAL — (Segundo Sermão) — Sobre o Mistério | Lc 2,11 | A | — | `natal` | — |
| v07 | 1 | PRIMEIRO DOMINGO DO ANO | Lc 13,8 | D | — | — | P9 |
| v08 | 1 | EPIFANIA | Mt 2,2 | A | — | `epifania` | — |
| v09 | 1 | SEGUNDO DOMINGO DEPOIS DA EPIFANIA — Sobre o Matrimônio | Jo 2,2 | C | 2º domingo depois da Epifania | — | P3 |
| v10 | 1 | TERCEIRO DOMINGO DEPOIS DA EPIFANIA — Sobre a oração de um pecador que não quer deixar o pecado | Mt 8,1-2 | C | 3º domingo depois da Epifania | — | P3 |
| v11 | 1 | TERCEIRO DOMINGO DEPOIS DA EPIFANIA — Sobre o inferno dos cristãos | Mt 8,12 | C | 3º domingo depois da Epifania | — | P3 |
| v12 | 1 | QUARTO DOMINGO DEPOIS DA EPIFANIA — Sobre os inimigos da nossa salvação | Mt 8,24 | C | 4º domingo depois da Epifania | — | P3 |
| v13 | 1 | SEXAGÉSIMA — Sobre a palavra de Deus | Lc 11,28 | C | domingo da Sexagésima | — | P3 |
| v14 | 1 | QUARTA-FEIRA DE CINZAS — Sobre a Penitência | At 3,19 | A | — | `cinzas` | — |
| v15 | 1 | PRIMEIRO DOMINGO DA QUARESMA — Sobre as Tentações | Mt 4,1 | B | 1º domingo da Quaresma | `QUA-1-domingo` | P1 |
| v16 | 1 | PRIMEIRO DOMINGO DA QUARESMA — Sobre as Indulgências | Lc 11,24 | B | 1º domingo da Quaresma | `QUA-1-domingo` | P1 |
| v17 | 1 | SEGUNDO DOMINGO DA QUARESMA — Sobre a esmola | Lc 11,41 | B | 2º domingo da Quaresma | `QUA-2-domingo` | P1 |
| v18 | 1 | QUARTO DOMINGO DA QUARESMA — Sobre a morte do pecador — (Inacabado) | Jo 8,21 | B | 4º domingo da Quaresma | `QUA-4-domingo` | P1 |
| v19 | 1 | QUARTO DOMINGO DA QUARESMA — Adiamento da Conversão | Jo 8,21 | B | 4º domingo da Quaresma | `QUA-4-domingo` | P1 |
| v20 | 1 | DOMINGO DA PAIXÃO — Sobre a Contrição | — | B2 | domingo da Paixão (1º da Paixão) | `QUA-5-domingo` | P2 |
| v21 | 1 | QUINTA-FEIRA SANTA | Jo 6,56 | A | — | `ceiadosenhor` | — |
| v22 | 1 | SEXTA-FEIRA SANTA — O pecado renova a paixão de Jesus Cristo | Hb 4,6 | A | — | `paixaodosenhor` | — |
| v23 | 2 | DOMINGO DE QUASÍMODO — Sobre a Confissão pascal | Jo 6,4 | B2 | domingo de Quasímodo (in Albis) | `divinamisericordia` | P2 |
| v24 | 2 | SEGUNDO DOMINGO DEPOIS DA PÁSCOA — Sobre a Perseverança | Mt 10,22 | B2 | 2º domingo depois da Páscoa | `PAS-3-domingo` | P2 |
| v25 | 2 | TERCEIRO DOMINGO DEPOIS DA PÁSCOA — Sobre as Aflições | Jo 16,20 | B2 | 3º domingo depois da Páscoa | `PAS-4-domingo` | P2 |
| v26 | 2 | QUINTO DOMINGO DEPOIS DA PÁSCOA — Sobre a Oração | Jo 16,23 | B2 | 5º domingo depois da Páscoa | `PAS-6-domingo` | P2 |
| v27 | 2 | SOBRE AS ROGAÇÕES, AS PROCISSÕES, — A Abstinência e as Quatro Têmporas | 2Rs 6,2 | D | — | — | P8 |
| v28 | 2 | PARA O DIA DA ASCENSÃO | Mt 5,12 | A | — | `ascensaodosenhor` | — |
| v29 | 2 | CORPUS CHRISTI | Sl 118,19 | A | — | `corpuschristi` | — |
| v30 | 2 | SEGUNDO DOMINGO DEPOIS DE PENTECOSTES — Sobre a santa Missa | Ml 1,11 | C | 2º domingo depois de Pentecostes | — | P3 |
| v31 | 2 | TERCEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a misericórdia de Deus | Lc 15,1 | C | 3º domingo depois de Pentecostes | — | P3 |
| v32 | 2 | TERCEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a misericórdia de Deus para com o Pecador | Lc 15,1 | C | 3º domingo depois de Pentecostes | — | P3 |
| v33 | 2 | QUARTO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Esperança | Mt 22,37 | C | 4º domingo depois de Pentecostes | — | P3 |
| v34 | 2 | QUINTO DOMINGO DEPOIS DE PENTECOSTES — Sobre o segundo Mandamento de Deus | — | C | 5º domingo depois de Pentecostes | — | P3 |
| v35 | 2 | SEXTO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Comunhão | Jo 6,52 | C | 6º domingo depois de Pentecostes | — | P3 |
| v36 | 2 | SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a falsa e a verdadeira Virtude | Mt 7,16 | C | 7º domingo depois de Pentecostes | — | P3 |
| v37 | 2 | SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Mentira | Mt 7,15 | C | 7º domingo depois de Pentecostes | — | P3 |
| v38 | 2 | SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a necessidade de fazer boas obras | Mt 7,19 | C | 7º domingo depois de Pentecostes | — | P3 |
| v39 | 2 | OITAVO DOMINGO DEPOIS DE PENTECOSTES — Sobre o juízo particular | Lc 16,2 | C | 8º domingo depois de Pentecostes | — | P3 |
| v40 | 2 | NONO DOMINGO DEPOIS DE PENTECOSTES — Sobre as lágrimas de Jesus Cristo | Lc 19,41 | C | 9º domingo depois de Pentecostes | — | P3 |
| v41 | 2 | DÉCIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre o Orgulho | Lc 18,11 | C | 10º domingo depois de Pentecostes | — | P3 |
| v42 | 2 | DÉCIMO PRIMEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre o Juízo temerário | Lc 18,11 | C | 11º domingo depois de Pentecostes | — | P3 |
| v43 | 2 | DÉCIMO PRIMEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Maledicência | Mc 7,35 | C | 11º domingo depois de Pentecostes | — | P3 |
| v44 | 2 | DÉCIMO PRIMEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre os pecados escondidos na confissão | Mc 7,32 | C | 11º domingo depois de Pentecostes | — | P3 |
| v45 | 3 | DÉCIMO SEGUNDO DOMINGO DEPOIS DE PENTECOSTES — Sobre o primeiro Mandamento de Deus | Dt 6,5 | C | 12º domingo depois de Pentecostes | — | P3 |
| v46 | 3 | DÉCIMO SEGUNDO DOMINGO DEPOIS DE PENTECOSTES — Sobre o primeiro Mandamento de Deus — (Segundo Sermão) | Lc 10,27 | C | 12º domingo depois de Pentecostes | — | P3 |
| v47 | 3 | DÉCIMO SEGUNDO DOMINGO DEPOIS DE PENTECOSTES — (Terceiro Sermão) — Sobre o amor do próximo | Lc 10,37 | C | 12º domingo depois de Pentecostes | — | P3 |
| v48 | 3 | DÉCIMO TERCEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Absolvição | Jo 20,23 | C | 13º domingo depois de Pentecostes | — | P3 |
| v49 | 3 | DÉCIMO QUARTO DOMINGO DEPOIS DE PENTECOSTES — Sobre o serviço de Deus | Mt 6,33 | C | 14º domingo depois de Pentecostes | — | P3 |
| v50 | 3 | DÉCIMO QUARTO DOMINGO DEPOIS DE PENTECOSTES — Sobre o Mundo | Mt 6,24 | C | 14º domingo depois de Pentecostes | — | P3 |
| v51 | 3 | DÉCIMO QUINTO DOMINGO DEPOIS DE PENTECOSTES — Sobre o pensamento da morte | Lc 7,12 | C | 15º domingo depois de Pentecostes | — | P3 |
| v52 | 3 | DÉCIMO SEXTO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Humildade | Lc 18,14 | C | 16º domingo depois de Pentecostes | — | P3 |
| v53 | 3 | DÉCIMO SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre o amor de Deus | Lc 10,27 | C | 17º domingo depois de Pentecostes | — | P3 |
| v54 | 3 | DÉCIMO SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Caridade — (Fragmentos) | Mt 22,37 | C | 17º domingo depois de Pentecostes | — | P3 |
| v55 | 3 | DÉCIMO SÉTIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a pureza | Mt 5,8 | C | 17º domingo depois de Pentecostes | — | P3 |
| v56 | 3 | DÉCIMO OITAVO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Tibieza | Ap 3,16 | C | 18º domingo depois de Pentecostes | — | P3 |
| v57 | 3 | DÉCIMO OITAVO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Inveja | Mt 9,4 | C | 18º domingo depois de Pentecostes | — | P3 |
| v58 | 3 | DÉCIMO NONO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Impureza | Mt 22,13 | C | 19º domingo depois de Pentecostes | — | P3 |
| v59 | 3 | VIGÉSIMO DOMINGO DEPOIS DE PENTECOSTES — Dever dos pais para com os filhos | Jo 4,53 | C | 20º domingo depois de Pentecostes | — | P3 |
| v60 | 3 | VIGÉSIMO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Embriaguez | Ef 5,18 | C | 20º domingo depois de Pentecostes | — | P3 |
| v61 | 3 | VIGÉSIMO PRIMEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Cólera | Mt 18,28 | C | 21º domingo depois de Pentecostes | — | P3 |
| v62 | 3 | VIGÉSIMO SEGUNDO DOMINGO DEPOIS DE PENTECOSTES — Sobre a Restituição | Mt 22,21 | C | 22º domingo depois de Pentecostes | — | P3 |
| v63 | 3 | VIGÉSIMO TERCEIRO DOMINGO DEPOIS DE PENTECOSTES — Sobre a morte do justo | Sl 115,15 | C | 23º domingo depois de Pentecostes | — | P3 |
| v64 | 4 | 3 DE MAIO — INVENÇÃO DA SANTA CRUZ — Sobre a Cruz | Cl 1,20 | D | — | — | P4 |
| v65 | 4 | 24 DE JUNHO — FESTA DE SÃO JOÃO BATISTA | Sl 67,36 | A | — | `saojoao` | — |
| v66 | 4 | 1º DE AGOSTO — SOBRE O MARTÍRIO DOS MACABEUS | 2Mc 7,2 | D | — | — | P5 |
| v67 | 4 | 15 DE AGOSTO — FESTA DA ASSUNÇÃO DA SANTA VIRGEM — Sobre as grandezas de Maria | Lc 1,48 | A | — | `assuncao` | — |
| v68 | 4 | 8 DE SETEMBRO — FESTA DA NATIVIDADE DA SANTA VIRGEM | Mt 1,16 | A | — | `natividade` | — |
| v69 | 4 | PRIMEIRO DOMINGO DE OUTUBRO — FESTA DO SANTO ROSÁRIO | Jo 19,27 | D | — | — | P6 |
| v70 | 4 | 2 DE OUTUBRO — FESTA DOS SANTOS ANJOS DA GUARDA | Mt 18,10 | A | — | `anjos` | — |
| v71 | 4 | 1º DE NOVEMBRO — FESTA DE TODOS OS SANTOS — Sobre a Santidade | Lv 19,2 | A | — | `todosossantos` | — |
| v72 | 4 | SEGUNDO SERMÃO — PARA A — FESTA DE TODOS OS SANTOS — Sobre o culto dos Santos e das santas Imagens | Sl 67,36 | A | — | `todosossantos` | — |
| v73 | 4 | 2 DE NOVEMBRO — COMEMORAÇÃO DOS MORTOS | Jo 9,4 | A | — | `fieisdefuntos` | — |
| v74 | 4 | OUTRO SERMÃO — PARA O DIA DOS MORTOS | Jó 9,21 | A | — | `fieisdefuntos` | — |
| v75 | 4 | SERMÃO — PARA A FESTA DO SANTO PADROEIRO | Ez 22,30 | D | — | — | P8 |
| v76 | 4 | SERMÃO — PARA — A FESTA DA DEDICAÇÃO — Do respeito que se deve ter nas igrejas | Mt 21,12 | D | — | — | P7 |
| v77 | 4 | SOBRE A RELIGIÃO | Sl 13,1 | E | — | — | P10 |
| v78 | 4 | SERMÃO — SOBRE A CONFIRMAÇÃO — Disposições que é preciso ter para receber este sacramento | 2Cor 1,22 | E | — | — | P10 |
| v79 | 4 | SERMÃO — SOBRE A EXTREMA-UNÇÃO | Sl 40,4 | E | — | — | P10 |
| v80 | 4 | SERMÕES INÉDITOS — SERMÃO — SOBRE O EXAME DE CONSCIÊNCIA | Pr 28,13 | E | — | — | P10 |
| v81 | 4 | SERMÃO — SOBRE AS QUALIDADES DA CONFISSÃO | Lc 15,18 | E | — | — | P10 |
| v82 | 4 | SERMÃO — SOBRE O PECADO MORTAL | Lm 5,16 | E | — | — | P10 |
| v83 | 4 | SERMÃO — SOBRE A COMUNHÃO INDIGNA | Ez 18,6 | E | — | — | P10 |
| v84 | 4 | SERMÃO — SOBRE OS DEVERES DOS PAIS | Ef 6,6 | E | — | — | P10 |
| v85 | 4 | SERMÃO — SOBRE AS INDULGÊNCIAS | — | E | — | — | P10 |
