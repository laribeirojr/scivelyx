# Inputs

## A new input

File ▸ New input… (Ctrl+N) asks for the code, the task (scf, relax, vc-relax, md, bands), the structure (the one of
the current tab, or a file), the k-point mesh, the folder and the label, and writes a complete input from the
program's template: for SIESTA one .fdf; for Quantum ESPRESSO one pw.x input; for VASP INCAR, POSCAR and KPOINTS;
for CASTEP .param and .cell; for FHI-aims control.in and geometry.in; for CP2K one .inp; for ABACUS INPUT, STRU and
KPT. The same from the terminal: `scivelyx-dft new CODE TASK STRUCTURE --kmesh 4 4 4 --label si -o folder`, with
`--set KEY=VALUE` for the settings of the code's form.

Mio prepares the same inputs from a sentence: "make a QE relax input with a 6x6x6 mesh and ecutwfc 50" (see Mio).

![The task wizard of a new SIESTA input: task, k-point mesh, cut-off, basis, spin, relaxation and molecular dynamics.]({{AROOT}}assets/dft/siesta-task-wizard.webp)

## The editor and its checks

An input opens in an editor with a form of its main settings beside the text; changing one changes the other. The
problems are found as you type and listed with their line: unknown keywords (with the closest known one), values of
the wrong type, missing blocks, species without a pseudopotential, files that do not exist (an %include of an fdf is
read from the folder of the file). Calculation ▸ Check the input (F7) lists them again; `scivelyx-dft check FILE`
prints them in the terminal and ends with an error code when there are errors.

![A pw.x input with its problems underlined as you type and listed in the Problems tab.]({{AROOT}}assets/dft/problems.webp)

## PWgui's form of a pw.x input

A pw.x input also has a **PWgui** tab: the pages, namelists and variables of PWgui, read from your QE install
(`share/GUI/PWgui`), with PWgui's own help beside each field. The fields that do not apply are greyed out as in
PWgui: the Cell page for a relaxation without a variable cell, the k-point table for an automatic mesh, the
spin variables without `nspin = 2`. The cards are tables (species, positions with their if_pos, k-points, cell,
constraints, occupations, velocities, forces, Hubbard); editing a cell writes the input again.

![The form beside the text of a pw.x input: both edit the same file.]({{AROOT}}assets/dft/pw-input-form.webp)

## Converting a structure

Calculation ▸ Convert the structure to… writes the structure of the current tab as an input of another code;
`scivelyx-dft convert FILE --to qe --kmesh 6 6 6` does the same in the terminal, and `--template` keeps the settings
of an input you already have.

## k-points and band paths

`scivelyx-dft kmesh FILE --spacing 0.2` gives a Monkhorst–Pack mesh from a k-spacing and its irreducible points.
Calculation ▸ Band path and Brillouin zone (Ctrl+K) and `scivelyx-dft kpath FILE --code siesta` give the path of
special points of the structure's lattice, in the syntax of each code.

