# Analyses

## Outputs and convergence

An output opens with its steps (energy, largest force, pressure, SCF iterations), whether the run ended normally,
whether the SCF converged and whether a relaxation reached its criterion, the final structure, the charges and the
magnetic moments. `scivelyx-dft convergence FILE` writes the same as a SciVelyx Graphs project. Mio answers "did it
converge?" with the same numbers and says what to look at when it did not.

![A pw.x variable-cell relaxation: energy, forces, pressure and volume of every ionic step.]({{AROOT}}assets/dft/pw-vc-relax.webp)

## Bands and the gap

Band files of the seven codes open as band structures with their path; Calculation ▸ Show the band structure (Ctrl+B)
draws them. The gap is found about the Fermi level (direct or indirect, with the k-points of the band edges; a band
that crosses the Fermi level makes a metal). `scivelyx-dft bands FILE` prints the gap and writes the project, a
gnubands file or a bands.x file.

![The band structure of a SIESTA run with the gap and the band edges in the summary.]({{AROOT}}assets/dft/siesta-bands.webp)

## Density of states

DOS and PDOS files (SIESTA .DOS and .PDOS, projwfc.x, DOSCAR and PROCAR, CP2K .pdos, FHI-aims, CASTEP, ABACUS,
LOBSTER COHP/COOP) open with their projections, which can be chosen by atom, species, shell and orbital.
`scivelyx-dft dos FILE --select Fe:d` keeps one projection and gives the electrons and the band centre.

`scivelyx-dft sumo dosplot vasprun.xml` writes the files sumo-dosplot writes (`total_dos.dat`, one per element,
with `-g`, `-e "Fe.d,O.p"`, `-a`, `--orbitals`), and `scivelyx-dft sumo optplot vasprun.xml absorption eps_imag
-b vasprun.xml --project optics.scivelyx.json` sumo-optplot's spectra, with the band gap marked in the graph.

![The spin-polarised projected density of states of bcc iron from SIESTA.]({{AROOT}}assets/dft/siesta-fe-pdos.webp)

## Charges, grids and the rest

Mulliken, Hirshfeld and Voronoi charges and the magnetic moments are read from the outputs; volumetric grids open
with their integrals, planar averages, lines and sections; phonons, optics, Fermi surfaces, unfolding, transport,
energetics and the VASPKIT tasks have their own commands (`scivelyx-dft --help` lists them).

![A SIESTA density difference as an isosurface on the structure and as a contour map on a plane.]({{AROOT}}assets/dft/grid-siesta-drho.webp)

## Sending the results

Calculation ▸ Send the results to SciVelyx Graphs (Ctrl+G) makes a project with the sheets and graphs of the current
tab and opens it in SciVelyx Graphs; Send the trajectory to SciVelyx MD (Ctrl+M) does the same with the steps of an
output.
