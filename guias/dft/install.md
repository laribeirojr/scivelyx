# Installation

SciVelyx DFT runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64. The
program stands alone: it needs no other SciVelyx application. To edit the results as graphs, install SciVelyx Graphs
as well (its own installer); **Calculation ▸ Send the results to SciVelyx Graphs** (Ctrl+G) then opens them there.
Trajectories go to SciVelyx MD in the same way (Ctrl+M).

The installers of version {{DFT_VERSION}} are being prepared. When they are published, the
[page of SciVelyx DFT]({{ROOT}}dft/#download) links them; until then the files below are what they will be.

| System | File | Notes |
|---|---|---|
| Windows | `SciVelyx-DFT-<version>-windows-x64-setup.exe` | Installs for your user without administrator rights (or for all users). Start menu, optional desktop icon, optional `scivelyx-dft` on the PATH, “Open with” for inputs, outputs and structures, uninstaller. |
| Windows, no installation | `SciVelyx-DFT-<version>-windows-x64-portable.zip` | Unzip anywhere and run `SciVelyx-DFT.exe`. |
| macOS, Apple silicon | `SciVelyx-DFT-<version>-macos-arm64.dmg` | M1, M2, M3, M4… |
| macOS, Intel | `SciVelyx-DFT-<version>-macos-x86_64.dmg` | |
| Linux | `SciVelyx-DFT-<version>-linux-x86_64.AppImage` | One file for most distributions. |
| Linux, plain folder | `SciVelyx-DFT-<version>-linux-x86_64.tar.gz` | No FUSE needed. |

Every release publishes `SHA256SUMS.txt` with the checksums of its files.

## Windows

1. Run the `…-setup.exe`.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.
3. Open SciVelyx DFT from the Start menu. To remove it: Settings → Apps.

## macOS

1. Open the `.dmg` and drag **SciVelyx DFT** onto **Applications**.
2. The test builds are not signed with an Apple Developer ID yet. The first time, Control-click (or right-click) the
   app in Applications and choose **Open**, then **Open** again. On macOS 15 and later, if that is not offered:
   System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

- **AppImage:** `chmod +x SciVelyx-DFT-*.AppImage`, then run it. Older distributions need the FUSE 2 package
  (`libfuse2` on Debian and Ubuntu, `fuse-libs` on Fedora); without FUSE, use the tar.gz.
- **tar.gz:** unpack it and run `SciVelyx-DFT/SciVelyx-DFT`; the command line is `SciVelyx-DFT/scivelyx-dft`.
- The AppImage also runs the command line: `./SciVelyx-DFT-*.AppImage scivelyx-dft versions`.

## Check the installation

```bash
scivelyx-dft --version
scivelyx-dft versions      # every library inside the program
```

## Programs you may add

Reading, editing and analysing files needs nothing else. A few things use programs you install yourself:

| Program | For |
|---|---|
| SIESTA, Quantum ESPRESSO, VASP, CASTEP, FHI-aims, CP2K, ABACUS | running calculations from the window; **Run ▸ Programs of the codes** finds them or lets you choose them |
| A queue (Slurm, PBS, Torque) and ssh | submitting runs to a cluster or another computer |
| A local language model (downloaded from Mio's panel, or Ollama, LM Studio, llama-server) | Mio's answers in your own words; without a model Mio answers by her rules |

The program needs no account and sends nothing anywhere. The network is used only for what you start, such as
structures from the web or a connector of Mio you switched on.
