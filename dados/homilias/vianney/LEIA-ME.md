# Sermões de São João Maria Vianney (Cura d'Ars)

Nada desta pasta está publicado no site. O registro de tudo o que foi
decidido e feito está em `registro-editorial.json`.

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
| `registro-editorial.json` | política de fontes, edições, fontes, decisões (V1), etapas, histórico |
| `catalogo.json` | os 85 sermões (v01–v85): ocasião, título, edição de referência, páginas em 1883, resumo da conferência (gerado) |
| `frances/vNN.txt` | texto francês de cada sermão: cabeçalho, epígrafe, parágrafos, notas (gerado) |
| `frances/v00-*.txt` | imprimatur, aprovações e prefácio da edição de 1893 (gerado) |
| `colacao-1883.json`, `COLACAO.md` | diferenças entre o texto de trabalho e a edição de 1883 (gerado) |
| `revisao-1883/` | revisão pela edição de 1883, tomo a tomo: decisões (`decisoes-tomoN*.tsv`), registros de cada troca com a leitura de 1893 (`registro-tomoN*.json`), notas de 1883 (`notas-tomoN.json`) e relatório |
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

## Estado

A Etapa 1 está em andamento. Os tomos 1 e 2 já foram revistos pela edição de
1883 (Etapas 1A e 1B): cada diferença foi conferida na imagem da página e
decidida; ver `revisao-1883/RELATORIO-TOMO1.md` e `RELATORIO-TOMO2.md`. Os
tomos 3 e 4 ainda têm o texto de trabalho (Etapa 1C). `colacao-1883.json` e `COLACAO.md` descrevem o texto
antes da revisão.
