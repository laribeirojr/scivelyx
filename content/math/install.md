# Installation

SciVelyx Math runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64. The
program stands alone: it needs no other SciVelyx application. To edit graphs and tables, install SciVelyx Graphs as
well (its own installer); the **Send to SciVelyx Graphs** button under each graph then opens it there.

The installers of SciVelyx Math are being prepared. They follow the other applications of the suite: an installer and
a portable zip for Windows, a disk image for Apple silicon and one for Intel Macs, an AppImage and a tar.gz for Linux,
with `SHA256SUMS.txt`. When they are published, the [page of SciVelyx Math]({{ROOT}}math/#download) links them and this
page lists their files.

## Windows

1. Run the installer.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.
3. Open SciVelyx Math from the Start menu. To remove it: Settings → Apps.

## macOS

1. Open the `.dmg` and drag **SciVelyx Math** onto **Applications**.
2. The first time, Control-click (or right-click) the app in Applications and choose **Open**, then **Open** again.
   On macOS 15 and later, if that is not offered: System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

- **AppImage:** make it executable (`chmod +x`), then run it. Without FUSE, use the tar.gz.
- **tar.gz:** unpack it and run the program in the folder.

## Check the installation

```bash
scivelyx-math --version
scivelyx-math selftest     # computes a few results and checks the installation
```

## Programs you may add

SciVelyx Math does its mathematics itself. A few things use programs you install yourself:

| Program | For |
|---|---|
| GNU Octave, Scilab | `%%octave` and `%%scilab` cells, `.m` and `.sce` files, Scilab's own Xcos files |
| A C compiler and gfortran | compiling the C and Fortran code generated from formulas |
| A local language model (downloaded from Mio's panel, or Ollama, LM Studio, llama-server) | Mio's answers in your own words |

The program needs no account and sends nothing anywhere.
