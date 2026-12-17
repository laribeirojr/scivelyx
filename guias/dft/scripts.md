# Python scripts

## Where scripts run

View ▸ Python console and scripts (Ctrl+Shift+P) opens script tabs above a console that share one namespace; Run ▸
Run a Python script… runs a file. In the terminal `scivelyx-dft python FILE` runs a script and `scivelyx-dft shell`
opens an interactive shell with the same commands.

![The Python dock: an example script reads bands and DOS and sends them to SciVelyx Graphs.]({{AROOT}}assets/dft/python-dock-example-bands-dos.webp)

## The commands

`load`, `kind`, `calc`, `inp`, `structure`, `bands`, `dos`, `grid`, `phonons`, `find`, `kpath`, `symmetry`,
`convert`, `write`, `build`, `supercell`, `slab`, `nanotube`, `image`, `table`, `save`, `send`, `programs`, `run`,
`submit`, `jobs`, `progress`, `qe_input` and `joblist`, with NumPy (`np`), pandas (`pd`), `math`, `Path` and the
package (`dft`). `api()` lists them and `help(command)` explains one. In the window there are also `app`,
`open_file`, `current`, `current_path`, `current_structure`, `run_current` and `status`.

## Scripts Mio writes

Ask Mio for a script ("a script with the energies of every output of the folder runs", "script: k-point convergence
inputs for QE from 2 to 8"): she writes it from a tested recipe and opens it in a tab of the Python dock; nothing
runs until you run it.
