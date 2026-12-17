# SciVelyx DFT

SciVelyx DFT prepares, runs and analyses density-functional calculations of seven codes: SIESTA, Quantum ESPRESSO
(pw.x and its other programs), VASP, CASTEP, FHI-aims, CP2K and ABACUS. It is part of the SciVelyx Suite: results go
to SciVelyx Graphs for figures and trajectories to SciVelyx MD.

## Installing

See [Installation]({{ROOT}}dft/docs/install/): the installers carry Python and every library, the DFT codes are installed by you, and Run ▸ Programs of the codes finds them.

## The window

- **Calculations** (left): the folders you opened (File ▸ Open folder…, Ctrl+Shift+O) with every file SciVelyx DFT
  reads; double-click a file to open it in a tab.
- **The tabs** (centre): an input opens in its editor with the problems found as you type; an output opens with its
  steps, energies, forces and charges; bands, DOS, grids, phonons and other results open in their own views.
- **Structure** (right): the structure of the current tab in 3D (View ▸ Style, Colours, Bonds, Polyhedra; forces and
  magnetic moments as arrows).
- **Runs** (bottom): the runs started from the window, with their progress.
- **Python** (View ▸ Python console and scripts, Ctrl+Shift+P) and **Mio** (Mio ▸ Ask Mio…, Ctrl+Alt+M), the
  assistant.

![A VASP molecular-dynamics run: every step in a table, energies, temperature and SCF convergence as graphs, the cell in the Structure dock.]({{AROOT}}assets/dft/vasp-md.webp)

## Opening files

File ▸ Open file… (Ctrl+O) opens any file SciVelyx DFT reads: inputs (fdf, pw.x input, INCAR/POSCAR/KPOINTS, .cell
and .param, control.in and geometry.in, CP2K .inp, ABACUS INPUT/STRU/KPT), outputs of the seven codes, band and DOS
files, volumetric grids (cube, XSF, CHGCAR, SIESTA's binary grids …), phonons and structure files (CIF, XSF, XYZ,
PDB). On the command line, `scivelyx-dft info FILE` says what a file is and what it holds.

## Menus

- **File**: New input (Ctrl+N), Open file, Open folder, Save, Save as, Close tab, themes.
- **Calculation**: Check the input (F7), Convert the structure to another code, Show the band structure (Ctrl+B),
  Band path and Brillouin zone (Ctrl+K), Export as gnubands or bands.x, Send the results to SciVelyx Graphs (Ctrl+G),
  Send the trajectory to SciVelyx MD (Ctrl+M).
- **Build**: Edit the structure (Ctrl+E), supercells, slabs, vacuum, nanotubes, graphene, Save the structure as.
- **Analysis**: Symmetry, Coordination polyhedra, Bonds, Measure the selected atoms, Morphology, phonon displaced
  supercells.
- **Run**: Run the current input (F5), with processes and threads (Shift+F5), Submit to a queue or another computer
  (Ctrl+F5), Stop, Continue (restart), batch scripts, post-processing inputs of pw.x runs, SIESTA's JobList, the
  programs of the codes, Run a Python script.
- **View**, **Mio** and **Help**.
