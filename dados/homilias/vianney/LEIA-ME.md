# Sermões de São João Maria Vianney (Cura d'Ars)

A tradução portuguesa dos 85 sermões (`portugues/`) está publicada no site
desde 23/12/2026, distribuída no calendário (`DISTRIBUICAO.md`); o texto
francês e os demais arquivos desta pasta não aparecem no site. O registro de
tudo o que foi decidido e feito está em `registro-editorial.json`.

## Edições

- **1883** (primeira edição, 77 sermões): *Sermons du vénérable serviteur de
  Dieu Jean-Baptiste-Marie Vianney, curé d'Ars*, 4 tomos, Paris–Lyon. É a
  **edição de referência**. A digitalização da Bibliothèque Saint Libère está em
  `Homilia dos Santos/…/São João Maria Vianney (1786–1859)/`.
- **1893** (*nouvelle édition augmentée de plusieurs sermons inédits*, 85
  sermões), dos irmãos Delaroche, Paris–Lyon, Delhomme et Briguet. É a fonte dos
  8 sermões inéditos (v14, v17, v80–v85), que ficam conferidos só com
  transcrição (decisão V1).

## Arquivos

| Arquivo | O que é |
|---|---|
| `registro-editorial.json` | política de fontes, edições, fontes, decisões (V1–V10), etapas, histórico |
| `catalogo.json` | os 85 sermões (v01–v85): ocasião, título, edição de referência, páginas em 1883, resumo da conferência (gerado) |
| `frances/vNN.txt` | texto francês de cada sermão: cabeçalho, epígrafe, parágrafos, notas (gerado) |
| `frances/v00-*.txt` | imprimatur, aprovações e prefácio da edição de 1893 (gerado) |
| `colacao-1883.json`, `COLACAO.md` | diferenças entre o texto de trabalho e a edição de 1883 (gerado) |
| `revisao-1883/` | revisão pela edição de 1883, tomo a tomo: decisões (`decisoes-tomoN*.tsv`), registros de cada troca com a leitura de 1893 (`registro-tomoN*.json`), notas por origem e mudanças nas notas (`notas-tomoN.json`) e relatório |
| `paragrafacao-restaurada.json` | começos de parágrafo usados para restaurar a divisão do v05 |
| `sumario.json` | sumário dos 85, com a página nas transcrições em Word |

## Como os arquivos são gerados

O texto de trabalho é uma transcrição digitada da edição de 1893, guardada fora
deste repositório (uso interno; ver a política de fontes no registro). Com ela à
mão e PyMuPDF instalado (`pip install pymupdf`):

```bash
python3 ferramentas/homilias/vianney/extrair_transcricao.py <pasta-da-transcricao> extraido.json
python3 ferramentas/homilias/vianney/colacionar_1883.py sermoes.json "Homilia dos Santos/Homilia de Santos/São João Maria Vianney (1786–1859)" colacao.json
python3 ferramentas/homilias/vianney/montar_etapa1.py extraido.json colacao.json "Homilia dos Santos/Homilia de Santos/São João Maria Vianney (1786–1859)"
```

## Formato de `frances/vNN.txt`

Linhas `@chave valor` no topo (código, tomo, edição de referência, situação da
conferência, ressalva) e blocos `@cabecalho`, `@epigrafe`, `@paragrafo N`,
`@secao`, `@nota N` e `@nota-sem-chamada`. As chamadas de nota no texto são
`[^N]`; `[^?]` marca chamada sem nota na transcrição.

Nos tomos já revistos, cada nota traz a origem no cabeçalho (decisão V10):

- `@nota N 1883` — nota da edição de 1883 (rodapé ou «Notes» do fim do
  volume), com o texto de 1883 (decisão V3);
- `@nota N 1893` — nota que só existe na edição de 1893 (texto da transcrição
  de trabalho); ao mostrar, indicar «Edição de 1893»;
- `@nota N projeto` — nota do projeto (ex.: v35, decisão V8);
- `@nota-sem-chamada 1893` — o mesmo, para nota sem chamada.

As marcas são postas por `ferramentas/homilias/vianney/notas_origem.py marcar N`,
a partir das listas de `revisao-1883/notas-tomoN.json`.

## Estado

A Etapa 1 está concluída. Os tomos 1 e 2 já foram revistos pela edição de
1883 (Etapas 1A e 1B, aprovadas): cada diferença foi conferida na imagem da
página e decidida; ver `revisao-1883/RELATORIO-TOMO1.md` e `RELATORIO-TOMO2.md`.
O tomo 3 foi revisto do mesmo modo (Etapa 1C1, aprovada; `RELATORIO-TOMO3.md`).
Os parênteses do texto francês dos sermões de 1883 reproduzem os da edição de
1883 (decisão V11), repostos nos quatro tomos numa passada própria, cada um
conferido na imagem (`revisao-1883/RELATORIO-PARENTESES.md`). Segundo o
prefácio de 1883, em determinados casos eles indicam palavras acrescentadas
pelos editores; o registro não afirma que cada ocorrência o seja. O tomo 4
foi revisto na Etapa 1C2 (aprovada com ressalvas; `RELATORIO-TOMO4.md`), e a
pontuação de 1883 foi conferida e aplicada nos quatro tomos (decisão V13;
`RELATORIO-V13.md`). O fechamento (Etapa 1C3, tarefas 1C3-01 a 1C3-07) foi
concluído em 17/12/2026. O responsável aprovou o relatório consolidado da
Etapa 1 (`revisao-1883/RELATORIO-ETAPA1.md`) em 19/12/2026, com a condição de
corrigir v70 («M F.» → «M. F.», leitura de 1883), feita na tarefa 1C3-08; a
forma anterior fica como variante em `revisao-1883/correcao-final-1c3.json`.
As Etapas 0 e 1 entraram no `main` em 21/12/2026, com autorização do
responsável. Etapas seguintes, decididas pelo responsável em 21/12/2026: a
tradução portuguesa (Etapa 2, de 21/12/2026 a 23/12/2026: critérios em `TRADUCAO.md`, aprovados
com o piloto de Natal; as escolhas de cada sermão, e o porquê, em
`DIARIO-DA-TRADUCAO.md`; os textos em `portugues/`) e, depois, a distribuição
no calendário pela ocasião para a qual cada sermão foi pregado (Etapa 3:
estudo e decisões em `ESTUDO-DISTRIBUICAO.md`, resultado em `DISTRIBUICAO.md`,
dados em `distribuicao.json`). A integração ao site (tarefa 2-02) e a
distribuição (3-03) ficaram em prévia em 23/12/2026 e foram publicadas no
mesmo dia, com autorização expressa do responsável; o site ainda precisa de
revisão humana. `colacao-1883.json` e `COLACAO.md` descrevem o texto antes da
revisão.
