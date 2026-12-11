# More analyses

PyProcar's plots, the AiiDAlab app's plugins, Materials Studio's and QuantumATK's analyses, and the post-processing programs of Quantum ESPRESSO and ABACUS.

## PyProcar plots

Analysis ▸ PyProcar draws what PyProcar draws from a VASP PROCAR:

- **Bands** in five modes: plain, parametric (coloured by the weight of the atoms and orbitals you name), scatter,
  atomic (the levels of an isolated atom or molecule) and overlay (s, p and d as coloured bands); coloured by S_x,
  S_y or S_z for a spin–orbit run, or by the spin asymmetry (up − down)/(up + down).
- **DOS** from vasprun.xml, stacked by species or orbitals, or coloured by a projection; **bands with the DOS** side
  by side; the bands of **several runs** on one graph.
- **Unfolding**: the bands of a supercell (a PROCAR with phases, LORBIT = 12) with each state's weight on the
  primitive cell.
- **Fermi 2D**: the constant-energy contours of a run on a 2D k-mesh (write the mesh with `scivelyx-dft pyprocar
  kmesh2d`) with the spin texture as arrows, and the E(k_x, k_y) surfaces.
- **Projected Fermi surface**: the Fermi surface coloured by an atom's or orbital's weight, or by a spin component.

