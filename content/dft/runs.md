# Runs

## On this computer

Run ▸ Run the current input (F5) runs the input of the current tab with your program of its code (Run ▸ Programs of
the codes… says which one was found, or lets you choose it); Run with processes and threads (Shift+F5) starts it with
MPI processes and OpenMP threads. The run is shown in the Runs dock with its progress; Stop the selected run (Ctrl+.)
and Continue the selected run (restart) act on it. The files the input needs (pseudopotentials, included files) are
checked before it starts. In the terminal: `scivelyx-dft run INPUT -n 4`.

![A pw.x relaxation running from the window: its progress in the Runs dock, energy and forces as it goes.]({{AROOT}}assets/dft/runs-live-pwx-relax.webp)

## On a cluster

Run ▸ Submit to a queue or another computer… (Ctrl+F5) writes the batch script (Slurm, PBS or Torque, or a plain shell script) and submits it
here or through ssh; Write the batch script… only writes it. In the terminal: `scivelyx-dft submit INPUT --scheduler
slurm --host user@cluster`, `scivelyx-dft jobs FOLDER` lists the runs recorded under a folder.

![Submitting to a Slurm queue through ssh: the settings and the batch script that will be sent.]({{AROOT}}assets/dft/submit-dialog-slurm.webp)

## Queues, searches and archives

- **Run ▸ Add the current input to the queue** puts the input in a queue that runs its jobs one after another on
  this computer. A job that fails does not stop the others. **Run ▸ Queue of jobs** shows each job with its
  state colour; you can remove a waiting job or stop the running one. From the terminal: `scivelyx-dft queue
  relax/pw.in scf/pw.in`.
- **Run ▸ Search the runs** finds the recorded runs under the folder by text, state and code.
- **Run ▸ Archive a run's folder** writes a zip of the run with `provenance.json`: the run's record, the code and
  each file's SHA-256. Restart files, wave functions and densities are left out.
- **Calculation ▸ pw.x input with a protocol** writes a pw.x input with the AiiDAlab QE app's fast, balanced or
  stringent settings: k-mesh, thresholds and smearing. The cut-offs come from your table of recommended cut-offs
  (File ▸ Settings).
