# Installation

SciVelyx Notebook runs on Windows 10 and 11 (64-bit), macOS 11 or later (Apple silicon and Intel) and Linux x86_64.
It stands alone: it needs no other SciVelyx application. SciVelyx Graphs and SciVelyx Math, if installed, open the
tables and notebooks sent to them.

The installers of version {{NOTEBOOK_VERSION}} are being prepared. When they are published, the
[page of SciVelyx Notebook]({{ROOT}}notebook/#download) links them; until then the files below are what they will be.

| System | File | Notes |
|---|---|---|
| Windows | `SciVelyx-Notebook-<version>-windows-x64-setup.exe` | Installs for your user without administrator rights (or for all users). Start menu, optional desktop icon and PATH, uninstaller. |
| Windows, no installation | `SciVelyx-Notebook-<version>-windows-x64-portable.zip` | Unzip anywhere and run the program. |
| macOS | `SciVelyx-Notebook-<version>-macos-arm64.dmg`, `…-macos-x86_64.dmg` | Apple silicon and Intel. |
| Linux | `SciVelyx-Notebook-<version>-linux-x86_64.tar.gz`, `….AppImage` | The tar.gz carries `install.sh`. |

## Windows

1. Run the `…-setup.exe`. The licence is shown first.
2. The test builds are not code-signed yet. If Windows SmartScreen says “Windows protected your PC”, click
   **More info → Run anyway**.

## macOS

1. Open the `.dmg` and drag **SciVelyx Notebook** onto **Applications**.
2. The first time, Control-click the app and choose **Open**, then **Open** again. On macOS 15 and later, if that is
   not offered: System Settings → **Privacy & Security** → **Open Anyway**.

## Linux

Unpack the tar.gz and run `./install.sh` in its folder: it adds the menu entry and the `scivelyx-notebook` command in
`~/.local/bin`, without root. `./install.sh --remove` undoes it. The AppImage runs as it is (`chmod +x` first).

## Check the installation

```bash
scivelyx-notebook selftest
```

## What comes later, from the program

The models are not inside the installers. Each is downloaded once, after your yes, from the program (Mio menu) or the
command line: the language model of Mio, the meaning-search model, the speech-to-text model and the voices. See
[Models on your computer]({{ROOT}}notebook/docs/models/). ffmpeg is needed for audio and video sources.
