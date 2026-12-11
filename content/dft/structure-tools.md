# Structure and model tools

Crystallographic and modelling tools in the tradition of VESTA, p4vasp, BURAI and GDIS.

## VESTA's crystallographic tools

Analysis ▸ VESTA works on the structure editor:

- **Displacement ellipsoids** from the CIF the structure came from (U_iso, B_iso, U_ij, B_ij or β_ij), at 50 %
  probability; the selected atom's U_ij, U_eq, B_eq and ellipsoid axes appear under the measurements.
- **Dotted surfaces** (van der Waals spheres), a **boundary** in fractional ranges (0 1 0 1 0 1 draws every atom on
  the cell's faces and corners, as VESTA does), the **view** along [u v w] or normal to (h k l), and **other phases**
  in the same picture.
- **Fourier, Patterson and model-density maps** of the crystal open as grids (sections, isosurfaces, export);
  **peak search** lists the maxima of the current grid.
- **PBC analysis** gives Hartman–Perdok's F, S or K character of each face; with ionic charges (e.g. `Na 1 Cl -1`)
  a slice with a dipole along the normal does not count. **Twin** adds the mirror image of the crystal shape.
- **Animate the steps** plays a relaxation or an MD run; **Save the picture** writes PNG, JPEG, BMP, TIFF, PPM, GIF,
  WebP, TGA, SVG, EPS, PS, PDF or TeX.

VESTA's command line works too:

```sh
scivelyx-dft vesta -nogui -open BaSO4.cif -style ellipsoids -view hkl=0,0,1 -export_img scale=2 barite.png -calcf
scivelyx-dft vesta -open rutile.cif -list bond -save format=rietan rutile.ins
```

![A Fourier map of rutile: the structure, the isosurface and a lattice-plane section.]({{AROOT}}assets/dft/fourier-map-rutile.webp)

## Model tools (p4vasp, BURAI, GDIS)

The structure editor also does what p4vasp, BURAI and GDIS do with a model:

- **Build ▸ Model**: turn the group on one side of the selected bond (select its two atoms; the second one's side
  turns), hide the selected atoms and show them again, make atoms ghosts (basis functions without nucleus, for
  counterpoise corrections; SIESTA, CP2K and FHI-aims), and write a CASTEP transition-state search from the editor's
  structure (the reactant) and a product file.
- **With the mouse**: the picture's right-click menu puts an atom under the mouse, renames or deletes the selected
  atoms; the Delete key deletes them.
- **Analysis ▸ Model**: the BFDH crystal shape, a bond search between two elements within a range of lengths, and
  the van der Waals, solvent-accessible, solvent-excluded (Connolly) and Hirshfeld surfaces (coloured by d_norm: red
  where neighbours are closer than their van der Waals radii).
- **View**: several views at once, camera waypoints, a movie of the view (GIF, or MP4 with ffmpeg) and the element
  table, where each element's colour and radius can be changed.

An output's **Forces of atoms** tab plots the forces on the atoms you name (e.g. `1 3-5`) at every step, and its
**k-points** tab shows the run's k-points in the Brillouin zone.

A pw.x input has a **Settings** tab, as in the AiiDAlab QE app: metal or insulator and the smearing, magnetism (a
starting moment per species, or a total moment), spin–orbit coupling, Hubbard U per species and a van der Waals
correction (Grimme D2 or D3, Tkatchenko–Scheffler, XDM, MBD, vdW-DF, rVV10). "Write into the input" changes the text.

![A slab with an adsorbate built in the structure editor, with its atom table.]({{AROOT}}assets/dft/build-slab-adsorbate.webp)

## p4vasp's tools: Z-matrix, xmgrace and the database

Three tools from p4vasp:

- **Sub-Z-matrix** (Build ▸ Model ▸ Sub-Z-matrix of the selected atoms): select the atoms of a group in the order you
  want, then change a bond length, an angle or a torsion in the table and press Apply. The group moves; the other
  atoms stay. The convention is SIESTA's, so the same block can go into an fdf (`scivelyx-dft p4vasp zmatrix … --fdf`).
- **xmgrace** (File ▸ Export the graph for xmgrace): the graph of the current tab as a Grace project (`.agr`) with
  its legends, line styles, symbols, colours, labels and ranges.
- **Database of calculations** (File ▸ Database of calculations): add folders and SciVelyx DFT indexes the outputs of
  the seven codes in an SQLite file. Search by code, kind of run, elements, formula, energy per atom or text in the
  path; double-click a row to open the run. From the terminal: `scivelyx-dft p4vasp db calculations.sqlite scan
  ~/runs`, then `… search --elements "Si O" --order energy_per_atom`.

From VASP 6's vaspout.h5, the electron–phonon calculators (band-gap renormalisation, self-energies, transport) are
read one by one, as py4vasp reads them, and a NEB whose image folders hold only vaspout.h5 opens as a reaction path.

## GDIS's tools

**File ▸ Open** and **Save as** know GDIS's file types: GULP inputs, restart files and outputs (with their
space groups, shells, slabs and several configurations), XTL, CSSR, Biograf BGF, Tripos mol2, GROMACS `.gro`,
DL_POLY `CONFIG`, DMol3 coordinates, MARVIN, GAMESS, MOPAC, NWChem and ABINIT inputs and outputs, PowderCell `.cel`,
DIFFaX and Geomview OFF. An output opens at its last structure.

**Build ▸ GDIS**:

- **Crystal library**: search 39 crystals by name, formula, mineral or space group; the crystal is built from its
  space group and Wyckoff positions. **Add the structure to the library** keeps the current crystal in your own list.
- **MD initializer**: a box filled with copies of the current molecule at random places and orientations, at a density
  or in a box you give, no two atoms of different molecules closer than the tolerance. If Packmol is installed, the
  command line and scripts can run it on the same request.
- **Docking**: an adsorbate (a file you choose) placed over the current surface on a grid of positions, heights and
  orientations; each placement gets its UFF van der Waals energy, the list is sorted, and a double click opens it.

**Analysis ▸ GDIS**:

- **USPEX results**: a results folder's table (generation, ID, formula, energy, energy per atom, volume, space group,
  origin) and the graph of energy per atom against generation with the best of each; a double click opens the
  structure.
- **Structures and energies of an output**: every structure of a GULP, GAMESS, MOPAC, NWChem, ABINIT or MARVIN output
  and its energies.
