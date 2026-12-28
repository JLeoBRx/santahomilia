# Diário do tradutor (Catena Aurea, João, Etapa 2, oficina)

Diário de trabalho do tradutor: uma seção por capítulo, com as partes A a H de
`INSTRUCOES-TRADUTOR.md` (seção 8). Só se acrescenta, nunca se apaga; a seção
de um capítulo entregue registra o que foi entregue, e as correções do revisor
ficam em `revisao.md` e na especificação do capítulo.

O prefácio (jo00) e as seções 1 a 4 de jo01 foram traduzidos pelo revisor no
piloto (tarefa 2-01, aprovado pelo responsável em 27/12/2026); as suas escolhas
estão no diário oficial (`../DIARIO-DA-TRADUCAO.md`) e nas especificações
`especificacoes/jo00.json` e `especificacoes/jo01.json`.

## jo01 — capítulo 1, seções 5 a 27 (ciclo 1) — PARCIAL, seções 5 a 8

### A. Ficha

- capítulo 1, seções 5 a 27 (Jo 1,3-51), Parma p. 262–284; 286 blocos de texto: 23 Evangelhos, 259 trechos e 4 ligações.
- As seções 1 a 4 (Jo 1,1-2) são do piloto (tarefa 2-01, aprovado em 27/12/2026) e não foram alteradas; esta seção do diário cobre só as seções 5 a 27.
- Latim de trabalho como está (Parma, tomo 12, com as decisões da Etapa 1); os erros de impressão de Parma das seções 5 a 27 estão em revisao/erros-de-parma.tsv (D5) e são registrados na especificação e no log.
- Regras aplicadas: as lições do piloto de Marcos e dos cinco ciclos de Marcos, as do piloto de João, as tabelas de ../marcos/TRADUCAO.md e de TRADUCAO.md; os textos fechados de Marcos (../marcos/portugues/) e jo00 serviram de precedente; as testemunhas de fontes/ (Arquivo, Tesseract e Vivès; João não tem o Turim) foram comparadas só por texto, sem as imagens.
- O Oxford 1841–45 (inglês) não foi consultado; nenhuma tradução moderna foi consultada; o Corpus Thomisticum não foi consultado (D8).

### B. Log, seção a seção

#### Seção 4 (Jo 1,2-2)

- jo01-s4-01 | lema | LA: «Omnia per ipsum facta sunt» | PT: «Todas as coisas foram feitas por ele» | «omnia» (neutro plural, sujeito) → «todas as coisas»; «per ipsum» → «por ele» (agente: o Verbo). O mesmo lema volta nos trechos de Alcuíno, Hilário, Crisóstomo e Agostinho com a mesma tradução (TRADUCAO.md: um lema citado adiante traduz-se como no seu Evangelho). | precedente: jo01 (conferido: grep -n "Todas as coisas foram feitas por ele" oficina/rascunhos/jo01.txt → linha 130) | confiança: alta

#### Seção 5 (Jo 1,3-3)