A Fermi-surface tab (BXSF or FRMSF) also has an energy slider, a cross section with its area, a box, and the de
Haas–van Alphen extremal areas. PyProcar's file tools are in the terminal: `scivelyx-dft pyprocar repair|cat|filter
|kmesh2d`.

![PyProcar-style parametric bands, coloured by the weight of the projections.]({{AROOT}}assets/dft/pyprocar-parametric-bands.webp)

## Bands and PDOS in one view

**Analysis ▸ Bands and PDOS** draws a band structure (or fat bands of one projection) next to the DOS and the PDOS
grouped by kind or by atom and by orbital, on one energy axis relative to the Fermi level, as the AiiDAlab QE
app's electronic-structure view.

## The AiiDAlab app's plugins

**Calculation ▸ AiiDAlab plugins** writes, from the pw.x input open in its tab, the inputs of four workflows of the
AiiDAlab QE app, each in its own folder with a script that runs it:

- **Wannier90 chain**: scf, nscf on the full grid, the Wannier90 and pw2wannier90 inputs, with your projections
  (for example `Si: sp3`) or SCDM, a frozen window and a band path.
- **Raman by finite displacements**: one folder per displaced structure with pw.x's and ph.x's inputs for ε∞.
- **XPS core levels (ΔSCF)**: the ground state and one run per inequivalent atom of an element, with a core-hole
  pseudopotential (full or half core hole, or XCH).
- **Muon stopping sites**: candidate sites in the cell, one relaxation of μ⁺ (or muonium) per site.

**Analysis ▸ AiiDAlab plugins** reads the finished runs back: the Raman modes, activities and spectrum (with ph.x's
Γ dynamical matrix), the XPS binding energies, shifts and spectrum, the distinct muon sites ordered by energy, and
the Wannier functions' centres and spreads.

## Materials Studio's CASTEP analyses

**Analysis ▸ Materials Studio** works on CASTEP's files as Materials Studio's CASTEP Analysis does:

- **Core-level spectra**: choose the `.bands` of an ELNES run; the `.elnes_bin` (or `_fmt`) and `-out.cell` next to
  it are used. Every edge (K1, L1, L2,3 … of each species) is drawn, as OptaDOS computes it, with the lifetime and
  instrument broadening when you ask for it.
- **Optical properties**: from the `.bands` and `.ome_bin` of an optics run — the dielectric function, refractive
  index, absorption, reflectivity, conductivity and loss function, for a powder (polycrystalline), a polarisation,
  unpolarised light or the full tensor.
- **Fermi surface of a CASTEP run**: a `.bands` (or `.check`) on a Monkhorst–Pack mesh is unfolded to the full grid,
  written as a BXSF file next to it and opened in the Fermi-surface view.
- **STM profile**: the Tersoff–Hamann density of the states between the Fermi level and the bias, from the wave
  functions of a `.check`, and its constant-current image.

DMol3's `.outmol` files open with File ▸ Open; Analysis ▸ GDIS ▸ Structures and energies of an output lists their
geometries and energies.

## QuantumATK's band analyses

**Analysis ▸ QuantumATK** adds the band-structure analyses of QuantumATK for the results of the codes:

- **Tetrahedron DOS of a run**: a run on a full k-point mesh (QE's `data-file-schema.xml`, VASP's `vasprun.xml`, a
  CASTEP `.bands`, a SIESTA folder or a BXSF file). The bands are unfolded to the full grid and the density of
  states is computed with linear tetrahedra, as QE's dos.x does; the integrated DOS is drawn with it.
- **Effective band structure (QE supercell)**: choose the `data-file-schema.xml` of a pw.x bands run of a
  supercell. Each state gets its weight on the primitive cell's wave vector; large points are states that belong to
  the primitive band structure.
- **Complex band structure of a lead**: a SIESTA `.TSHS` or `.HSX` of a periodic lead. The real part of k is drawn
  for the propagating states, the imaginary part for the states that decay in the gap.
- **Surface band structure of a lead**: the spectral function of the surface layer of the semi-infinite lead along
  a path of transverse k-points; surface states appear as lines outside the bulk bands.
- **Transmission eigenchannels**: the `.TBT.nc` of a TBtrans two-probe run; the channels from the left to the right
  electrode and their transmissions at the energies you give.
- **Inverse participation ratios**: of the eigenstates of a SIESTA Hamiltonian, per orbital and per atom (near 1 for
  a localised state, small for a delocalised one).
- **All-electron density (PAW)**: VASP's AECCAR0 + AECCAR2, or a QE PAW run (pp.x is run with `plot_num = 21`).
- **Local band structure of a device**, **Phonon transport (PHtrans)**, **Exchange constants from spin
  configurations**, **Defect luminescence**, **Solvation terms of a run** and **Orbital moments (VASP)**:
  the device DOS along the transport axis; the phonon transmission and thermal conductance of a PHtrans run; J from
  the energies of runs in different collinear spin orders (the signs of their moments); the configuration-coordinate
  model from two geometries and four energies; the solvation terms of VASPsol or QE-Environ; VASP's orbital
  moments. Deformation potentials of a strain series are in the scripts and the command line
  (`scivelyx-dft qatk deformation`).
- **Electron–phonon coupling (EPW)** and **NMR shielding and EFG (QE-GIPAW)**: an epw.x output shows its
  electron self-energies (or the mode-resolved λ and the Eliashberg results); a gipaw.x output shows the isotropic
  shielding of every atom with its contributions, or the quadrupolar couplings Cq and asymmetries η.

![A density of states by the tetrahedron method, with the integrated number of states.]({{AROOT}}assets/dft/qatk-tetra-dos.webp)

## Quantum ESPRESSO's post-processing programs

The command `scivelyx-dft qe-post PROGRAM SAVE` computes what these QE programs compute, from a pw.x run's
`prefix.save` folder (the pseudopotential files are looked for in the folder, then in `--pseudo-dir`):

- `paw-ae`: the PAW all-electron density, with the core (pp.x `plot_num = 21`) or without it (`--valence`,
  `plot_num = 17`), as a cube file.
- `epsilon`: epsilon.x's dielectric function, absorption, EELS and ε(iω) (four files); `--nonlocal` adds the
  term of the non-local pseudopotential that epsilon.x includes (norm-conserving files).
- `turbo-spectrum`: the absorption spectrum of turbo_davidson.x's excitations (give its `.eigen` file).
- `oscdft`: the occupation matrices of the orbitals named in an OS-CDFT input (`--oscdft-input`), with their
  eigenvalues; `oscdft-et`: the electronic coupling |H_ab| of an electron transfer between two constrained runs
  (`--final`).
- `wannier2pw`: Wannier functions from Wannier90 as Hubbard projectors, the `.hub1` file pw.x reads with
  `HUBBARD {wf}` (`--wan2hub`, `--exclude-ks-bands`, `--u-folder`).

## ABACUS's tools and interfaces

The command `scivelyx-dft abacus-tools PROGRAM FILES` does what ABACUS's tools and interfaces do:

- `absorption`: the dielectric function or the conductivity (`--kind epsilon|sigma`) of a real-time TDDFT run, from
  the dipole or the current (`--source`), with the field files (`--efield 2:efield_0.txt`), the time step (`--dt`,
  fs) and the volume (`--volume`, Bohr³); `legacy-absorption` writes the older abacus-plot absorption.
- `projection`: the projection of the propagated states on the ground state (`OUT.*` folder, `--k`, `--steps`).
- `tdofdft-kinetic`: the projectile's kinetic energy along a TDOFDFT run (its appended `STRU`).
- `selective`: the displaced structures of the atoms chosen with `--atoms`; with `--logs`, the FORCE_SETS of their
  runs for phonopy.
- `nao-spillage` (an `orb_matrix` file and SIAB's `ORBITAL_RESULTS.txt`, `--levels '0:1,1:1;0:2,1:2'`) and
  `nao-optimise` (the same levels, optimised by SciVelyx DFT): spillages and the `.orb` file; `qo`: the eigenvalues
  of the quasi-atomic orbitals of a `qo_switch` run.
- `molden`: the Molden file of a Γ-point LCAO run for Multiwfn; `deepmd`: DeePMD-kit's training data of an scf, md
  or relax run (`--kind`); `deeph`: DeepH's data set; `atat-input` and `atat-results`: ATAT's `runstruct_abacus`
  steps; `candela-pdf` and `candela-msd`: CANDELA's pair distribution, structure factor and mean square
  displacement of an MD run.
