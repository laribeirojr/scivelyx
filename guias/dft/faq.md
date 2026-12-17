# Questions and answers

**Does SciVelyx DFT include the DFT codes?**
No. It reads and writes their files and analyses their results; to run a calculation from the window, install the
code as usual and choose it in **Run ▸ Programs of the codes**.

**Which codes does it support?**
SIESTA, Quantum ESPRESSO (pw.x and its other programs), VASP, CASTEP, FHI-aims, CP2K and ABACUS: their inputs, their
outputs, and the files of their post-processing programs.

**Do I need SciVelyx Graphs?**
No: every result has its table and graph in SciVelyx DFT. To edit the graphs, install SciVelyx Graphs (its own
installer): Ctrl+G saves the result as a `*.scivelyx.json` project and opens it there.

**My input has a keyword SciVelyx DFT does not know.**
It is kept, shown as a note and never removed. The keyword tables come from the codes themselves where they can be
read (QE's PWgui files, CP2K's own schema), so a newer version of your code can add names.

**A form edit changed the layout of my input.**
The keywords and values stay the same; comments of the edited lines and the layout of namelists follow SciVelyx DFT's
style. Edit the text directly to keep your own layout.

**Can Mio send my files somewhere?**
No. Mio's language model runs on your computer; connectors are off until you switch them on, and each call is
confirmed and recorded.

**Where do I report a problem?**
In the downloads repository of SciVelyx DFT, when it is published; until then, to the author.
