# SIESTA analyses

SciVelyx DFT carries the analyses of SIESTA's Util programs and its own diagnoses of SIESTA runs.

Analysis ▸ SIESTA analyses reads a finished SIESTA run (the current `.out` file and the files SIESTA wrote next to
it) and answers the questions of every run. The same analyses are in the terminal
(`scivelyx-dft siesta-post …`), in scripts (`siesta_analysis`, `hsx`) and in Mio ("why does my SCF oscillate?").
Each report can be copied, and its table saved for SciVelyx Graphs.

- **Run report**: whether the run finished and the SCF of every step converged, the relaxation criterion, the energy
  parts, the time per routine, and every warning of the output explained.
- **SCF diagnosis**: the history of dDmax classified as converged, slow, stagnating, oscillating or diverging, and
  the manual's changes proposed as input lines (a smaller SCF.Mixer.Weight, a longer SCF.Mixer.History,
  ElectronicTemperature for metals and slabs). `scivelyx-dft siesta-post scf bad.out -o fixed.fdf` writes the
  changed input.
- **Relaxation review** and **Next input from the last structure**: energy, largest force, pressure and cell
  along the run. The next input keeps every setting of the run and takes its last structure. **MD review**:
  temperature, energies and the drift of E_tot from the `.MDE` file (WriteMDHistory T). The trajectory goes to
  extended XYZ with `siesta-post md --xyz`.
- **Magnetism**: moments per atom and per orbital (WriteMullikenPop 1), vectors for non-collinear runs, and the
  ordering against DM.InitSpin. TB2J's exchange parameters are added when `TB2J_results/exchange.out` is next to the
  run, with J₀ and the mean-field Curie temperature.
- **Polarization and Born charges**: the Berry-phase polarization on the branch nearest zero, its quantum, and the
  values in e·Bohr per cell and in C/m². Born charges come from the `.BC` file (BornCharge T) or from two runs with
  an atom moved. In the terminal, `siesta-post born … --fc … --eps …` gives the LO–TO splitting.
- **DFT+U**: U and J as SIESTA used them, E_DFT+U, and the occupation matrix of each corrected shell per spin, from
  the run's `.HSX` and `.DM`.
- **RT-TDDFT spectrum**: the dipole after a field is switched off, the absorption spectrum, the static
  polarizability, and a check that the total energy stays constant. The dipole is used only up to the time where
  the energy starts to drift.
- **Bond orders, COOP and COHP**: Mayer's bond order, the overlap population (the COOP integrated to the Fermi level)
  and the integrated COHP of each bond, from the `.HSX` and `.DM`.
- **Bands from the Hamiltonian (HSX)**: SIESTA's H and S give the bands on any path, the DOS and PDOS on any
  k-grid, fat bands, band velocities, effective masses, a Fermi surface (BXSF) and the spin texture of spin–orbit
  runs, without running SIESTA again (save the HSX with SaveHS T).
- **Wannier90 check**: the `.win`, `.nnkp`, `.amn`, `.mmn` and `.eig` checked against each other, the spreads, and
  the interpolated bands against SIESTA's.
- **Optics**: ε₂ of the OpticalCalculation, ε₁ by Kramers–Kronig, the optical constants, and an optional scissor.
- **Work function**: the planar average of the electrostatic potential (SaveElectrostaticPotential T), the vacuum
  level and the work function of each face, and the dipole that the step between them implies.
- **Transport**: TBtrans runs at several biases, with the current and the zero-bias conductance and its
  eigenchannels. The current counts both spin channels; TBtrans prints one channel of an unpolarised run.
- **STM**: constant-height and constant-current images from the `.LDOS` file, and STS spectra at a tip position from
  the `.HSX` and the `.ion` files.
- **Compare the open SIESTA runs**: energies, Fermi levels, forces, pressures, moments and structures side by
  side, and the input keywords that differ, with a note on what each difference changes.

![The diagnosis of a SIESTA SCF that did not converge, with the changes it proposes.]({{AROOT}}assets/dft/siesta-scf-diagnosis.webp)