Four conventions are offered: Setyawan–Curtarolo, Hinuma, Bradley–Cracknell (sumo's default) and Latimer–Munro
(`--convention bradley-cracknell`). `scivelyx-dft sumo kgen FILE` writes sumo-kgen's `KPOINTS_band`.

![The band path in the Brillouin zone of an fcc cell, with the special points and the K_POINTS card it writes.]({{AROOT}}assets/dft/kpath-dialog.webp)

## Structures: formats, the OpenGL view, the fdf you write

WIEN2k `case.struct` files and CRYSTAL inputs (`.d12`) and `fort.34` open like the other structure files. In the
structure editor, View ▸ Interactive OpenGL view of the model turns the picture into a live 3D view: drag to turn,
wheel to zoom, a click selects an atom, Ctrl + drag moves the selected atoms. The box "SIESTA fdf written with"
chooses how a saved `.fdf` gives the structure: coordinates in Å, Bohr, fractional, scaled Cartesian or a
Z-matrix; the lattice as vectors or parameters; Å or Bohr.

![The interactive OpenGL view of a structure beside its atom table.]({{AROOT}}assets/dft/opengl-view.webp)

## SIESTA tools

Calculation ▸ SIESTA tools gathers what helps to get a SIESTA input right before the run. The same tools are
in the terminal (`scivelyx-dft siesta-pre …`), in scripts and in Mio.

- **New input for a task…** writes an input for one of twelve tasks: scf, relax (CG, Broyden or FIRE, with fixed
  atoms), vc-relax (target pressure), md (Verlet, Nosé, Parrinello–Rahman, Nosé–Parrinello–Rahman, Anneal), fc
  (force constants for Vibra), bands (the path of the cell), pdos, ldos, optical, polarization (Berry phase),
  wannier (for Wannier90) and tddft (RT-TDDFT). Any task can be spin polarized, non-collinear or spin–orbit, with
  initial moments and DFT+U. Without a k-grid, the grid comes from a k-spacing, with one point along a vacuum. The
  input is written next to the structure with its pseudopotentials. In the terminal:
  `scivelyx-dft siesta-pre task si.fdf bands --kgrid 4 4 4 -o bands.fdf`.
- **Estimate the run** gives the size of the run before it starts: atoms, orbitals per species, the real-space mesh
  SIESTA will use (MeshCutoff required and used) and the k-grid with its effective k-cut-off. These are SIESTA's own
  rules, checked on 15 cells. `scivelyx-dft siesta-pre estimate si.fdf`.
- **Pseudopotentials of the input** reads each species' pseudopotential (psml or psf). It gives the element, the
  valence, the functional, scalar or fully relativistic, the core correction and the shells. It flags a missing file,
  a wrong element, a functional other than the input's, and spin–orbit without a fully relativistic pseudopotential
  (SIESTA stops with "The PSML file does not contain lj projs").
- **Default basis as PAO.Basis** writes SIESTA's default basis for the input's basis size as a PAO.Basis block that
  you can then change. Semicore shells are single-ζ, and the polarization orbital goes on the outermost valence shell.
  The counts agree with SIESTA for H, O, Si and Fe from SZ to TZTP.
- **Convergence study…** makes a series of the current input over MeshCutoff (in Ry), the k-spacing (in Å⁻¹),
  PAO.EnergyShift (in Ry) or PAO.BasisSize, and can run it in the Runs dock, one run after the other. Values that
  give the same mesh or the same k-grid are left out. **Analyse a convergence study…** gives energy, force and
  pressure against the parameter, and proposes the cheapest value from which every more accurate run is within
  1 meV/atom, 0.01 eV/Å and 0.1 GPa. In the terminal:
  `scivelyx-dft siesta-pre series si.fdf MeshCutoff 100 150 200 300 -o conv --run`, then
  `scivelyx-dft siesta-pre analyse conv`.
- **Counterpoise inputs…** writes the five inputs of a counterpoise correction of the basis-set superposition error:
  AB, A and B with the other fragment's ghost atoms, and the bare A and B. It also writes the ghosts'
  pseudopotentials. `siesta_pre.counterpoise_energy` gives the binding energy with and without the correction.
- **Z-matrix input of the structure** writes the coordinates of a molecule as a SIESTA Z-matrix (bond lengths, angles
  and dihedrals, in SIESTA's convention), so a relaxation can keep a bond or an angle fixed.
- In the terminal there are also `siesta-pre slab` (a slab with the vacuum and the dipole correction),
  `siesta-pre kgrid`, `siesta-pre mesh`, `siesta-pre wannier-win` (the .win file of Wannier90) and
  `siesta-pre basis`.

The input checker (F7, `scivelyx-dft check`) adds SIESTA's own advice:
- a MeshCutoff that is too low, and a variable cell with a low one;
- TZDP and TZTP without non-perturbative polarization (SIESTA stops on a degenerate second ζ);
- k-points along a vacuum, and a coarse or anisotropic k-grid;
- a slab without the dipole correction, and polarization grids along a vacuum;
- PDOS without a denser k-grid, and spin without initial moments;
- a DFT+U species that does not exist;
- Wannier90 without its .nnkp file, and RT-TDDFT without the initialisation run.

For Wannier90, the order is: `wannier90.x -pp label`, then SIESTA, then copy `label.eigW` to `label.eig`, then
`wannier90.x label`. For RT-TDDFT, the first run (tddft task) writes the initial wavefunctions. The second, with the
same label (`--label`) and `--tddft-steps`, propagates them.

![A k-point convergence study of SIESTA: energy, forces and pressure of each run and the converged mesh.]({{AROOT}}assets/dft/siesta-convergence.webp)

## Structures from the web and the explorer

**Build ▸ Structures from the web** searches the Materials Project (with your own API key, set in File ▸ Settings),
an OPTIMADE database (Materials Project, COD, OQMD, Alexandria, Materials Cloud, JARVIS, NOMAD or any other base
URL), or reads a structure file from a link. Double-click a result to open it in the structure editor. Only
the query leaves your computer. A proxy can be set in File ▸ Settings.

**View ▸ Explorer** lists a folder's files; a click on a structure file, an input or an output shows its 3D picture.
**File ▸ Recent files** reopens the files you opened last. **Build ▸ New input from a frame of the run** makes an
input from any step of a relaxation or MD, keeping the run's own settings.
