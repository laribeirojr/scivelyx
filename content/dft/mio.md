# Mio, the assistant

Mio is the assistant of the SciVelyx Suite. Mio ▸ Ask Mio… (Ctrl+Alt+M) opens her panel beside the structure. She
answers in English, Portuguese or Spanish; nothing changes and nothing leaves the computer without your yes.

## What Mio answers

Mio answers from the program's own tools, never from the language model's memory:

- **what is open**: the kind of each file and what the current one holds;
- **the energy**: final, free and per atom, the enthalpy, the Fermi level and the change over the steps;
- **the convergence**: whether the run ended, the SCF converged and the relaxation reached its criterion, the largest
  force and the pressure, with what to look at when something did not converge;
- **the structure**: formula, atoms, cell, volume, density and space group (spglib);
- **the gap**: direct or indirect, the band edges and their k-points, or that it is a metal;
- **the DOS**: its value at the Fermi level, the projections of the file, and of one projection ("Fe:d", "the p
  states of O") its value at the Fermi level and its electrons;
- **the charges** and the magnetic moments per atom and per element;
- **the problems of an input**, found by the program's checker.

Name a file in the request ("the gap of si_bands", "energy of the QE run") when several are open.

![Mio answers whether a SIESTA relaxation converged, from the program's own reader.]({{AROOT}}assets/dft/mio-convergence.webp)

## Inputs Mio prepares

"Make a SIESTA relax input with MeshCutoff 300", "crie um input do VASP para bandas, spin polarizado", "a QE vc-relax
of this structure with a 6x6x6 mesh and ecutwfc 50": Mio reads the code, the task, the k-point mesh and the settings
of the code's form, builds the input with the program's template for the structure of the current tab, checks it
with the program's checker and shows it. Nothing is written until you press **Write the input**; the files go next
to the structure's file and never over an existing file, and they open in tabs. Without a mesh in the request Mio
takes one from a k-spacing of 0.03 Å⁻¹ (one k-point along a vacuum).

![An input proposed by Mio, checked by the program and written only after the yes.]({{AROOT}}assets/dft/mio-input-proposal.webp)

## Scripts, skills and connectors

- A request with the word "script" makes Mio write a Python script from her tested recipes: the energies of every
  output of a folder, the steps of a run, the gap, a projected DOS, a conversion, a supercell, k-point or cut-off
  convergence inputs, the check of every input of a folder. It opens in the Python dock; you run it.
- Skills are recipes of several steps called by a phrase or by /name: /run-report (convergence, energy, structure and
  charges), /electronic-summary (gap and DOS), /relax-next (the convergence and a relaxation input). Your own skills
  are JSON files in Mio ▸ Skills folder.
- Connectors (Mio ▸ Connectors…) reach outside services — Crossref, Zotero, GitHub, office suites, calendars — and
  are off until you switch them on; every call is shown in full and runs only when you confirm.

## The language model

With a language model Mio talks naturally and cites the manual; without one she answers with her rules. The model
runs on your computer (Mio ▸ Language model…, or `scivelyx-dft llm setup`, which recommends one for your memory and
graphics card; `scivelyx-dft llm use FILE.gguf` or a local server such as Ollama). Every number of the model's answer
is looked for in what the tools gave it; the numbers not found are shown as unverified.

## SciVelyx DFT as an MCP server

Another assistant (Claude Desktop, an IDE) may use SciVelyx DFT through the Model Context Protocol:
`scivelyx-dft mcp serve FILES…` (Mio ▸ SciVelyx DFT as an MCP server… gives the entry to copy into its settings).
It offers open, info, ask, summary, check_input, propose_input, fields, guide, write_script and api; run_script only
with `--allow-scripts`. Inputs it proposes are returned, never written.

## In the terminal

`scivelyx-dft mio ask FILES -q "did it converge?"`, `scivelyx-dft mio ask FILE -q "make a QE relax input"
--apply -o folder` (writes the input), `scivelyx-dft mio chat FILES`, `scivelyx-dft mio skills`.
