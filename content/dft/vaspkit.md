# VASPKIT tasks

VASPKIT's pre- and post-processing tasks for VASP, by their numbers.

Analysis ▸ VASPKIT tasks runs SciVelyx DFT's own versions of VASPKIT's tasks on the current file or its folder
; the answers VASPKIT asks for are typed as `name = value` fields, and the files go to `vaspkit_<task>` next
to the file. The same tasks are in the terminal (`scivelyx-dft vaspkit TASK PATH name=value …`), in scripts
(`vaspkit(task, path, folder=…)`) and in Mio ("rode o VASPKIT 302 aqui"). Each one was checked against VASPKIT
1.5.1 on the same files.

- **Slices, paths, supercells of a grid and STM** (310, 318, 320, 325, 420, 425, 430): the charge density or the
  potential on a plane (hkl) through an atom, along a path, on a supercell's mesh, and constant-height or
  constant-current STM images of a PARCHG. VASPKIT shows the plane 1.5 mesh steps above the atom; `through_atom=1`
  gives the plane through it.
- **k-paths** (301–305): 1D (Γ–Z), 2D (square, rectangular, hexagonal, oblique) and bulk paths (Hinuma et al.), and
  the path files for Wannier90 and phonopy.
- **Inputs** (101, 108): VASPKIT's INCAR presets ("STH6D3" is static + HSE06 + D3) and its check of a VASP folder.
- **Structures** (601/608, 800, 802): the symmetry summary, every orthogonal supercell up to a number of atoms, and
  random substitutional alloys.
- **Others** (725, 927): a PCDAT as PCF.dat; the band edges of a 2D layer against the vacuum level.

![A VASPKIT task and its answers: the files go next to the input.]({{AROOT}}assets/dft/vaspkit-dialog.webp)