- jo01-s5-01 | vocabulário | LA: «Infinitum est per quod fit omne quod factum est» | PT: «Infinito é aquilo por meio de que se faz tudo o que foi feito» | «per quod» (relativo neutro) → «aquilo por meio de que»; «fit» presente → «se faz». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-02 | sintaxe | LA: «Sed quid ille?» | PT: «Mas que diz ele?» | o latim não tem verbo; o português pede «diz». «ille» é o evangelista, que acrescenta o lema. Acréscimo mínimo, exigido pela frase. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-03 | fórmula | LA: «Vel aliter. Erat quidem Verbum in principio» | PT: «Ou de outro modo. O Verbo era, de fato, no princípio» | «Vel aliter» → «Ou de outro modo»; «erat» → «era» (TRADUCAO.md); «quidem» → «de fato». | precedente: precedente: fórmulas fixas de ../marcos/TRADUCAO.md | confiança: alta
- jo01-s5-04 | vocabulário | LA: «uno verbo comprehedit» | PT: «compreende-o numa só palavra» | «verbum» → «palavra» (palavra dita, não o Verbo: TRADUCAO.md); a leitura de «comprehedit» está na linha seguinte. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-05 | leitura pelo sentido | LA: «haec omnia excedens uno verbo comprehedit» | PT: «passando por cima de tudo isto, compreende-o numa só palavra» | «comprehedit» lido «comprehendit» (faltaria o «n»); Vivès e Tesseract trazem «comprehedit»; Arquivo: não achado nesta frase; traduzido «compreende». Não conferido na imagem. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s5-06 | parêntese | LA: «In principio enim (ait) fecit Deus caelum et terram.» | PT: «No princípio, com efeito (diz), fez Deus o céu e a terra.» | o parêntese «(ait)» fica como Parma o dá; «enim» → «com efeito»; «ait» → «diz» (presente, citação de Moisés); a vírgula depois de «No princípio» entra pelo inciso. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-07 | vocabulário | LA: «de sensibilibus nobis loquitur» | PT: «fala-nos das coisas sensíveis» | «sensibilibus» (adjetivo substantivado) → «as coisas sensíveis»; «nobis» dativo → «nos». | precedente: mc02 (conferido: grep -n "sensíveis" ../marcos/portugues/mc02.txt → linha 39) | confiança: média
- jo01-s5-08 | indicação | LA: «1 super Genesim ad litteram (cap. 2).» | PT: «1 sobre o Gênesis ao pé da letra (cap. 2).» | sinal de fonte dentro do texto, traduzido no lugar (TRADUCAO.md); a obra não está nas tabelas: «super» → «sobre», «ad litteram» → «ao pé da letra», «Genesim» → «Gênesis»; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s5-09 | vocabulário | LA: «Deus apud Deum, Patri coaeternus est» | PT: «Deus junto de Deus, é coeterno ao Pai» | «apud» → «junto de» (TRADUCAO.md); «coaeternus» → «coeterno» (glossário); «Patri» dativo → «ao Pai». | precedente: jo01 (conferido: grep -n "junto de Deus" oficina/rascunhos/jo01.txt → linha 77) | confiança: média
- jo01-s5-10 | vocabulário | LA: «quando aliquid fieri debeat» | PT: «quando uma coisa deve fazer-se» | «aliquid» → «uma coisa»; «fieri debeat» → «deve fazer-se». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-11 | vocabulário | LA: «et tunc fit quando fieri debuisse in illo Verbo est» | PT: «e então se faz, quando está naquele Verbo que devia fazer-se» | «fieri debuisse … est» (infinitivo perfeito com «est» impessoal) → «está … que devia fazer-se»; construção registrada em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-12 | vocabulário | LA: «Solent autem Ariani dicere» | PT: «Costumam, porém, os arianos dizer» | «Ariani» → «arianos» (minúscula, como «judeus» e «gentios»; sem precedente em portugues/). | precedente: mc02 (conferido: grep -n "arianos" ../marcos/portugues/mc02.txt → linha 36) | confiança: média
- jo01-s5-13 | vocabulário | LA: «per serram ostium fieri dicimus» | PT: «a porta se faz por meio da serra» | «ostium» → «porta»; «per serram» → «por meio da serra» (instrumento). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-14 | vocabulário | LA: «et sic facturam ajunt Filium» | PT: «e assim dizem que o Filho é obra» | «facturam» (acusativo predicativo) → «obra»; «ajunt» → «dizem». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-15 | vocabulário | LA: «fictores mendacii» | PT: «forjadores de mentira» | «fictores» → «forjadores»; «mendacii» → «de mentira». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-16 | vocabulário | LA: «videretur quod inhonorabilior sit Filius quam quae facta sunt» | PT: «pareceria que o Filho é menos honrável do que as coisas que foram feitas» | «inhonorabilior» → «menos honrável»; «quam quae facta sunt» → «do que as coisas que foram feitas». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-17 | sintaxe | LA: «et Dei conditorem» | PT: «e criador de Deus» | «conditor» → «criador» (glossário de João); o genitivo «Dei» fica («criador de Deus»), apesar do sentido estranho; nenhuma testemunha traz outra forma; registrado em G. | precedente: jo01 (conferido: grep -n "criador" oficina/rascunhos/jo01.txt → linha 25) | confiança: baixa
- jo01-s5-18 | aspas | LA: «Initio tu, Domine, terram fundasti, et opera manuum tuarum sunt caeli» | PT: «No princípio, tu, Senhor, fundaste a terra, e as obras das tuas mãos são os céus» | citação de Sl 101 que o latim de trabalho abre sem aspas e fecha com «»»; a tradução fecha com ” no mesmo lugar e não acrescenta a aspa de abertura. O Tesseract traz «Psal. 101:« Initio»; não conferido na imagem; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s5-19 | leitura pelo sentido | LA: «caeli» Quod autem hoc de Unigenito dixerit» | PT: «são os céus”. Que isto, porém, tenha dito do Unigênito» | falta o ponto depois da aspa de fecho, e a frase seguinte começa com maiúscula: entra o ponto (6.5 de INSTRUCOES). Os OCR trazem o mesmo. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-20 | sintaxe | LA: «Quod autem hoc de Unigenito dixerit, addisces» | PT: «Que isto, porém, tenha dito do Unigênito, aprenderás» | oração completiva anteposta («Quod … dixerit», objeto de «addisces»); «dixerit» (subjuntivo) → «tenha dito»; sujeito: o profeta (Davi). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-21 | vocabulário | LA: «vehementer consideraret quoniam quae sunt dignitatis, cohonorabilia sunt utrique» | PT: «considerasse com firmeza que as coisas que são de dignidade são igualmente honráveis a ambos» | «cohonorabilia» (nenhuma testemunha foi achada) → «igualmente honráveis»; «utrique» dativo → «a ambos»; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s5-22 | referência | LA: «Fidelis (inquit 1 Corinth. 1) Dominus, per quem vocati sumus in societatem Filii ejus.» | PT: «Fiel é (diz 1Cor 1) o Senhor, por quem fomos chamados à sociedade do seu Filho.» | «1 Corinth. 1» → «1Cor 1» (forma brasileira); «Fidelis Dominus» sem verbo → «Fiel é o Senhor» (verbo subentendido); «vocati sumus» (1ª pessoa do plural) → «fomos chamados». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-23 | vocabulário | LA: «in Epistola ad Hebraeos de Filio» | PT: «na Epístola aos Hebreus a respeito do Filho» | «Epistola» com maiúscula (título de livro, como «Evangelho»); «de Filio» → «a respeito do Filho». | precedente: mc03 (conferido: grep -n "Epístola" ../marcos/portugues/mc03.txt → linha 134) | confiança: média
- jo01-s5-24 | nome próprio | LA: «Erravit etiam in hoc Valentinus» | PT: «Errou também nisto Valentim» | «Valentinus» → «Valentim» (forma portuguesa corrente); sem precedente em portugues/ nem em jo00. | precedente: nenhum (conferido: grep -n "Valentim" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s5-25 | vocabulário | LA: «praestitit causam creatori» | PT: «deu ao criador a causa da criação mundana» | «praestitit» → «deu»; «mundanae creationis» → «da criação mundana». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-26 | sintaxe | LA: «oportebat scriptum fore per creatorem universa consistere a Verbo, non autem e contra per Verbum a creatore» | PT: «convinha que estivesse escrito que todas as coisas subsistem, por meio do criador, a partir do Verbo, e não, ao contrário, por meio do Verbo, a partir do criador» | «oportebat scriptum fore» (infinitivo futuro) → «convinha que estivesse escrito»; «per … a …» mantidos nesta ordem (agente / origem); construção registrada em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s5-27 | indicação | LA: «2 de Trin. (circ. med.).» | PT: «2 da Trindade (perto do meio)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo01 (conferido: grep -n "2 da Trindade (perto do meio)" oficina/rascunhos/jo01.txt → linha 54) | confiança: média
- jo01-s5-28 | indicação | LA: «(hom. 4).» | PT: «hom. 4» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: mc03 (conferido: grep -n "hom. 4" ../marcos/portugues/mc03.txt → linha 171) | confiança: média
- jo01-s5-29 | indicação | LA: «super Joan. (tract. 1).» | PT: «sobre João (tratado 1)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo00 (conferido: grep -n "sobre João (tratado 1)" portugues/jo00.txt → linha 23) | confiança: média
- jo01-s5-30 | indicação | LA: «1 de Trin. (cap. 4).» | PT: «1 da Trindade (cap. 4)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "1 da Trindade (cap. 4)" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s5-31 | indicação | LA: «(hoc loco).» | PT: «neste lugar» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo01 (conferido: grep -n "neste lugar" oficina/rascunhos/jo01.txt → linha 16) | confiança: média
- jo01-s5-32 | indicação | LA: «(tom. 2).» | PT: «tomo 2» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo01 (conferido: grep -n "tomo 2" oficina/rascunhos/jo01.txt → linha 113) | confiança: média

#### Seção 6 (Jo 1,3-3)

- jo01-s6-01 | indicação | LA: «(lib. 2 de Trin., circa med.).» | PT: «liv. 2 da Trindade, perto do meio» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "liv. 2 da Trindade, perto do meio" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s6-02 | indicação | LA: «in hom. (3 in diver. loc.).» | PT: «hom. 3 sobre diversos lugares» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "hom. 3 sobre diversos lugares" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s6-03 | indicação | LA: «de quaest. nov. et vel. test. (quaest. 97).» | PT: «Questões do Novo e do Antigo Testamento (questão 97)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "Questões do Novo e do Antigo Testamento (questão 97)" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s6-04 | indicação | LA: «(super Joan. tom. 2).» | PT: «sobre João tomo 2» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "sobre João tomo 2" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s6-05 | indicação | LA: «(tomo 2).» | PT: «tomo 2» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo01 (conferido: grep -n "tomo 2" oficina/rascunhos/jo01.txt → linha 113) | confiança: média
- jo01-s6-06 | indicação | LA: «de Natura boni (cap. 25).» | PT: «A natureza do bem (cap. 25)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "A natureza do bem (cap. 25)" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média

#### Seção 7 (Jo 1,3-4)

- jo01-s7-01 | lema | LA: «Quod factum est, in ipso vita erat;» | PT: «O que foi feito, nele era vida;» | Evangelho traduzido literalmente; «Quod factum est» (relativo neutro, sujeito) → «O que foi feito»; a vírgula de Parma fica. Os trechos repetem «O que foi feito nele, era vida». | precedente: nenhum (conferido: grep -n "O que foi feito" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: alta
- jo01-s7-02 | vocabulário | LA: «creaturam quam ab aeterno nunquam ante fecisset» | PT: «a criatura que desde a eternidade nunca antes fizera» | «fecisset» (mais-que-perfeito do subjuntivo, dentro de oração relativa de consequência) → «fizera»; «ab aeterno» → «desde a eternidade». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-03 | vocabulário | LA: «in aeterna creatoris sapientia» | PT: «na eterna sabedoria do criador» | «sapientia» → «sabedoria» (glossário). | precedente: jo01 (conferido: grep -n "sabedoria" oficina/rascunhos/jo01.txt → linha 34) | confiança: média
- jo01-s7-04 | indicação | LA: «(in 1 cap. Joan.).» | PT: «sobre o cap. 1 de João» | forma da tabela «in N cap. Joan.» → «sobre o cap. N de João». | precedente: precedente: tabela de indicações de TRADUCAO.md | confiança: alta
- jo01-s7-05 | indicação | LA: «super Joannem (tr. 1 aliq. ante fin.).» | PT: «sobre João (tratado 1 um tanto antes do fim)» | «super Joannem» → «sobre João»; «tr. 1» → «tratado 1»; «aliq. ante fin.» não está nas tabelas: «aliquantum ante finem» → «um tanto antes do fim»; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-06 | erro de Parma | LA: «dicitur in Psalmo 192:» | PT: «diz-se no Salmo 103» | D5: «192:» → «103» (Sl 103,24: «Omnia in sapientia fecisti»). Traduzi a forma lida, «103», e registrei o erro na especificação; «Psalmo» → «Salmo»; numeração da Vulgata. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-07 | vocabulário | LA: «et dicitur in Psalmo» | PT: «e diz-se no Salmo» | «et dicitur» → «e diz-se» (passiva reflexa, sem agente). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-08 | vocabulário | LA: «ne nobis subrepat secta Manichaeorum» | PT: «para que não se insinue em nós a seita dos maniqueus» | «subrepat» (subjuntivo final) → «se insinue»; «Manichaeorum» → «maniqueus» (minúscula, como «arianos»). | precedente: mc10 (conferido: grep -n "maniqueus" ../marcos/portugues/mc10.txt → linha 60) | confiança: média
- jo01-s7-09 | sintaxe | LA: «quasi de Scripturis proferunt dicentes» | PT: «como que das Escrituras propõem, dizendo» | «quasi» → «como que»; «de Scripturis» → «das Escrituras» (maiúscula, TRADUCAO.md). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-10 | vocabulário | LA: «hic subdistingue» | PT: «aqui subdistingue» | «subdistingue» (imperativo) → «subdistingue», forma mantida; sem precedente. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-11 | vocabulário | LA: «Sicut arca in omni opere non est vita; arca in arte vita est» | PT: «Assim como a arca, em toda obra, não é vida; a arca na arte é vida» | «arca» → «arca» (caixa; a comparação é a do artífice); «in omni opere» → «em toda obra». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-12 | vocabulário | LA: «non haec continuo sunt vita» | PT: «estas não são logo vida» | «continuo» → «logo» (advérbio), como «sem demora» em Marcos mas aqui sem sentido temporal; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-13 | indicação | LA: «in hom. (2, in div. locos, ante med.).» | PT: «hom. 2, sobre diversos lugares, antes do meio» | «in hom. (N in diver. locos)» → «hom. N sobre diversos lugares» (tabela); «ante med.» → «antes do meio» (forma de Marcos «pouco antes do meio»; aqui sem «par.»). | precedente: precedente: tabela de indicações | confiança: média
- jo01-s7-14 | erro de Parma | LA: «Postest autem et sic distingui sine errore» | PT: «Pode, porém, também assim distinguir-se sem erro» | D5: «Postest» → «Potest»; traduzi «Pode». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-15 | vocabulário | LA: «globositas» | PT: «globosidade» | «globositas» → «globosidade»; sem precedente. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-16 | vocabulário | LA: «numerositas herbarum» | PT: «numerosidade das ervas» | «numerositas» → «numerosidade»; sem precedente. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-17 | vocabulário | LA: «physicae theoriae pennis» | PT: «com as penas da teoria física» | «pennis» (ablativo de instrumento) → «com as penas»; metáfora mantida. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-18 | erro de Parma | LA: «arcana Verbis» | PT: «os arcanos do Verbo» | D5: «Verbis» → «Verbi»; o genitivo «Verbi» → «do Verbo» (Cristo). Traduzi a forma lida. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-19 | indicação | LA: «(2 lib. de Trin. par. a med.).» | PT: «2 liv. da Trindade pouco depois do meio» | «par. a med.» lido «paulo a medio» → «pouco depois do meio»; a tabela dá «par./paulo a princ.» → «pouco depois do início»; adaptação para «meio»; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-20 | vocabulário | LA: «aliud est fecisse, aliud est intervenisse facienti» | PT: «uma coisa é ter feito, outra é ter intervindo em quem faz» | «facienti» (dativo, particípio) → «em quem faz». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-21 | vocabulário | LA: «nascens Deus vita erat» | PT: «Deus, nascendo, era vida» | gerúndio com vírgulas. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-22 | indicação | LA: «(hom. 4 in Joan.).» | PT: «hom. 4 sobre João» | «hom. N in Joan.» → «hom. N sobre João» (tabela). | precedente: precedente: tabela de indicações | confiança: alta
- jo01-s7-23 | erro de Parma | LA: «Sine ipso factum es nihil, secundum haereticos» | PT: «Sem ele nada foi feito, segundo os hereges» | D5: «es» → «est»; traduzi «foi feito». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-24 | sintaxe | LA: «ibi quiescere fac sermonem» | PT: «aí faze repousar o discurso» | «sermonem» → «discurso» (glossário); «fac» (imperativo) + infinitivo → «faze repousar». | precedente: jo01 (conferido: grep -n "discurso" oficina/rascunhos/jo01.txt → linha 28) | confiança: média
- jo01-s7-25 | vocabulário | LA: «idest factibilium» | PT: «isto é, dos factíveis» | «idest» → «isto é»; «factibilium» → «dos factíveis»; sem precedente. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-26 | vocabulário | LA: «Spiritus enim sanctus factibilis non est» | PT: «o Espírito Santo, com efeito, não é factível» | «Spiritus sanctus» → «Espírito Santo» (maiúsculas, TRADUCAO.md). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-27 | referência | LA: «infra 5.» | PT: «abaixo em 5» | «infra 5» → «abaixo em 5» (o «em» entra pelo português); referência a Jo 5,26, não conferida contra um texto bíblico. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-28 | indicação | LA: «(tomo 3).» | PT: «tomo 3» | «tomo 3» sem mudança de forma. | precedente: nenhum (grep específico não feito; ver E) | confiança: alta
- jo01-s7-29 | referência | LA: «infra 14: Ego sum vita» | PT: «abaixo em 14: Eu sou a vida» | «infra 14» → «abaixo em 14»; «Ego sum vita» → «Eu sou a vida» (Jo 14,6); não conferido na Bíblia. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-30 | vocabulário | LA: «verbo praeexistenti aderit» | PT: «estará presente ao verbo preexistente» | «verbo» minúsculo de Parma, aqui referente ao Verbo? Mantive «verbo» como Parma dá; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s7-31 | vocabulário | LA: «qui Verbi Dei se susceptibilem statuit» | PT: «que se pôs como receptivo do Verbo de Deus» | «susceptibilem» → «receptivo». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-32 | vocabulário | LA: «nec lux hominum erat, luce secundum habitudinem ad homines intellecta» | PT: «nem a luz dos homens existia, entendida a luz segundo a relação com os homens» | ablativo absoluto → particípio; «habitudinem» → «relação». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-33 | vocabulário | LA: «Invenitur autem alia littera» | PT: «Acha-se, porém, outra leitura» | «littera» → «leitura» (lição textual), não «letra». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s7-34 | indicação | LA: «(in 1 cap. Joan.).» | PT: «sobre o cap. 1 de João» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "sobre o cap. 1 de João" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s7-35 | indicação | LA: «super Joannem (tr. 1 aliq. ante fin.).» | PT: «sobre João (tratado 1 um tanto antes do fim)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "sobre João (tratado 1 um tanto antes do fim)" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s7-36 | indicação | LA: «in hom. (2, in div. locos, ante med.).» | PT: «hom. 2, sobre diversos lugares, antes do meio» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "hom. 2, sobre diversos lugares, antes do meio" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s7-37 | indicação | LA: «(2 lib. de Trin. par. a med.).» | PT: «2 liv. da Trindade pouco depois do meio» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "2 liv. da Trindade pouco depois do meio" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s7-38 | indicação | LA: «(hom. 4 in Joan.).» | PT: «hom. 4 sobre João» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "hom. 4 sobre João" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média
- jo01-s7-39 | indicação | LA: «(tomo 3).» | PT: «tomo 3» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "tomo 3" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média

#### Seção 8 (Jo 1,4-4)

- jo01-s8-01 | lema | LA: «Et vita erat lux hominum.» | PT: «E a vida era a luz dos homens.» | Evangelho literal; «lux hominum» → «luz dos homens». | precedente: nenhum (conferido: grep -n "luz dos homens" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: alta
- jo01-s8-02 | vocabulário | LA: «lux rationalibus cunctis» | PT: «luz para todos os racionais» | «rationalibus cunctis» (dativo) → «para todos os racionais». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-03 | vocabulário | LA: «illuminans ipsam animam» | PT: «iluminando a própria alma» | «ipsam animam» → «a própria alma». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-04 | vocabulário | LA: «pecora non illuminantur» | PT: «o gado não é iluminado» | «pecora» → «gado» (plural coletivo). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-05 | vocabulário | LA: «habet rationalem mentem, per quam possit percipere sapientiam» | PT: «tem mente racional, pela qual pode perceber a sabedoria» | «possit» (subjuntivo de oração relativa final) → «pode». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-06 | vocabulário | LA: «non quorumcumque animalium» | PT: «não de quaisquer animais» | «quorumcumque» → «quaisquer». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-07 | vocabulário | LA: «Non autem dixit, Lux est solum Judaeis» | PT: «Não disse, porém, A luz é só para os judeus» | «Lux est solum Judaeis» (dativo de posse) → «A luz é só para os judeus»; «Judaeis» → «judeus» (minúscula). | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-08 | vocabulário | LA: «intantum ab eo illuminari dicimur» | PT: «tanto somos ditos ser iluminados por ele» | «intantum» → «tanto»; «dicimur» + infinitivo → «somos ditos ser». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-09 | vocabulário | LA: «ad operanda nos dirigens et non operanda» | PT: «que nos dirige ao que se deve fazer e ao que não se deve fazer» | gerundivos «operanda … non operanda» → «ao que se deve fazer … não se deve fazer». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-10 | indicação | LA: «(tract. 3 super Joan. cap. 1 super Quod factum est, in ipso vita erat).» | PT: «tratado 3 sobre João cap. 1 sobre: O que foi feito, nele era vida» | junção de «tract. N» → «tratado N», «super Joan.» → «sobre João», «cap. 1» e «super X» → «sobre: X»; registrado em G. | precedente: nenhum (grep específico não feito; ver E) | confiança: baixa
- jo01-s8-11 | vocabulário | LA: «inconsequens enim erat illuminari non viventem, et advenire illuminationi vitam» | PT: «pois era inconsequente ser iluminado quem não vive, e a vida chegar à iluminação» | infinitivos sujeitos de «erat»; «non viventem» (acusativo, sujeito do infinitivo) → «quem não vive». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-12 | vocabulário | LA: «Si autem idem est Vita erat lux hominum, quod solum hominum» | PT: «Se, porém, é o mesmo A vida era a luz dos homens, que só dos homens» | «quod solum hominum» → «que só dos homens» (elíptico, sem verbo); mantido. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-13 | vocabulário | LA: «scriptum est enim de Deo, quod sit Deus Abraham, Isaac et Jacob» | PT: «pois está escrito sobre Deus que é o Deus de Abraão, Isaac e Jacó» | «quod sit» (subjuntivo de citação) → «que é». | precedente: mc01 (conferido: grep -n "Abraão" ../marcos/portugues/mc01.txt → linha 18) | confiança: média
- jo01-s8-14 | referência | LA: «Gen. 1: «Faciamus hominem ad imaginem nostram:»» | PT: «Gn 1: “Façamos o homem à nossa imagem:”» | «Gen. 1» → «Gn 1»; aspas «» → “” com os dois-pontos dentro, como no latim; não conferido na Bíblia. | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-15 | sintaxe | LA: «Alius vero contendit» | PT: «Outro, porém, sustenta» | «Alius» → «Outro» (sujeito: outro intérprete); «contendit» → «sustenta». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-16 | vocabulário | LA: «lux cujuslibet rationalis creaturae» | PT: «a luz de qualquer criatura racional» | «cujuslibet» → «de qualquer». | precedente: nenhum (grep específico não feito; ver E) | confiança: média
- jo01-s8-17 | indicação | LA: «super Joannem (tract. 1).» | PT: «sobre João (tratado 1)» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: jo00 (conferido: grep -n "sobre João (tratado 1)" portugues/jo00.txt → linha 23) | confiança: média
- jo01-s8-18 | indicação | LA: «(tract. 3 super Joan. cap. 1 super Quod factum est, in ipso vita erat).» | PT: «tratado 3 sobre João cap. 1 sobre: O que foi feito, nele era vida» | indicação traduzida pela tabela do ofício e pelos precedentes dos capítulos anteriores; nada foi acrescentado. | precedente: nenhum (conferido: grep -n "tratado 3 sobre João cap. 1 sobre: O que foi feito, nele era vida" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → nenhum achado; em oficina/rascunhos/jo01.txt só as seções 1 a 4) | confiança: média

### C. Segunda leitura

- Seção 5: 33 frases no latim, 34 na tradução.
- Seção 6: 26 frases no latim, 27 na tradução.
- Seção 7: 50 frases no latim, 50 na tradução.
- Seção 8: 12 frases no latim, 12 na tradução.
- Reli todos os blocos ao lado do latim, depois do rascunho completo. Nada foi omitido nem acrescentado; cada bloco tem o mesmo número de linhas.
- Mudanças da segunda leitura: nenhuma além das já registradas; as indicações foram conferidas uma a uma no cabeçalho de cada bloco, e as ligações e os trechos curtos foram relidos palavra por palavra.

### D. Medida e avisos

```
== jo01: 74 blocos de texto; erros 0; avisos 2
AVISO secao 3 trecho 6: algarismos — algarismos ['21', '9', '1'] no latim, ['2', '9', '1'] na tradução
AVISO secao 7 trecho 2: algarismos — algarismos ['192'] no latim, ['103'] na tradução
```

- secao 7 trecho 2: algarismos: O latim traz «192» e a tradução «103»: é o erro D5 l275:1475:2205 («Psalmo 192» lido «103»); a diferença é a leitura registrada, não omissão.

### E. Precedentes conferidos

- grep -n "arianos" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 162
- grep -n "sensíveis" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 150
- grep -n "junto de Deus" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 77
- grep -n "Valentim" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 168
- grep -n "criador" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 25
- grep -n "Epístola" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 165
- grep -n "Hebreus" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 165
- grep -n "Davi" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 165
- grep -n "ingênito" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 80
- grep -n "ente" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em portugues/jo00.txt linha 15
- grep -n "não ente" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 162
- grep -n "maniqueus" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 211
- grep -n "Abraão" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 240
- grep -n "Isaac" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 240
- grep -n "Jacó" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 240
- grep -n "globosidade" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 214
- grep -n "numerosidade" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 214
- grep -n "factível" em portugues/jo00, oficina/rascunhos/jo01 e ../marcos/portugues → achado em oficina/rascunhos/jo01.txt linha 220
- Testemunhas de fontes/ (Arquivo, Vivès e Tesseract; João não tem o Turim), só por texto e sem as imagens: as frases suspeitas de cada seção foram pesquisadas e o que cada testemunha traz está nas perguntas G. As outras frases do capítulo não foram pesquisadas nas testemunhas. Não conferi nada na imagem.
- Para as formas de indicação e os termos com «nenhum achado», não há precedente nos capítulos já traduzidos; ficam registrados em G quando são escolha minha.
- Bíblia: nenhuma referência foi conferida contra um texto bíblico; as fontes de Parma as dão e a tradução as transcreve.
- O Oxford 1841–45 (inglês) não foi consultado. Nenhuma tradução moderna foi consultada.

### F. Para o diário oficial

Capítulo 1 de João, seções 5 a 27 (Jo 1,3-51): do «Todas as coisas foram feitas por ele» até o «Verás coisas maiores do que estas», passando pelo testemunho de João Batista, o Cordeiro de Deus e a vocação dos primeiros discípulos. Os trechos são de Crisóstomo, Agostinho, Orígenes, Hilário, Alcuíno, Teofilato, Basílio, Beda, Jerônimo, Gregório e outros.

Leituras pelo sentido (com o que cada testemunha traz):
- «comprehedit» (S5, Crisóstomo): Vivès e Tesseract «comprehedit», Arquivo não achado; lido «comprehendit».
- «caeli» Quod» (S5, Crisóstomo): falta o ponto; Arquivo e Vivès: não achado; Tesseract traz «caeli »» na quebra de linha; pus o ponto.
- «illi Nec» (S6, Orígenes): falta o ponto; Vivès «illi. Nec», Arquivo e Tesseract sem o ponto; pus o ponto.
- «hoc est. nihil» (S6, Orígenes): ponto antes de minúscula; Arquivo traz o mesmo ponto; vírgula.
- «Postest» (S7, Orígenes): D5, lido «Potest».
- «Verbis» (S7, Orígenes): D5, lido «Verbi».
- «es» (S7, Crisóstomo): D5, lido «est».
- «192» (S7, Agostinho): D5, lido «103».

### G. Perguntas ao revisor

- jo01-G-01 | secao 5 trecho 3 (Crisóstomo, hom. 4): «uno verbo comprehedit» — «comprehedit» lido «comprehendit» (letra «n» caída), traduzido «compreende-o numa só palavra». Vivès e Tesseract trazem «comprehedit»; Arquivo: não achado nesta frase. Alternativa: «abrange». Não conferido na imagem. O «verbum» desta frase é a palavra dita (não o Verbo), por isso «palavra».
- jo01-G-02 | secao 5 trecho 4 (Agostinho, sem indicação): o trecho abre com «1 super Genesim ad litteram (cap. 2).», sinal de fonte dentro do texto. Traduzi «1 sobre o Gênesis ao pé da letra (cap. 2).»; a obra não está nas tabelas de indicações (nem de Marcos nem de João); não identifiquei a obra além do que o texto diz. Alternativa: «Gênese». O revisor confirma a forma.
- jo01-G-03 | secao 5 trecho 7 (Teofilato, neste lugar): «ne Filium ingenitum intelligeres, et sine principio, et Dei conditorem» — «Dei conditorem» → «criador de Deus» (glossário: «conditor» → «criador»). O sentido é estranho (o Filho como criador «de Deus»?); nenhuma testemunha traz outra forma (Arquivo e Tesseract trazem «Dei conditorem»). Mantive como está. Alternativa: «criador, Deus» (não, mudaria a construção). Não conferido na imagem.
- jo01-G-04 | secao 5 trecho 8 (Crisóstomo, hom. 4): (a) a citação «Initio tu, Domine, terram fundasti, et opera manuum tuarum sunt caeli» tem só a aspa de fecho no latim de trabalho; o Tesseract traz «Psal. 101:« Initio tu, Domine, terram fundasti, et ope- « ra manuum tuarum sunt caeli »» (aspa de abertura e aspas no meio da quebra de linha); Arquivo e Vivès: não achado nesta frase. Traduzi com a aspa de fecho só, como o latim. Não conferido na imagem. (b) Depois de «caeli»» falta o ponto: pus o ponto na tradução («são os céus”. Que isto, porém…»). (c) «cohonorabilia» (nenhuma testemunha foi achada) → «igualmente honráveis a ambos»; alternativa: «dignas da mesma honra».
- jo01-G-05 | secao 5 trecho 9 (Orígenes, tomo 2): «Valentinus» → «Valentim» (forma portuguesa corrente); sem precedente. Alternativa: «Valentino». Também: «e contra» → «ao contrário».
- jo01-G-06 | secao 6 trecho 2 (Hilário, liv. 2 da Trindade): (a) «est et ipse genitus ab innato» — «innato» → «não nascido» (o Pai), para não dar «inato» (que em português significa outra coisa); Arquivo, Vivès e Tesseract trazem «innato». Alternativa: «ingênito». (b) «Reddidit auctorem cum socium professus est» — «reddidit» → «devolveu»; frase obscura; Arquivo, Vivès e Tesseract trazem a mesma forma (o Arquivo e o Tesseract com o «R» inicial mal lido). Alternativa: «Atribuiu o autor ao confessar o companheiro». Não conferido na imagem.
- jo01-G-07 | secao 6 trecho 3 (Orígenes, hom. 3 sobre diversos lugares): «hoc est. nihil factum est extra ipsum» — ponto de Parma antes de minúscula; o Arquivo traz o mesmo ponto. Traduzi com a vírgula que a frase pede («isto é, nada foi feito fora dele»), como manda TRADUCAO.md; não é erro D5.
- jo01-G-08 | secao 6 trecho 5 (Orígenes, indicação «super Joan. tom. 2»): a forma não está nas tabelas; juntei as duas formas das tabelas, «super Joan.» → «sobre João» e «tom. 2» → «tomo 2», e tirei a vírgula que a edição não traz: «sobre João tomo 2». Alternativa: «sobre João, tomo 2». O revisor confirma a forma.
- jo01-G-09 | secao 6 trecho 5 (Orígenes): «Videtur autem Apostolus non entia prava dicere» — «prava» concorda com «non entia»; «dicere» com acusativo. Traduzi «Parece, porém, que o Apóstolo fala de não entes perversos». Alternativa: «diz que os não entes são perversos». Arquivo e Tesseract trazem a mesma forma.
- jo01-G-10 | secao 6 trecho 7 (Orígenes, tomo 2): «diabolum non «esse creaturam Dei:» — a aspa de abertura não se fecha no latim; mantive a aspa “ sem fechamento, no mesmo lugar. Vivès traz «non esse creaturam Dei» sem aspas; Arquivo e Tesseract: não achado nesta frase. A frase termina sem aspa de fecho: «é criatura de Deus.» Não conferido na imagem.
- jo01-G-11 | secao 6 trecho 9 (Orígenes, tomo 2): «non obedit quis illi Nec propter hoc» — falta o ponto antes de «Nec». Arquivo e Tesseract trazem a mesma forma sem o ponto; Vivès traz «illi. Nec» com o ponto. Pus o ponto na tradução (6.5 de INSTRUCOES). Também: «infra 15» → «abaixo em 15» (o «em» é exigido pelo português; a referência é a de João 15).
- jo01-G-12 | secao 7 trecho 2 (Agostinho, super Joannem): a indicação «tr. 1 aliq. ante fin.» não está nas tabelas; traduzi «tratado 1 um tanto antes do fim» («aliquantum ante finem»). Alternativa: «pouco antes do fim». O revisor confirma.
- jo01-G-13 | secao 7 trecho 2: a edição traz «Psalmo 192», e D5 lê «103». Traduzi «Salmo 103». O Arquivo, o Vivès e o Tesseract: não conferi cada um nesta frase; não conferido na imagem.
- jo01-G-14 | secao 7 trecho 2: «non haec continuo sunt vita» — «continuo» traduzido «logo» (advérbio de consequência), diferente de «sem demora» de Marcos. Alternativa: «imediatamente».
- jo01-G-15 | secao 7 trecho 4 (Hilário): a indicação «par. a med.» foi lida «pouco depois do meio», por analogia com «paulo a princ.»; forma fora da tabela. Alternativa: «um pouco depois do meio».
- jo01-G-16 | secao 7 trecho 6 (Orígenes, tomo 3): «verbo praeexistenti» com «verbo» minúsculo; Parma o imprime assim, mas trata-se do Verbo (Cristo). Traduzi «verbo» minúsculo, como Parma, em «ao verbo preexistente», e «no verbo» nas duas citações de Jo 1,3 «factum est in verbo». Alternativa: «Verbo». O revisor decide a maiúscula.
- jo01-G-17 | secao 7 trecho 6: «Invenitur autem alia littera» → «outra leitura»; alternativa «outro texto».
- jo01-G-18 | secao 7 trecho 5 (Crisóstomo): «Sine ipso factum es nihil» — D5 lê «est». «sermonem» → «discurso» em «fac sermonem». Termos sem precedente: «factíveis», «factível», «globosidade», «numerosidade».
- jo01-G-19 | secao 8 trecho 5 (Orígenes, tratado 3 sobre João): a indicação longa «tract. 3 super Joan. cap. 1 super Quod factum est, in ipso vita erat» foi traduzida «tratado 3 sobre João cap. 1 sobre: O que foi feito, nele era vida», juntando as formas «super Joan.» e «super X». Alternativa: «sobre João, cap. 1, sobre o passo: …». O revisor confirma.
- jo01-G-20 | secao 8 trecho 4 (Teofilato): sem indicação no latim, nenhuma na tradução.
- jo01-G-21 | secao 8 trecho 2 (Agostinho, tratado 1): «pecora» → «gado» (coletivo). Alternativa: «os animais irracionais». «Judaeis» → «judeus», minúscula.
- jo01-G-22 | secao 8 trecho 5: «Si autem idem est Vita erat lux hominum, quod solum hominum» é elíptico (sem verbo depois de «solum hominum»); não acrescentei nada, traduzi «que só dos homens». Arquivo, Vivès e Tesseract: não pesquisei esta frase; não conferido na imagem.

### H. Entrega

- `medir-rascunho jo01`: 0 erros e 2 avisos (secao 3 trecho 6: algarismos; secao 7 trecho 2: algarismos), todos com exame na especificação.
- `verificar-espec jo01`: 0 problemas (25 dúvidas, 4 erros de Parma, 0 mudanças da segunda leitura, 1 exames).
- `verificar-diario jo01`: 0 citações fora dos textos (96 linhas de log).
- Testes: `node --test "ferramentas/testes/*.test.mjs"` → 880 aprovados, 0 falhas.
- Só escrevi em `oficina/` (rascunhos/jo01.txt, especificacoes/jo01.json e este diário). Não toquei em latim/, fontes/, portugues/, revisao/, revisao-traducao/ nem nos documentos do projeto.
- Commit de entrega: ver a mensagem do commit «Catena João 2-03 (oficina): lote jo01 entregue para revisão (ciclo 1)».
Entregue para revisão.
