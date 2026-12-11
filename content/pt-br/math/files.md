# Arquivos de outros programas

## Cadernos

File ▸ Open lê cadernos do Jupyter (`.ipynb`, gravados de volta com File ▸ Save as), cadernos do Mathematica
(`.nb`: as células de entrada viram células `%%mathematica` e as saídas são calculadas de novo) e arquivos `.m`,
`.sce`, `.sci`, `.wl`, `.wls` como cadernos.

![Um caderno do Mathematica aberto como caderno, com a entrada tipografada lida como texto.]({{AROOT}}assets/math/interop-nb.webp)

## Arquivos de dados

- Octave: `octave.load` e `octave.save` em todos os formatos do Octave (texto, binário, MAT 4, 6 e 7, HDF5, ASCII,
  gzip) e MATLAB 7.3; `csvread`, `dlmread`, `dlmwrite`, `textscan`, `importdata`.
- Scilab: arquivos `.sod` (`scilab.save`, `scilab.load`), as funções do matio, `csvRead`, `csvWrite`, planilhas do
  Excel 95–2003, planilhas `.xlsx` (`scilab.xlsxRead`, `scilab.xlsxWrite`), arquivos Parquet (`scilab.parquetRead`,
  `scilab.parquetWrite`; instale o extra com `pip install "scivelyx-math[parquet]"`) e tabelas e séries temporais
  (`scilab.readtable`, `groupsummary`, `retime`, `join`).

Sem saída, `load` coloca as variáveis no caderno, como nos programas.

## Diagramas Xcos

Arquivos `.zcos` e `.xcos` abrem no editor de diagramas (Tools ▸ Xcos diagram editor) ou com `xcos.load(caminho)`;
veja "Diagramas de blocos (Xcos)".
