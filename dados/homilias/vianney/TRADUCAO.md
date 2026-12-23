# Tradução portuguesa dos sermões (Etapa 2)

Critérios propostos na tarefa 2-01 (piloto: os dois sermões de Natal, v05 e v06),
em 21/12/2026, e aprovados pelo responsável no mesmo dia, depois da leitura do
piloto. Valem para todos os sermões. As escolhas de cada sermão, e o porquê,
ficam no `DIARIO-DA-TRADUCAO.md`, que acompanha cada commit de tradução.

## Base e autoria

- **Texto de partida:** o francês revisto pela edição de 1883 (`frances/vNN.txt`,
  Etapa 1). Os 8 inéditos (v14, v17, v80–v85) são traduzidos do mesmo modo e
  ficam com a ressalva V1 (conferidos só com a transcrição de 1893).
- **Autoria:** tradução do projeto Santa Homilia, feita com inteligência
  artificial e conferida com o francês. Não há tradução portuguesa recebida
  como base.
- **No site:** só o português, como os demais santos (decisão do responsável,
  21/12/2026).

## Como se traduz

- **Integral e fiel.** Cada frase do francês tem a sua tradução: nada se resume,
  nada se acrescenta, nada se atualiza (nem a doutrina, nem os exemplos, nem o tom
  de repreensão). Onde o francês é obscuro, traduz-se o sentido mais provável e
  registra-se a dúvida na conferência.
- **Mesma estrutura.** Os mesmos parágrafos (`@paragrafo N`), as mesmas notas
  (`@nota N origem`), as chamadas de nota (`[^N]`) no mesmo lugar e os
  parênteses de 1883 (V11) conservados.
- **Português do Brasil**, sóbrio, de pregação, sem coloquialismos.
- **Tratamento.** O «vous» dirigido aos fiéis é «vós», como na linguagem
  litúrgica; o «vous» dirigido a uma só pessoa (por exemplo, Cristo que interpela
  «Misérable chrétien») é «tu». A frase com «mon ami» (apóstrofe a um só
  ouvinte) vai para «tu» (v07). Quando quem fala marca deferência («Monsieur»,
  ou o fiel que objeta ao pregador), «o senhor» (v06, v07).
- **Tipografia brasileira.** Sem o espaço francês antes de «! ? ; :»; aspas
  “assim”; ordinais «1º, 2º»; os números de seção «I. –», «II. –» conservados.
- **Pontuação de 1883.** Fica a do francês sempre que o português a admite,
  vírgulas incluídas: sem vírgula onde o francês não separa a oração com «qui»
  («les Juifs qui fermaient» → «os judeus que fechavam»); com vírgula onde ele
  a põe antes de «et». Só se acrescenta a vírgula que o português exige (a que
  fecha um inciso aberto) e só cai a que ele não admite (entre o verbo e o
  objeto, dentro de «c’est … que»). Cada caso fica na conferência (v08).

## Citações e referências

- **Escritura.** As citações são traduzidas do francês de Vianney, que muitas
  vezes parafraseia; não se substituem por uma tradução bíblica moderna.
- **Referências** no padrão brasileiro: «(S. Luc, II, 10.)» → «(Lc 2,10)»;
  «MATTH., XI, 29.» → «Mt 11,29.». Só muda a forma: capítulo e versículo ficam
  como a edição dá, mesmo quando a numeração é a da Vulgata. Os livros dos
  Reis ficam com a numeração da Vulgata: «I–IV REG.» → «1Rs»–«4Rs» (nas Bíblias
  de hoje, 1–2 Samuel e 1–2 Reis); o diário diz o livro de hoje (v07).
- **Epígrafe.** O latim fica como está na edição; a tradução vem do francês da
  edição; a referência no padrão brasileiro. Quando a edição continua o latim
  numa segunda linha e emenda nela o começo da tradução francesa (v06), o número
  de linhas fica o mesmo: o latim inteiro nas primeiras linhas, a tradução
  portuguesa inteira na linha seguinte.
- **Latim dentro das notas**: as palavras ficam como estão; a pontuação segue
  a tipografia brasileira, sem o espaço francês antes de «:» (v07).
- **Padres e outros autores** citados nas notas: o título latino ou francês
  fica como está (por exemplo, «In Nativ. Domini, Sermo V, I.»;
  «Manuel biblique»); traduz-se só o texto da nota.

## Glossário (fixo)

| francês | português |
|---|---|
| M. F. (mes frères) | meus irmãos |
| le bon Dieu | o bom Deus |
| Jésus-Christ | Jesus Cristo |
| la sainte Vierge | a Santa Virgem |
| saint Joseph, saint Paul, saint Augustin, saint Bernard | São José, São Paulo, Santo Agostinho, São Bernardo |
| Ô mon Dieu ! | Ó meu Deus! |
| Hélas ! | Ai |
| Eh bien ! | Pois bem |
| Le voici / les voici | Ei-lo / ei-los |
| plaie (do pecado) | ferida |
| respect humain | respeito humano |
| pécheur | pecador |
| salut | salvação |
| se damner | condenar-se |
| aumône | esmola |
| sainte table | mesa santa |
| tribunal de la pénitence | tribunal da penitência |
| crèche | manjedoura |
| lieue | légua |
| chapelet | terço |
| veilles, veillées (reuniões de inverno) | serões |
| domestiques | criados |
| maîtres et maîtresses (da casa) | patrões e patroas |
| plaies de Jésus-Christ | chagas de Jesus Cristo |
| fins dernières | novíssimos |
| rebuter | desanimar |
| qu’en dira-t-on | “que dirão” |
| mariage (sacramento, estado) | matrimônio |
| mariage (a união, a cerimônia) | casamento |
| noces | bodas |
| fiançailles | noivado |
| gros péché | pecado grave |
| ondoyer | batizar em caso de necessidade |
| cabaret | taberna |

O glossário cresce a cada sermão; um termo novo entra aqui antes de ser usado
de outro modo.

## Verificação de cada sermão

1. **Segunda leitura.** O português é relido ao lado do francês, parágrafo a
   parágrafo. As mudanças e as dúvidas ficam em `revisao-traducao/vNN.json`.
2. **Verificação automática** (`ferramentas/homilias/vianney/traducao.py conferir`):
   - erros que não podem acontecer: estrutura diferente, chamadas fora de lugar,
     parênteses em número diferente, «M.F.» ou espaçamento francês que sobrou,
     latim da epígrafe mudado, texto mudado depois da conferência;
   - avisos que pedem nova leitura do trecho: proporção de palavras, número de
     frases, «M.F.» sem «meus irmãos», algarismos, palavra francesa que sobrou.
     Cada aviso tem o exame registrado na conferência.
3. **Testes** (`ferramentas/testes/vianney-traducao.test.mjs`).
4. **Um commit por sermão traduzido** (decisão do responsável, 21/12/2026), para
   que nada se perca entre uma sessão e outra.
5. **Oficina de tradução** (decisão do responsável, 21/12/2026). A partir de
   v27, a primeira redação, a especificação da conferência e o diário de cada
   escolha são feitos por um modelo tradutor em `oficina/`, segundo
   `oficina/INSTRUCOES-SONNET.md`. A revisão, com itens numerados e veredito,
   fica em `oficina/revisaoopus.md`. Só depois da aprovação o sermão passa
   para `portugues/`, com a conferência registrada e a entrada no diário
   oficial. Os critérios e o glossário deste documento não mudam.

A conferência é do próprio projeto (inteligência artificial). Não substitui
uma revisão humana independente, que o site continua a indicar como necessária.
