# Scripts em Python

## Onde os scripts rodam

View ▸ Python console and scripts (Ctrl+Shift+P) abre abas de scripts sobre um console que compartilham o mesmo
espaço de nomes; Run ▸ Run a Python script… roda um arquivo. No terminal, `scivelyx-dft python ARQUIVO` roda um
script e `scivelyx-dft shell` abre um shell interativo com os mesmos comandos.

![O painel Python: um script de exemplo lê bandas e DOS e os envia ao SciVelyx Graphs.]({{AROOT}}assets/dft/python-dock-example-bands-dos.webp)

## Os comandos

`load`, `kind`, `calc`, `inp`, `structure`, `bands`, `dos`, `grid`, `phonons`, `find`, `kpath`, `symmetry`,
`convert`, `write`, `build`, `supercell`, `slab`, `nanotube`, `image`, `table`, `save`, `send`, `programs`, `run`,
`submit`, `jobs`, `progress`, `qe_input` e `joblist`, com NumPy (`np`), pandas (`pd`), `math`, `Path` e o pacote
(`dft`). `api()` lista todos e `help(comando)` explica um. Na janela há também `app`, `open_file`, `current`,
`current_path`, `current_structure`, `run_current` e `status`.

## Scripts que a Mio escreve

Peça um script à Mio ("um script com as energias de cada output da pasta runs", "script: inputs de convergência de
pontos k para o QE de 2 a 8"): ela o escreve a partir de uma receita testada e o abre numa aba do painel Python; nada
roda até você rodar.
