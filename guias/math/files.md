# Files of other programs

## Notebooks

File ▸ Open reads Jupyter notebooks (`.ipynb`, written back with File ▸ Save as), Mathematica notebooks (`.nb`:
the input cells become `%%mathematica` cells, the outputs are computed again), and `.m`, `.sce`, `.sci`, `.wl`,
`.wls` files as notebooks.

![A Mathematica notebook opened as a notebook, its typeset input read as text.]({{AROOT}}assets/math/interop-nb.webp)

## Data files

- Octave: `octave.load` and `octave.save` in every format of Octave (text, binary, MAT 4, 6 and 7, HDF5, ASCII,
  gzip) and MATLAB 7.3; `csvread`, `dlmread`, `dlmwrite`, `textscan`, `importdata`.
- Scilab: `.sod` files (`scilab.save`, `scilab.load`), the matio functions, `csvRead`, `csvWrite`, Excel 95–2003
  workbooks, `.xlsx` workbooks (`scilab.xlsxRead`, `scilab.xlsxWrite`), Parquet files (`scilab.parquetRead`,
  `scilab.parquetWrite`; install the extra with `pip install "scivelyx-math[parquet]"`), and tables and time series
  (`scilab.readtable`, `groupsummary`, `retime`, `join`).

With no output, `load` puts the variables into the notebook, as in the programs.

## Xcos diagrams

`.zcos` and `.xcos` files open in the diagram editor (Tools ▸ Xcos diagram editor) or with `xcos.load(path)`; see
"Block diagrams (Xcos)".
